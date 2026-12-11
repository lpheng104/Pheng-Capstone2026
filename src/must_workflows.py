"""Explicit calendar and username-driven role/rank workflows."""
from datetime import datetime, timezone

from flask import abort, flash, g, redirect, render_template, request, url_for
from pymongo.errors import DuplicateKeyError

from src.command_policy import ARMY_RANKS, can_lead, in_command


def register_workflows(app, db, login_required, membership, field, oid):
    @app.post('/units/<unit_id>/calendar')
    @login_required
    def create_calendar(unit_id):
        unit, _ = membership(unit_id, leader=True)
        try:
            db.calendars.insert_one({'unit_id': unit['_id'], 'created_by': g.user['_id'],
                                     'created_at': datetime.now(timezone.utc)})
            flash('Calendar created.')
        except DuplicateKeyError:
            flash('This unit already has a calendar, add calendar request cancelled.')
        return redirect(url_for('unit_page', unit_id=unit_id))

    @app.route('/units/<unit_id>/assign/<kind>', methods=['GET', 'POST'])
    @login_required
    def assign_member(unit_id, kind):
        if kind not in ('role', 'rank'):
            abort(404)
        unit, actor = membership(unit_id, leader=True)
        target, user = None, None
        if request.method == 'POST':
            username = field('username', 32).lower()
            user = db.users.find_one({'username': username})
            target = db.memberships.find_one({'unit_id': unit['_id'], 'user_id': user['_id']}) if user else None
            if not user or not target:
                prefix = 'Invalid user' if not user else 'User is not a member of this unit'
                flash(f'{prefix}, assign user {kind} request cancelled.')
                return redirect(url_for('assign_member', unit_id=unit_id, kind=kind))
            members = list(db.memberships.find({'unit_id': unit['_id']}))
            if (target['role'] == 'owner' or target['_id'] == actor['_id']
                    or not in_command(actor, target, members)
                    or (target['role'] == 'leader' and actor['role'] != 'owner')):
                abort(403, description='Only the owner can manage leaders; self-promotion is not allowed.')
            if 'value' in request.form:
                value = field('value', 30)
                if value not in (ARMY_RANKS if kind == 'rank' else ('member', 'leader')):
                    abort(400, description=f'Select an available {kind}.')
                # A leader may manage ordinary members, but cannot appoint another leader.
                if kind == 'role' and value == 'leader' and actor['role'] != 'owner':
                    abort(403)
                db.memberships.update_one({'_id': target['_id'], 'role': target['role']},
                                           {'$set': {kind: value}})
                flash(f'User {kind} assigned.')
                return redirect(url_for('unit_page', unit_id=unit_id))
        return render_template('assign_member.html', unit=unit, kind=kind, target=target,
                               user=user, ranks=ARMY_RANKS)

    @app.post('/units/<unit_id>/members/<user_id>/supervisor')
    @login_required
    def assign_supervisor(unit_id, user_id):
        unit, actor = membership(unit_id, leader=True)
        if actor['role'] != 'owner':
            abort(403)
        members = list(db.memberships.find({'unit_id': unit['_id']}))
        target = next((m for m in members if m['user_id'] == oid(user_id)), None)
        parent_id = oid(field('supervisor_id', 24))
        parent = next((m for m in members if m['_id'] == parent_id), None)
        if not target or target['role'] == 'owner' or not parent or not can_lead(parent):
            abort(400, description='Choose a current unit leader; the owner cannot be reassigned.')
        lookup = {m['_id']: m for m in members}
        current, seen = parent, {target['_id']}
        while current:
            if current['_id'] in seen:
                abort(400, description='Reporting lines cannot contain a cycle.')
            seen.add(current['_id'])
            current = lookup.get(current.get('supervisor_id'))
        db.memberships.update_one({'_id': target['_id']}, {'$set': {'supervisor_id': parent_id}})
        flash('Reporting line updated. Permissions take effect on the next request.')
        return redirect(url_for('unit_page', unit_id=unit_id))
