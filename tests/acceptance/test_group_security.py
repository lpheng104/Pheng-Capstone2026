"""Isolation and membership lifecycle must hold beyond the happy-path criteria."""
from datetime import datetime, timezone
import html
import re

import pytest

from conftest import submit
from test_group_chats import create_group


def test_creator_and_global_admin_have_no_implicit_private_message_access(qa):
    _, db, clients, _, unit, _=qa
    chat,path=create_group(qa,selected=('member',))
    submit(clients['member'],path+'/messages',body='Private participant content')
    assert clients['owner'].get(path).status_code==403
    assert submit(clients['owner'],path+'/messages',body='Denied').status_code==403
    page=clients['owner'].get(path+'/members')
    assert page.status_code==200 and b'Private participant content' not in page.data
    assert b'Private participant content' not in clients['owner'].get('/units/'+str(unit)).data
    assert db.group_messages.count_documents({'chat_id':chat['_id']})==1


def test_unit_removal_and_readdition_does_not_restore_old_group_participation(qa):
    _, db, clients, people, unit, _=qa
    chat,path=create_group(qa)
    submit(clients['owner'],path+'/messages',body='Existing group history')
    old=db.memberships.find_one({'unit_id':unit,'user_id':people['member']})['_id']
    base='/units/'+str(unit)
    submit(clients['owner'],base+'/members/remove',username='qa_member')
    assert clients['member'].get(path).status_code==403
    submit(clients['owner'],base+'/members',username='qa_member')
    current=db.memberships.find_one({'unit_id':unit,'user_id':people['member']})['_id']
    assert current!=old and current not in db.group_chats.find_one({'_id':chat['_id']})['membership_ids']
    assert clients['member'].get(base).status_code==200
    assert clients['member'].get(path).status_code==403
    assert submit(clients['member'],path+'/messages',body='Denied').status_code==403
    submit(clients['owner'],path+'/members',username='qa_member')
    assert b'Existing group history' in clients['member'].get(path).data


def test_group_removal_keeps_account_unit_access_and_messages(qa):
    _, db, clients, people, unit, _=qa
    chat,path=create_group(qa)
    submit(clients['member'],path+'/messages',body='Retained attributed history')
    submit(clients['owner'],path+'/members/remove',username='qa_member')
    assert clients['member'].get('/units/'+str(unit)).status_code==200
    assert clients['member'].get(path).status_code==403
    assert submit(clients['member'],path+'/messages',body='Denied').status_code==403
    assert db.users.find_one({'_id':people['member']})
    assert db.sessions.find_one({'user_id':people['member']})
    assert db.group_messages.find_one({'chat_id':chat['_id'],'author':'qa_member'})
    assert b'Retained attributed history' in clients['owner'].get(path).data


def test_private_groups_never_leak_into_each_other_or_legacy_unit_chat(qa):
    _, db, clients, people, unit, _=qa
    base='/units/'+str(unit)
    submit(clients['owner'],base+'/members',username='qa_outsider')
    _,first=create_group(qa,name='First private group')
    _,second=create_group(qa,selected=('owner','outsider'),name='Second private group')
    submit(clients['outsider'],second+'/messages',body='Second-group secret fixture')
    assert b'Second-group secret fixture' not in clients['member'].get(first).data
    assert b'Second private group' not in clients['member'].get(base).data
    assert clients['member'].get(second).status_code==403
    assert submit(clients['member'],second+'/messages',body='Denied').status_code==403
    assert db.messages.count_documents({'unit_id':unit})==0
    assert db.memberships.find_one({'unit_id':unit,'user_id':people['outsider']})


def test_wrong_unit_chat_id_is_not_a_cross_unit_read_or_write(qa):
    _, db, clients, people, unit, _=qa
    _,path=create_group(qa)
    chat_id=path.rsplit('/',1)[-1]
    other=db.units.insert_one({'name':'Other unit','echelon':'Squad','created_by':people['owner']}).inserted_id
    db.memberships.insert_one({'unit_id':other,'user_id':people['owner'],'role':'owner','rank':''})
    wrong='/units/'+str(other)+'/chats/'+chat_id
    assert clients['owner'].get(wrong).status_code==404
    assert submit(clients['owner'],wrong+'/messages',body='Denied').status_code==404
    assert submit(clients['owner'],wrong+'/members',username='qa_member').status_code==404
    assert db.group_messages.count_documents({})==0
    assert unit!=other


