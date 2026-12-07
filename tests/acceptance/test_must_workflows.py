"""Written Must criteria plus regression checks for reporting-line bypasses."""
import pytest

from conftest import submit

CASES = [f'{rid}-AC{i}' for rid, count in (
    ('FR-UNIT-01', 4), ('FR-UNIT-02', 3), ('FR-CLNDR-01', 5), ('FR-CLNDR-02', 5),
    ('FR-RANK-01', 6), ('FR-RANK-02', 6), ('FR-RANK-05', 6)) for i in range(1, count+1)]


@pytest.mark.parametrize('case', CASES)
def test_must_criterion(qa, case):
    app, db, clients, people, unit, _ = qa
    owner, member, outsider = [clients[r] for r in ('owner', 'member', 'outsider')]
    base = f'/units/{unit}'
    rid, criterion = case.rsplit('-AC', 1)
    ac = int(criterion)
    if rid == 'FR-UNIT-01':
        if ac == 1:
            response = submit(owner, '/units', name='New formation', echelon='Squad')
            assert response.status_code == 302 and db.units.find_one({'name': 'New formation'})
        elif ac == 2:
            assert b'name="usernames"' in owner.get('/').data
            assert submit(owner, '/units', name='Initial roster', echelon='Squad',
                          usernames='qa_member, qa_outsider, qa_member').status_code == 302
            created = db.units.find_one({'name': 'Initial roster'})
            assert db.memberships.count_documents({'unit_id': created['_id']}) == 3
            assert outsider.get(f'/units/{created["_id"]}').status_code == 200
        elif ac == 3:
            response = submit(member, '/units', name='Forbidden', echelon='Squad')
            assert response.status_code == 403 and b'Invalid Permissions' in response.data
            assert db.units.count_documents({}) == 1
        else:
            response = submit(owner, '/units', name='', echelon='Squad')
            assert response.status_code == 400 and b'No unit name entered creation request cancelled' in response.data
            assert db.units.count_documents({}) == 1
    elif rid == 'FR-UNIT-02':
        if ac == 1:
            assert b'Registered username' in owner.get(base).data
        elif ac == 2:
            assert submit(owner, base+'/members', username='qa_outsider').status_code == 302
            assert outsider.get(base).status_code == 200
        else:
            submit(owner, base+'/members', username='not_registered')
            assert b'Invalid user, add user request cancelled.' in owner.get(base).data
            assert db.memberships.count_documents({'unit_id': unit}) == 2
    elif rid == 'FR-CLNDR-01':
        db.calendars.delete_many({'unit_id': unit})
        if ac in (1, 2, 3):
            assert b'Add calendar' in owner.get(base).data
            assert submit(owner, base+'/calendar').status_code == 302
            calendar = db.calendars.find_one({'unit_id': unit})
            assert calendar and calendar['created_by'] == people['owner']
            if ac == 2:
                assert b'Schedule an event' in owner.get(base).data
                assert member.get(base).status_code == 200
            if ac == 3:
                assert submit(owner, base+'/calendar').status_code == 302
                assert db.calendars.count_documents({'unit_id': unit}) == 1
                assert b'This unit already has a calendar, add calendar request cancelled.' in owner.get(base).data
        else:
            response = submit(outsider if ac == 4 else member, base+'/calendar')
            assert response.status_code == 403 and db.calendars.count_documents({}) == 0
    elif rid == 'FR-CLNDR-02':
        values = {'title': 'Fictional test event', 'starts_at': '2030-01-02T12:00+00:00',
                  'location': 'Fictional field', 'details': 'Fictional instructions'}
        if ac == 1:
            page = owner.get(base).data
            assert all(f'name="{key}"'.encode() in page for key in values)
        else:
            response = submit(outsider if ac == 3 else member if ac == 5 else owner,
                              base+'/events', **({**values, 'title': ''} if ac == 4 else values))
            if ac == 2:
                row = db.events.find_one({'unit_id': unit})
                assert response.status_code == 302 and row['calendar_id'] == db.calendars.find_one()['_id']
                assert values['title'].encode() in member.get(base).data
            elif ac == 4:
                assert response.status_code == 400 and b'Required event information missing' in response.data
                assert db.events.count_documents({}) == 0
            else:
                assert response.status_code == 403 and db.events.count_documents({}) == 0
    elif rid in ('FR-RANK-01', 'FR-RANK-02'):
        kind = 'role' if rid == 'FR-RANK-01' else 'rank'
        path = base+'/assign/'+kind
        if ac == 1:
            assert b'name="username"' in owner.get(path).data
        elif ac == 2:
            response = submit(owner, path, username='qa_member')
            assert b'<select name="value"' in response.data
            assert (b'SGT' if kind == 'rank' else b'leader') in response.data
        elif ac == 3:
            assert submit(owner, path, username='qa_member', value='SGT' if kind == 'rank' else 'leader').status_code == 302
            row = db.memberships.find_one({'unit_id': unit, 'user_id': people['member']})
            assert row[kind] == ('SGT' if kind == 'rank' else 'leader')
        elif ac in (4, 5):
            submit(owner, path, username='qa_outsider' if ac == 4 else 'no_account')
            prefix = b'User is not a member of this unit' if ac == 4 else b'Invalid user'
            assert prefix+b', assign user '+kind.encode()+b' request cancelled.' in owner.get(path).data
        else:
            assert submit(member, path, username='qa_owner', value='SGT').status_code == 403
    else:
        leader = db.memberships.find_one({'unit_id': unit, 'user_id': people['member']})
        db.memberships.update_one({'_id': leader['_id']}, {'$set': {'role': 'leader', 'rank': 'SGT'}})
        report = db.memberships.insert_one({'unit_id': unit, 'user_id': people['outsider'],
                                            'role': 'member', 'rank': 'PVT', 'supervisor_id': leader['_id']}).inserted_id
        if ac == 1:
            assert submit(member, base+'/events', title='Scoped event', starts_at='2030-01-02T12:00+00:00',
                          location='Test field').status_code == 302
        elif ac == 2:
            assert submit(member, base+'/chats', name='Bypass', user_ids=[str(people['owner'])]).status_code == 403
            assert db.group_chats.count_documents({}) == 0
        elif ac == 3:
            assert submit(outsider, base+'/calendar').status_code == 403
        elif ac == 4:
            submit(member, base+'/events', title='Scoped event', starts_at='2030-01-02T12:00+00:00', location='Test')
            event = db.events.find_one()
            assert set(event['audience_membership_ids']) == {leader['_id'], report}
            assert b'Scoped event' in outsider.get(base).data
            parent = db.memberships.find_one({'unit_id': unit, 'user_id': people['owner']})
            submit(owner, base+f'/members/{people["outsider"]}/supervisor', supervisor_id=str(parent['_id']))
            assert b'Scoped event' not in outsider.get(base).data
            assert submit(outsider, base+f'/events/{event["_id"]}/respond', status='attending').status_code == 404
        elif ac == 5:
            submit(owner, base+'/assign/rank', username='qa_member', value='PVT')
            assert submit(member, base+'/calendar').status_code == 403
            assert submit(member, base+'/events', title='Denied', starts_at='2030-01-02T12:00+00:00', location='Test').status_code == 403
        else:
            parent = db.memberships.find_one({'unit_id': unit, 'user_id': people['owner']})
            response = submit(member, base+f'/members/{people["outsider"]}/supervisor', supervisor_id=str(parent['_id']))
            assert response.status_code == 403
            assert db.memberships.find_one({'_id': report})['supervisor_id'] == leader['_id']


