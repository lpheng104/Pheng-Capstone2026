"""Local authorization and actionable-error evidence, never a hosted claim."""
from datetime import datetime, timezone
import json
from pathlib import Path

from bson import ObjectId
import pytest
from werkzeug.security import check_password_hash

from conftest import submit


@pytest.mark.parametrize('role', ['anonymous', 'outsider', 'member', 'leader', 'owner'])
def test_every_unit_route_rejects_unauthorized_actor_without_writes(qa, role):
    app, db, clients, people, unit, _ = qa
    foreign = db.units.insert_one({'name': 'Foreign scope', 'echelon': 'Squad',
                                  'created_by': people['outsider']}).inserted_id
    target_unit = foreign if role in ('owner','leader') else unit
    if role == 'leader':
        db.memberships.update_one({'unit_id':unit,'user_id':people['member']},{'$set':{'role':'leader','rank':'SGT'}})
    client = app.test_client() if role == 'anonymous' else clients['member' if role == 'leader' else role]
    forbidden_member = {'add_member', 'remove_member', 'edit_member', 'create_group_chat',
                        'manage_group_members', 'remove_group_member', 'create_event',
                        'delete_event', 'create_calendar', 'assign_member', 'assign_supervisor'}
    exercised = []
    for rule in app.url_map.iter_rules():
        if not rule.rule.startswith('/units/<unit_id>'):
            continue
        if role == 'member' and rule.endpoint not in forbidden_member:
            continue
        values = {'unit_id': str(target_unit), 'user_id': str(people['member']),
                  'chat_id': str(ObjectId()), 'event_id': str(ObjectId()), 'kind': 'role'}
        path = rule.rule
        for key, value in values.items():
            path = path.replace('<'+key+'>', value)
        for method in sorted(rule.methods & {'GET', 'POST'}):
            before = {n: list(db[n].find()) for n in db.list_collection_names()}
            response = client.get(path) if method == 'GET' else submit(client, path, username='qa_member')
            assert response.status_code in (302, 403, 404), (role, method, path, response.status_code)
            assert {n: list(db[n].find()) for n in before} == before
            exercised.append((method, path))
    assert len(exercised) >= 10


@pytest.mark.parametrize('case', ['weak_password', 'duplicate_username', 'administrator_token', 'unknown_member',
                                'missing_field', 'overlong_field', 'naive_event_time', 'invalid_attendance'])
def test_eight_invalid_inputs_are_rejected_with_correction(qa, case):
    _, db, clients, people, unit, password = qa
    owner = clients['owner']
    event = {'title': 'Fictional event', 'starts_at': '2030-01-02T12:00+00:00', 'location': 'Test field'}
    base = f'/units/{unit}'
    if case in ('weak_password', 'duplicate_username', 'administrator_token'):
        name = 'qa_member' if case == 'duplicate_username' else 'qa_owner' if case == 'administrator_token' else 'new_account'
        before = list(db.users.find())
        response = submit(owner, '/register', username=name, name='Fictional',
                          password='weak' if case == 'weak_password' else password, setup_token='wrong')
        assert response.status_code == 200 and list(db.users.find()) == before
        assert {'weak_password': b'Use 8', 'duplicate_username': b'Choose another username',
                'administrator_token': b'requires the configured setup token'}[case] in response.data
    elif case == 'unknown_member':
        before = list(db.memberships.find())
        submit(owner, base+'/members', username='not_registered')
        assert b'must register first' in owner.get(base).data and list(db.memberships.find()) == before
    elif case in ('missing_field', 'naive_event_time', 'overlong_field'):
        values = {**event, **({'title': ''} if case == 'missing_field' else
                            {'title': 'x'*101} if case == 'overlong_field' else {'starts_at': '2030-01-02T12:00'})}
        response = submit(owner, base+'/events', **values)
        assert response.status_code == 400 and db.events.count_documents({}) == 0
        assert any(text in response.data for text in (b'Required event information', b'at most 100', b'UTC offset'))
    else:
        key = db.events.insert_one({'unit_id': unit, 'created_by': people['owner'],
                                    'starts_at': datetime.now(timezone.utc), 'title': 'Test'}).inserted_id
        response = submit(clients['member'], base+f'/events/{key}/respond', status='not-a-status')
        assert response.status_code == 400 and b'Select attending or not attending' in response.data
        assert db.responses.count_documents({}) == 0


def test_new_password_is_a_verified_hash_not_plaintext(qa):
    app, db, _, _, _, password = qa
    assert submit(app.test_client(), '/register', username='hash_fixture', name='Fictional', password=password).status_code == 302
    row = db.users.find_one({'username': 'hash_fixture'})
    assert set(row) == {'_id', 'username', 'name', 'password_hash'}
    assert password not in row['password_hash'] and check_password_hash(row['password_hash'], password)


def test_normal_workflows_collect_only_documented_fields(qa):
    app, db, clients, people, unit, password = qa
    base = f'/units/{unit}'
    assert submit(app.test_client(), '/register', username='inventory_user', name='Fictional', password=password).status_code == 302
    assert submit(app.test_client(), '/login', username='inventory_user', password=password).status_code == 302
    submit(app.test_client(), '/login', username='inventory_unknown', password='wrong')
    assert submit(clients['owner'], base+'/members', username='inventory_user').status_code == 302
    assert submit(clients['member'], base+'/messages', body='Fictional inventory message').status_code == 302
    assert submit(clients['owner'], base+'/chats', name='Inventory group',
                  user_ids=[str(people['owner']), str(people['member'])]).status_code == 302
    chat = db.group_chats.find_one()
    assert submit(clients['member'], base+f'/chats/{chat["_id"]}/messages', body='Fictional group message').status_code == 302
    assert submit(clients['owner'], base+'/events', title='Inventory event',
                  starts_at='2030-01-02T12:00+00:00', location='Fictional field').status_code == 302
    event = db.events.find_one()
    assert submit(clients['member'], base+f'/events/{event["_id"]}/respond', status='attending').status_code == 302
    owner = db.memberships.find_one({'unit_id': unit, 'user_id': people['owner']})
    assert submit(clients['owner'], base+f'/members/{people["member"]}/supervisor', supervisor_id=str(owner['_id'])).status_code == 302
    assert submit(clients['owner'], base+'/assign/role', username='qa_member', value='leader').status_code == 302
    assert submit(clients['owner'], base+'/assign/rank', username='qa_member', value='SGT').status_code == 302
    # Also exercise the optional audience list written by a non-owner leader.
    assert submit(clients['member'], base+'/events', title='Scoped inventory event',
                  starts_at='2030-01-03T12:00+00:00', location='Fictional field').status_code == 302
    inventory = json.loads((Path(__file__).resolve().parents[2]/'docs/data-inventory.json').read_text())
    assert set(db.list_collection_names()) <= set(inventory)
    for collection in db.list_collection_names():
        for row in db[collection].find():
            assert set(row) <= set(inventory[collection]), (collection, sorted(set(row)-set(inventory[collection])))