@pytest.mark.parametrize('selected', [[],['not-an-id'],['000000000000000000000000']])
def test_invalid_or_empty_selection_creates_no_partial_group(qa,selected):
    _,db,clients,_,unit,_=qa
    response=submit(clients['owner'],'/units/'+str(unit)+'/chats',name='Rejected',user_ids=selected)
    assert response.status_code in (302,400)
    assert db.group_chats.count_documents({})==0


def test_duplicate_selected_user_is_added_only_once(qa):
    _,db,clients,people,unit,_=qa
    response=submit(clients['owner'],'/units/'+str(unit)+'/chats',name='Single participant',
                    user_ids=[str(people['member'])]*2)
    assert response.status_code==302
    assert len(db.group_chats.find_one({'unit_id':unit})['membership_ids'])==1


def test_history_paginates_past_one_hundred_without_dropping_stored_messages(qa):
    _,db,clients,people,unit,_=qa
    chat,path=create_group(qa)
    for i in range(105):
        db.group_messages.insert_one({'unit_id':unit,'chat_id':chat['_id'],'author_id':people['owner'],
            'author':'qa_owner','body':f'History {i:03d}','created_at':datetime.now(timezone.utc)})
    latest=clients['member'].get(path).data
    assert b'History 104' in latest and b'History 005' in latest and b'History 004' not in latest
    older=html.unescape(re.search(rb'href="([^"]+before=[^"]+)"',latest)[1].decode())
    previous=clients['member'].get(older).data
    assert b'History 000' in previous and b'History 004' in previous and b'History 005' not in previous
    assert b'Older messages' not in previous
    assert db.group_messages.count_documents({'chat_id':chat['_id']})==105
    assert clients['member'].get(path+'?before=invalid').status_code==400


def test_group_names_and_message_markup_are_escaped_and_length_is_enforced(qa):
    _,db,clients,_,_,_=qa
    chat,path=create_group(qa,name='<script>alert(1)</script>')
    markup='<img src=x onerror=alert(1)>'
    submit(clients['member'],path+'/messages',body=markup)
    page=clients['owner'].get(path).data
    assert b'<script>alert(1)</script>' not in page and b'&lt;script&gt;' in page
    assert markup.encode() not in page and b'&lt;img' in page
    submit(clients['member'],path+'/messages',body='x'*2000)
    submit(clients['member'],path+'/messages',body='x'*2001)
    assert db.group_messages.count_documents({'chat_id':chat['_id']})==2


def test_role_downgrade_revokes_management_without_revoking_selected_participation(qa):
    _,db,clients,people,unit,_=qa
    db.memberships.update_one({'unit_id':unit,'user_id':people['member']},{'$set':{'role':'leader'}})
    _,path=create_group(qa,selected=('member',))
    assert clients['member'].get(path+'/members').status_code==200
    submit(clients['owner'],'/units/'+str(unit)+'/members/'+str(people['member']),role='member',rank='')
    assert clients['member'].get(path).status_code==200
    assert clients['member'].get(path+'/members').status_code==403
    assert submit(clients['member'],path+'/members',username='qa_outsider').status_code==403


def test_leader_can_create_and_manage_without_implicit_body_access(qa):
    _,db,clients,people,unit,_=qa
    db.memberships.update_one({'unit_id':unit,'user_id':people['member']},{'$set':{'role':'leader'}})
    leader=db.memberships.find_one({'unit_id':unit,'user_id':people['member']})
    db.memberships.insert_one({'unit_id':unit,'user_id':people['outsider'],'role':'member','rank':'PVT','supervisor_id':leader['_id']})
    submit(clients['member'],'/units/'+str(unit)+'/chats',name='Leader-created',user_ids=[str(people['outsider'])])
    chat=db.group_chats.find_one({'unit_id':unit,'name':'Leader-created'})
    path='/units/'+str(unit)+'/chats/'+str(chat['_id'])
    assert clients['member'].get(path).status_code==403
    assert clients['member'].get(path+'/members').status_code==200
    submit(clients['member'],path+'/members',username='qa_member')
    assert clients['member'].get(path).status_code==200