def test_invalid_initial_roster_leaves_no_partial_unit(qa):
    _, db, clients, _, _, _ = qa
    assert submit(clients['owner'], '/units', name='Partial', echelon='Squad', usernames='no_account').status_code == 400
    assert db.units.count_documents({}) == 1


def test_reporting_cycle_and_rank_injection_rejected(qa):
    _, db, clients, people, unit, _ = qa
    member = db.memberships.find_one({'unit_id': unit, 'user_id': people['member']})
    db.memberships.update_one({'_id': member['_id']}, {'$set': {'role': 'leader', 'rank': 'SGT'}})
    path = f'/units/{unit}/members/{people["member"]}/supervisor'
    assert submit(clients['owner'], path, supervisor_id=str(member['_id'])).status_code == 400
    assert submit(clients['owner'], f'/units/{unit}/assign/rank', username='qa_member', value='<script>').status_code == 400
    assert db.memberships.find_one({'_id': member['_id']})['rank'] == 'SGT'


def test_calendar_required_before_creating_event(qa):
    _, db, clients, _, unit, _ = qa
    db.calendars.delete_many({})
    assert submit(clients['owner'], f'/units/{unit}/events', title='No calendar',
                  starts_at='2030-01-02T12:00+00:00', location='Test').status_code == 400
    assert db.events.count_documents({}) == 0
