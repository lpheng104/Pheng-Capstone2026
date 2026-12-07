"""FR-UNIT-03 security regressions: current membership, not stale login state."""
from datetime import datetime, timezone

from bson import ObjectId
import pytest

from conftest import submit


def test_existing_session_loses_all_unit_access_but_keeps_account_other_unit_and_history(qa):
    app, db, clients, people, unit, _ = qa
    owner, member = clients['owner'], clients['member']
    base = '/units/'+str(unit)
    other = db.units.insert_one({'name': 'Other fictional unit', 'echelon': 'Squad',
                                 'created_by': people['member']}).inserted_id
    db.memberships.insert_one({'unit_id':other, 'user_id':people['member'], 'role':'owner', 'rank':''})
    message = db.messages.insert_one({'unit_id':unit,'author_id':people['member'],
                                      'author':'qa_member','body':'Retained fictional history',
                                      'created_at':datetime.now(timezone.utc)}).inserted_id
    event = ObjectId()
    response = db.responses.insert_one({'event_id':event,'user_id':people['member'],
                                        'status':'attending'}).inserted_id
    with member.session_transaction() as session:
        old_auth_token = session['auth_token']
    assert submit(owner,base+'/members/remove',username='  QA_MEMBER  ').status_code == 302
    assert member.get(base).status_code == 403
    for path, data in (
        ('/messages',{'body':'Denied'}), ('/members',{'username':'qa_outsider'}),
        ('/members/'+str(people['outsider']),{'role':'leader','rank':''}),
        ('/members/remove',{'username':'qa_owner'}), ('/events',{}),
        ('/events/'+str(event)+'/respond',{'status':'attending'}),
        ('/events/'+str(event)+'/delete',{}),
    ):
        assert submit(member,base+path,**data).status_code == 403, path
    assert member.get(base+'/events/'+str(event)+'/delete').status_code == 403
    assert db.users.find_one({'_id':people['member']})
    assert db.sessions.find_one({'token':old_auth_token})
    assert db.messages.find_one({'_id':message}) and db.responses.find_one({'_id':response})
    assert member.get('/units/'+str(other)).status_code == 200
    assert member.get('/').status_code == 200
    assert str(unit).encode() not in member.get('/').data


def test_leader_can_remove_ordinary_member(qa):
    _, db, clients, people, unit, _ = qa
    db.memberships.insert_one({'unit_id':unit,'user_id':people['outsider'],'role':'leader','rank':''})
    assert submit(clients['outsider'],'/units/'+str(unit)+'/members/remove',username='qa_member').status_code == 302
    assert clients['member'].get('/units/'+str(unit)).status_code == 403


@pytest.mark.parametrize('actor', ['owner','outsider'])
def test_owner_is_protected_from_removal(qa, actor):
    _, db, clients, people, unit, _ = qa
    db.memberships.insert_one({'unit_id':unit,'user_id':people['outsider'],'role':'leader','rank':''})
    assert submit(clients[actor],'/units/'+str(unit)+'/members/remove',username='qa_owner').status_code == 403
    assert db.memberships.find_one({'unit_id':unit,'user_id':people['owner'],'role':'owner'})


def test_only_owner_can_remove_another_leader(qa):
    _, db, clients, people, unit, _ = qa
    db.memberships.update_one({'unit_id':unit,'user_id':people['member']},{'$set':{'role':'leader'}})
    db.memberships.insert_one({'unit_id':unit,'user_id':people['outsider'],'role':'leader','rank':''})
    endpoint='/units/'+str(unit)+'/members/remove'
    assert submit(clients['outsider'],endpoint,username='qa_member').status_code == 403
    assert db.memberships.find_one({'unit_id':unit,'user_id':people['member']})
    assert submit(clients['owner'],endpoint,username='qa_member').status_code == 302
    assert not db.memberships.find_one({'unit_id':unit,'user_id':people['member']})


def test_other_unit_owner_has_no_cross_unit_removal_privilege(qa):
    _, db, clients, people, unit, _ = qa
    other=ObjectId()
    db.memberships.insert_one({'unit_id':other,'user_id':people['outsider'],'role':'owner','rank':''})
    assert submit(clients['outsider'],'/units/'+str(unit)+'/members/remove',username='qa_member').status_code == 403
    assert db.memberships.find_one({'unit_id':unit,'user_id':people['member']})


@pytest.mark.parametrize('csrf', [None,'tampered'])
def test_remove_requires_csrf_and_get_never_removes(qa, csrf):
    _, db, clients, people, unit, _ = qa
    endpoint='/units/'+str(unit)+'/members/remove'
    data={'username':'qa_member'}
    if csrf is not None:
        data['csrf']=csrf
    assert clients['owner'].post(endpoint,data=data).status_code == 400
    assert clients['owner'].get(endpoint).status_code == 405
    assert db.memberships.find_one({'unit_id':unit,'user_id':people['member']})


def test_repeat_removal_is_safe_and_does_not_remove_another_membership(qa):
    _, db, clients, people, unit, _ = qa
    endpoint='/units/'+str(unit)+'/members/remove'
    for _ in range(2):
        assert submit(clients['owner'],endpoint,username='qa_member').status_code == 302
    assert b'User is not a member of this unit, remove user request cancelled.' in clients['owner'].get('/units/'+str(unit)).data
    assert db.memberships.count_documents({'unit_id':unit}) == 1
    assert db.memberships.find_one({'unit_id':unit,'user_id':people['owner']})


@pytest.mark.parametrize('username', ['', 'x'*33])
def test_invalid_removal_input_never_writes(qa, username):
    _, db, clients, _, unit, _ = qa
    assert submit(clients['owner'],'/units/'+str(unit)+'/members/remove',username=username).status_code == 400
    assert db.memberships.count_documents({'unit_id':unit}) == 2
