import os
import re
import secrets
from datetime import datetime, timedelta, timezone
from functools import wraps

from bson import ObjectId
from dotenv import load_dotenv
from flask import Flask, abort, flash, g, redirect, render_template, request, session, url_for
from pymongo import ASCENDING, DESCENDING
from pymongo.errors import DuplicateKeyError, PyMongoError
from werkzeug.security import check_password_hash, generate_password_hash
from src.identity import password_valid, resolve_user
from src.configuration import cookie_secure, database_settings, require
from src.group_chats import GroupNotFound, authorized_chat, history as group_history
from src.persistence import Store, connect, verify_schema
from src.unit_access import AccessDenied, UnitNotFound
from src.web import render_unit
from src.command_policy import ARMY_RANKS, can_lead, event_visible, in_command
from src.must_workflows import register_workflows


def create_app(config=None, database=None):
    load_dotenv()
    app = Flask(__name__)
    app.config.update(
        SECRET_KEY=os.getenv('SECRET_KEY'),
        ADMIN_USERNAME=os.getenv('ADMIN_USERNAME', '').strip().lower(),
        ADMIN_SETUP_TOKEN=os.getenv('ADMIN_SETUP_TOKEN', ''),
        SESSION_COOKIE_HTTPONLY=True,
        SESSION_COOKIE_SAMESITE='Lax',
        SESSION_COOKIE_SECURE=cookie_secure(os.getenv('COOKIE_SECURE', 'false')),
        PERMANENT_SESSION_LIFETIME=timedelta(hours=8),
        MAX_CONTENT_LENGTH=64 * 1024,
    )
    if config:
        app.config.update(config)
    injected_database = database is not None
    for name in ('SECRET_KEY', 'ADMIN_USERNAME', 'ADMIN_SETUP_TOKEN'):
        require(name, app.config[name])
    if database is None:
        uri, name = database_settings(os.environ)
        client, database = connect(uri, name)
        verify_schema(database)
        app.extensions['mongo_client'] = client
    db = database
    app.extensions['db'] = db
    store = Store(db)
    app.extensions['store'] = store
    if injected_database:
        # Unit-test fixture only. Real deployments apply the versioned migration.
        db.users.create_index('username', unique=True)
        db.memberships.create_index([('unit_id', ASCENDING), ('user_id', ASCENDING)], unique=True)
        db.messages.create_index([('unit_id', ASCENDING), ('created_at', DESCENDING)])
        db.events.create_index([('unit_id', ASCENDING), ('starts_at', ASCENDING)])
        db.responses.create_index([('event_id', ASCENDING), ('user_id', ASCENDING)], unique=True)
        db.login_attempts.create_index('expires_at', expireAfterSeconds=0)
        db.sessions.create_index('token', unique=True)
        db.sessions.create_index('expires_at', expireAfterSeconds=0)
        db.group_chats.create_index([('unit_id',1),('name_key',1)],unique=True,name='unique_group_name_per_unit')
        db.calendars.create_index('unit_id', unique=True, name='unique_calendar_per_unit')

    def oid(value):
        if not ObjectId.is_valid(value):
            abort(404)
        return ObjectId(value)

    def field(name, maximum=200, required=True):
        value = request.form.get(name, '').strip()
        if (required and not value) or len(value) > maximum:
            abort(400, description=f'{name} is required and must be at most {maximum} characters.')
        return value

    def login_required(view):
        @wraps(view)
        def wrapped(*args, **kwargs):
            if not g.user:
                return redirect(url_for('login'))
            return view(*args, **kwargs)
        return wrapped

    def membership(unit_id, leader=False):
        unit = db.units.find_one({'_id': oid(unit_id)})
        if not unit:
            abort(404)
        member = db.memberships.find_one({'unit_id': unit['_id'], 'user_id': g.user['_id']})
        if not member or (leader and not can_lead(member)):
            abort(403)
        return unit, member

    @app.before_request
    def authenticate_and_csrf():
        g.user = None
        # Health must not spend its budget resolving an unrelated stale cookie.
        if request.endpoint == 'health':
            return None
        token = session.get('auth_token')
        g.user = resolve_user(store, token)
        if 'csrf' not in session:
            session['csrf'] = secrets.token_urlsafe(32)
        if request.method == 'POST':
            supplied = request.form.get('csrf', '')
            if not secrets.compare_digest(session['csrf'].encode(), supplied.encode()):
                abort(400, description='Form expired. Reload the page and try again.')

    @app.context_processor
    def template_globals():
        return {'csrf': session.get('csrf'), 'current_user': g.user,
                'army_ranks': ARMY_RANKS, 'can_lead': can_lead,
                'is_admin': bool(g.user and g.user['username'] == app.config['ADMIN_USERNAME'])}

    @app.after_request
    def security_headers(response):
        response.headers['X-Content-Type-Options'] = 'nosniff'
        response.headers['X-Frame-Options'] = 'DENY'
        response.headers['Content-Security-Policy'] = "default-src 'self'; style-src 'self'; form-action 'self'; frame-ancestors 'none'"
        if request.endpoint != 'static':
            response.headers['Cache-Control'] = 'no-store'
        return response

    @app.errorhandler(PyMongoError)
    def database_error(error):
        app.logger.error('Database operation failed: %s', type(error).__name__)
        return render_template('error.html', message='Database unavailable. Please try again shortly.'), 503

    @app.route('/health')
    def health():
        store.ping()
        return {'status': 'ok'}

    @app.errorhandler(AccessDenied)
    def access_denied(error):
        return render_template('error.html', message='You do not have access to this unit.'), 403

    @app.errorhandler(UnitNotFound)
    def unit_not_found(error):
        return render_template('error.html', message='Unit not found.'), 404

    @app.errorhandler(GroupNotFound)
    def group_not_found(error):
        return render_template('error.html',message='Group chat not found.'),404

    @app.route('/register', methods=['GET', 'POST'])
    def register():
        if request.method == 'POST':
            username = field('username', 32).lower()
            password = request.form.get('password', '')
            if not re.fullmatch(r'[a-z0-9_]{3,32}', username):
                flash('Username must contain 3–32 letters, numbers, or underscores.')
            elif username == app.config['ADMIN_USERNAME'] and (not app.config['ADMIN_SETUP_TOKEN'] or not secrets.compare_digest(app.config['ADMIN_SETUP_TOKEN'].encode(), request.form.get('setup_token', '').encode())):
                flash('The administrator account requires the configured setup token.')
            elif not password_valid(password):
                flash('Password does not meet the secure requirements. Use 8–128 characters, '
                      'uppercase, lowercase, and one of !@#$%.')
            else:
                try:
                    db.users.insert_one({'username': username, 'name': field('name', 80),
                                         'password_hash': generate_password_hash(password)})
                    flash('Account created. Please sign in.')
                    return redirect(url_for('login'))
                except DuplicateKeyError:
                    flash('That username already is in use. Choose another username.')
        return render_template('auth.html', registering=True)

    @app.route('/login', methods=['GET', 'POST'])
    def login():
        if request.method == 'POST':
            username = field('username', 32).lower()
            now = datetime.now(timezone.utc)
            # Shared database counter works across Gunicorn workers; expires after 15 minutes.
            attempt = db.login_attempts.find_one_and_update(
                {'_id': username}, {'$inc': {'count': 1}, '$setOnInsert': {'expires_at': now + timedelta(minutes=15)}},
                upsert=True, return_document=True)
            if attempt['expires_at'].replace(tzinfo=timezone.utc) <= now:
                db.login_attempts.update_one({'_id': username}, {'$set': {'count': 1, 'expires_at': now + timedelta(minutes=15)}})
            elif attempt['count'] > 10:
                abort(429, description='Too many sign-in attempts. Try again in 15 minutes.')
            user = db.users.find_one({'username': username})
            password = request.form.get('password', '')
            if user and len(password) <= 128 and check_password_hash(user['password_hash'], password):
                if session.get('auth_token'):
                    db.sessions.delete_one({'token': session['auth_token']})
                session.clear()
                session.permanent = True
                session['auth_token'] = secrets.token_urlsafe(32)
                db.sessions.insert_one({'token': session['auth_token'], 'user_id': user['_id'],
                                        'expires_at': now + timedelta(hours=8)})
                db.login_attempts.delete_one({'_id': username})
                return redirect(url_for('dashboard'))
            flash('Invalid username or password.')
        return render_template('auth.html', registering=False)

    # AI-assisted 2026-11-01; see docs/ai-usage.md. FR-ACCT-03.
    @app.route('/account/password', methods=['GET', 'POST'])
    @login_required
    def change_password():
        if request.method == 'POST':
            current = request.form.get('current_password', '')
            replacement = request.form.get('new_password', '')
            if len(current) > 128 or not check_password_hash(g.user['password_hash'], current):
                flash('Current password is incorrect.')
            elif not password_valid(replacement):
                flash('Password does not meet the secure requirements')
            else:
                # Compare-and-set prevents a concurrent stale request overwriting a newer change.
                result = db.users.update_one(
                    {'_id': g.user['_id'], 'password_hash': g.user['password_hash']},
                    {'$set': {'password_hash': generate_password_hash(replacement)}})
                if not result.modified_count:
                    flash('Password changed in another session. Sign in and try again.')
                    return redirect(url_for('login'))
                db.sessions.delete_many({'user_id': g.user['_id']})
                session.clear()
                flash('Password changed. Please sign in again.')
                return redirect(url_for('login'))
        return render_template('password.html')

    @app.post('/logout')
    @login_required
    def logout():
        db.sessions.delete_one({'token': session.get('auth_token')})
        session.clear()
        return redirect(url_for('login'))

    @app.get('/')
    @login_required
    def dashboard():
        memberships = list(db.memberships.find({'user_id': g.user['_id']}))
        units = list(db.units.find({'_id': {'$in': [m['unit_id'] for m in memberships]}}))
        return render_template('dashboard.html', units=units)

    @app.post('/units')
    @login_required
    def create_unit():
        if g.user['username'] != app.config['ADMIN_USERNAME']:
            abort(403, description='Invalid Permissions')
        # AI-assisted 2026-11-08; see docs/ai-usage.md and DEF-M11-03.
        if not request.form.get('name', '').strip():
            abort(400, description='No unit name entered creation request cancelled')
        # Resolve the complete initial roster before any writes; invalid names leave no unit behind.
        names = [name.strip().lower() for name in request.form.get('usernames', '').split(',') if name.strip()]
        if len(names) > 50 or any(not re.fullmatch(r'[a-z0-9_]{3,32}', name) for name in names):
            abort(400, description='Enter at most 50 registered usernames, separated by commas.')
        users = list(db.users.find({'username': {'$in': list(set(names))}}))
        if len(users) != len(set(names)):
            abort(400, description='Every initial member must have a registered username.')
        unit_id = db.units.insert_one({'name': field('name', 80), 'echelon': field('echelon', 30),
                                       'created_by': g.user['_id']}).inserted_id
        try:
            owner_id = db.memberships.insert_one({'unit_id': unit_id, 'user_id': g.user['_id'],
                                                 'role': 'owner', 'rank': ''}).inserted_id
            for user in users:
                if user['_id'] != g.user['_id']:
                    db.memberships.insert_one({'unit_id': unit_id, 'user_id': user['_id'],
                                               'role': 'member', 'rank': '', 'supervisor_id': owner_id})
        except PyMongoError:
            # Compensate only this newly allocated unit, never a pre-existing unit.
            db.memberships.delete_many({'unit_id': unit_id})
            db.units.delete_one({'_id': unit_id})
            raise
        return redirect(url_for('unit_page', unit_id=unit_id))

    @app.get('/units/<unit_id>')
    @login_required
    def unit_page(unit_id):
        return render_unit(store, unit_id, g.user['_id'])

    @app.post('/units/<unit_id>/members')
    @login_required
    def add_member(unit_id):
        unit, actor = membership(unit_id, leader=True)
        user = db.users.find_one({'username': field('username', 32).lower()})
        if not user:
            flash('Invalid user, add user request cancelled. That user must register first.')
        else:
            db.memberships.update_one({'unit_id': unit['_id'], 'user_id': user['_id']},
                                      {'$setOnInsert': {'role': 'member', 'rank': '',
                                                        'supervisor_id': actor['_id']}}, upsert=True)
            flash('Member added.')
        return redirect(url_for('unit_page', unit_id=unit_id))

    @app.post('/units/<unit_id>/members/remove')
    @login_required
    def remove_member(unit_id):
        unit, actor = membership(unit_id, leader=True)
        user = db.users.find_one({'username': field('username', 32).lower()})
        if not user:
            flash('Invalid user, remove user request cancelled.')
            return redirect(url_for('unit_page', unit_id=unit_id))
        target = db.memberships.find_one({'unit_id': unit['_id'], 'user_id': user['_id']})
        if not target:
            flash('User is not a member of this unit, remove user request cancelled.')
            return redirect(url_for('unit_page', unit_id=unit_id))
        # Preserve the owner and the existing owner-only management of leaders.
        if target['role'] == 'owner' or (target['role'] == 'leader' and actor['role'] != 'owner'):
            abort(403, description='Only the owner can remove a leader; the unit owner cannot be removed.')
        if not in_command(actor, target, list(db.memberships.find({'unit_id': unit['_id']}))):
            abort(403)
        result = db.memberships.delete_one({'_id': target['_id'], 'unit_id': unit['_id'],
                                           'user_id': user['_id'], 'role': target['role']})
        if result.deleted_count:
            flash('Member removed. Their access to this unit has been revoked.')
        else:
            flash('Membership changed. Refresh the roster and retry.')
        # Keep account, sessions, authored history and memberships in other units.
        # Every subsequent protected request checks current unit membership.
        return redirect(url_for('unit_page', unit_id=unit_id))

    @app.post('/units/<unit_id>/members/<user_id>')
    @login_required
    def edit_member(unit_id, user_id):
        unit, actor = membership(unit_id, leader=True)
        target = db.memberships.find_one({'unit_id': unit['_id'], 'user_id': oid(user_id)})
        if not target:
            abort(404)
        if target['role'] == 'owner' or actor['role'] != 'owner':
            abort(403)
        role = field('role', 10)
        if role not in ('leader', 'member'):
            abort(400)
        rank = field('rank', 30, False)
        if rank and rank not in ARMY_RANKS:
            abort(400, description='Select an available military rank.')
        db.memberships.update_one({'_id': target['_id']}, {'$set': {'role': role, 'rank': rank}})
        return redirect(url_for('unit_page', unit_id=unit_id))

    @app.post('/units/<unit_id>/chats')
    @login_required
    def create_group_chat(unit_id):
        unit,actor=membership(unit_id,leader=True)
        name=' '.join(field('name',100).split())
        selected=request.form.getlist('user_ids')
        if not selected or len(selected)>50:
            abort(400,description='Select between 1 and 50 unit members.')
        if any(not ObjectId.is_valid(value) for value in selected):
            flash('User is not a member of this unit.')
            return redirect(url_for('unit_page',unit_id=unit_id))
        user_ids={ObjectId(value) for value in selected}
        members=list(db.memberships.find({'unit_id':unit['_id'],'user_id':{'$in':list(user_ids)}}))
        if (len(members)!=len(user_ids)
                or db.users.count_documents({'_id':{'$in':list(user_ids)}})!=len(user_ids)):
            flash('User is not a member of this unit.')
            return redirect(url_for('unit_page',unit_id=unit_id))
        all_members = list(db.memberships.find({'unit_id': unit['_id']}))
        if any(not in_command(actor, target, all_members) for target in members):
            abort(403, description='Participants must be within your chain of command.')
        try:
            chat_id=db.group_chats.insert_one({'unit_id':unit['_id'],'name':name,'name_key':name.casefold(),
                'membership_ids':[row['_id'] for row in members],'created_by':g.user['_id'],
                'created_at':datetime.now(timezone.utc)}).inserted_id
        except DuplicateKeyError:
            flash('Group chat name already exists, create group chat request cancelled.')
            return redirect(url_for('unit_page',unit_id=unit_id))
        # The creator receives content access only if explicitly selected.
        return redirect(url_for('manage_group_members',unit_id=unit_id,chat_id=chat_id))

    @app.get('/units/<unit_id>/chats/<chat_id>')
    @login_required
    def group_chat_page(unit_id,chat_id):
        unit,member,chat=authorized_chat(store,unit_id,chat_id,g.user['_id'])
        before=request.args.get('before')
        if before and not ObjectId.is_valid(before):
            abort(400,description='Invalid history page.')
        messages,older=group_history(store,unit,chat,ObjectId(before) if before else None)
        return render_template('group_chat.html',unit=unit,member=member,chat=chat,
                               messages=messages,older=older)

    @app.post('/units/<unit_id>/chats/<chat_id>/messages')
    @login_required
    def send_group_message(unit_id,chat_id):
        unit,_,chat=authorized_chat(store,unit_id,chat_id,g.user['_id'])
        body=request.form.get('body','').strip()
        if not body:
            flash('Message cannot be empty.')
        elif len(body)>2000:
            flash('Message must be at most 2000 characters.')
        else:
            db.group_messages.insert_one({'unit_id':unit['_id'],'chat_id':chat['_id'],
                'author_id':g.user['_id'],'author':g.user['username'],'body':body,
                'created_at':datetime.now(timezone.utc)})
        return redirect(url_for('group_chat_page',unit_id=unit_id,chat_id=chat_id))

    @app.route('/units/<unit_id>/chats/<chat_id>/members',methods=['GET','POST'])
    @login_required
    def manage_group_members(unit_id,chat_id):
        unit,member,chat=authorized_chat(store,unit_id,chat_id,g.user['_id'],manage=True)
        if request.method=='POST':
            user=db.users.find_one({'username':field('username',32).lower()})
            current=db.memberships.find_one({'unit_id':unit['_id'],'user_id':user['_id']}) if user else None
            if not user:
                flash('Invalid user, add user request cancelled.')
            elif not current:
                flash('User is not a member of this unit, add user request cancelled.')
            elif not in_command(member, current, list(db.memberships.find({'unit_id': unit['_id']}))):
                abort(403)
            else:
                result=db.group_chats.update_one({'_id':chat['_id'],'unit_id':unit['_id']},
                    {'$addToSet':{'membership_ids':current['_id']}})
                flash('Participant added.' if result.modified_count else
                      'User is already a member of this group chat, add user request cancelled.')
            return redirect(url_for('manage_group_members',unit_id=unit_id,chat_id=chat_id))
        participants=list(db.memberships.find({'unit_id':unit['_id'],'_id':{'$in':chat['membership_ids']}}))
        users={row['_id']:row for row in db.users.find({'_id':{'$in':[p['user_id'] for p in participants]}})}
        for participant in participants:
            participant['user']=users.get(participant['user_id'])
        return render_template('group_members.html',unit=unit,chat=chat,member=member,
                               participants=participants,can_read=member['_id'] in chat['membership_ids'])

    @app.post('/units/<unit_id>/chats/<chat_id>/members/remove')
    @login_required
    def remove_group_member(unit_id,chat_id):
        unit,_,chat=authorized_chat(store,unit_id,chat_id,g.user['_id'],manage=True)
        user=db.users.find_one({'username':field('username',32).lower()})
        current=db.memberships.find_one({'unit_id':unit['_id'],'user_id':user['_id']}) if user else None
        if not user:
            flash('Invalid user, remove user request cancelled.')
        elif not current or current['_id'] not in chat['membership_ids']:
            flash('User is not a member of this group chat, remove user request cancelled.')
        else:
            result=db.group_chats.update_one({'_id':chat['_id'],'unit_id':unit['_id']},
                {'$pull':{'membership_ids':current['_id']}})
            flash('Participant removed.' if result.modified_count else
                  'User is not a member of this group chat, remove user request cancelled.')
        return redirect(url_for('manage_group_members',unit_id=unit_id,chat_id=chat_id))

    @app.post('/units/<unit_id>/messages')
    @login_required
    def send_message(unit_id):
        unit, _ = membership(unit_id)
        # AI-assisted 2026-11-01; FR-CHAT-04, exact failure text and durable attribution.
        body = request.form.get('body', '').strip()
        if not body:
            flash('Message cannot be empty.')
            return redirect(url_for('unit_page', unit_id=unit_id))
        if len(body) > 2000:
            flash('Message must be at most 2000 characters.')
            return redirect(url_for('unit_page', unit_id=unit_id))
        db.messages.insert_one({'unit_id': unit['_id'], 'author_id': g.user['_id'],
                                'author': g.user['username'], 'body': body,
                                'created_at': datetime.now(timezone.utc)})
        return redirect(url_for('unit_page', unit_id=unit_id))

    @app.post('/units/<unit_id>/events')
    @login_required
    def create_event(unit_id):
        unit, actor = membership(unit_id, leader=True)
        if any(not request.form.get(name, '').strip() for name in ('title', 'starts_at', 'location')):
            abort(400, description='Required event information missing, add calendar event request cancelled.')
        calendar = db.calendars.find_one({'unit_id': unit['_id']})
        if not calendar:
            abort(400, description='Add a calendar to this unit before scheduling an event.')
        try:
            starts = datetime.fromisoformat(field('starts_at', 40))
            if starts.tzinfo is None:
                raise ValueError()
            starts = starts.astimezone(timezone.utc)
        except ValueError:
            abort(400, description='Enter an ISO date and time with UTC offset, such as 2026-10-01T06:00-05:00.')
        values = {'unit_id': unit['_id'], 'title': field('title', 100), 'starts_at': starts,
                              'location': field('location', 200), 'uniform': field('uniform', 100, False),
                              'details': field('details', 2000, False), 'created_by': g.user['_id'],
                              'calendar_id': calendar['_id']}
        if actor['role'] != 'owner':
            members = list(db.memberships.find({'unit_id': unit['_id']}))
            values['audience_membership_ids'] = [m['_id'] for m in members if in_command(actor, m, members)]
        db.events.insert_one(values)
        return redirect(url_for('unit_page', unit_id=unit_id))

    # AI-assisted 2026-11-01; see docs/ai-usage.md. FR-CLNDR-03.
    @app.route('/units/<unit_id>/events/<event_id>/delete', methods=['GET', 'POST'])
    @login_required
    def delete_event(unit_id, event_id):
        unit, actor = membership(unit_id, leader=True)
        event = None
        if ObjectId.is_valid(event_id):
            event = db.events.find_one({'_id': ObjectId(event_id), 'unit_id': unit['_id']})
        if not event:
            flash('Invalid event, delete calendar event request cancelled.')
            return redirect(url_for('unit_page', unit_id=unit_id))
        if actor['role'] != 'owner' and event['created_by'] != g.user['_id']:
            abort(403)
        if request.method == 'POST':
            result = db.events.delete_one({'_id': event['_id'], 'unit_id': unit['_id']})
            if result.deleted_count:
                db.responses.delete_many({'event_id': event['_id']})
                flash('Calendar event deleted.')
            else:
                flash('Invalid event, delete calendar event request cancelled.')
            return redirect(url_for('unit_page', unit_id=unit_id))
        return render_template('delete_event.html', unit=unit, event=event)

    @app.post('/units/<unit_id>/events/<event_id>/respond')
    @login_required
    def respond(unit_id, event_id):
        unit, actor = membership(unit_id)
        event = db.events.find_one({'_id': oid(event_id), 'unit_id': unit['_id']})
        if not event or not event_visible(db, unit, actor, event):
            abort(404)
        status = field('status', 20)
        if status not in ('attending', 'not attending'):
            abort(400, description='Select attending or not attending, then save your response.')
        db.responses.update_one({'event_id': event['_id'], 'user_id': g.user['_id']}, {'$set': {'status': status}}, upsert=True)
        return redirect(url_for('unit_page', unit_id=unit_id))

    register_workflows(app, db, login_required, membership, field, oid)
    return app
