"""All written FR-CHAT-01..05 criteria exercised on selectable private groups."""
from datetime import datetime

import pytest

from conftest import submit


CASES = [f'FR-CHAT-{number:02d}-AC{criterion}'
         for number, count in ((1,5),(2,6),(3,5),(4,5),(5,5))
         for criterion in range(1,count+1)]


def create_group(qa, selected=('owner','member'), name='Fictional private group'):
    _, db, clients, people, unit, _ = qa
    response=submit(clients['owner'],'/units/'+str(unit)+'/chats',name=name,
                    user_ids=[str(people[person]) for person in selected])
    assert response.status_code==302
    chat=db.group_chats.find_one({'unit_id':unit,'name':name})
    assert chat
    return chat, '/units/'+str(unit)+'/chats/'+str(chat['_id'])


@pytest.mark.parametrize('case',CASES)
def test_group_criterion(qa,case):
    _, db, clients, people, unit, _ = qa
    owner,member,outsider=(clients[k] for k in ('owner','member','outsider'))
    base='/units/'+str(unit)
    requirement,criterion=case.rsplit('-',1)
    if requirement=='FR-CHAT-01':
        if criterion=='AC1':
            page=owner.get(base).data
            assert b'Create group chat' in page and b'name="user_ids"' in page
            assert str(people['member']).encode() in page
        elif criterion=='AC2':
            chat,path=create_group(qa)
            assert owner.get(path).status_code==200 and member.get(path).status_code==200
            assert len(chat['membership_ids'])==2
        elif criterion=='AC3':
            create_group(qa)
            response=submit(owner,base+'/chats',name='  FICTIONAL PRIVATE GROUP  ',
                            user_ids=[str(people['owner'])])
            assert response.status_code==302
            assert db.group_chats.count_documents({})==1
            assert b'Group chat name already exists, create group chat request cancelled.' in owner.get(base).data
        elif criterion=='AC4':
            assert submit(owner,base+'/chats',name='Rejected group',
                          user_ids=[str(people['member']),str(people['outsider'])]).status_code==302
            assert db.group_chats.count_documents({})==0
            assert b'User is not a member of this unit.' in owner.get(base).data
        else:
            assert submit(member,base+'/chats',name='Denied',user_ids=[str(people['member'])]).status_code==403
            assert db.group_chats.count_documents({})==0
        return

    selected=('owner',) if requirement=='FR-CHAT-02' or (requirement=='FR-CHAT-05' and criterion=='AC4') else ('owner','member')
    chat,path=create_group(qa,selected)
    manage=path+'/members'
    if requirement=='FR-CHAT-02':
        if criterion=='AC1':
            page=owner.get(manage).data
            assert b'Add participant' in page and b'name="username"' in page
        else:
            username={'AC2':'qa_member','AC3':'qa_outsider','AC4':'qa_missing',
                      'AC5':'qa_owner','AC6':'qa_outsider'}[criterion]
            response=submit(member if criterion=='AC6' else owner,manage,username=username)
            if criterion=='AC2':
                assert response.status_code==302 and member.get(path).status_code==200
            elif criterion=='AC6':
                assert response.status_code==403
            else:
                wanted={'AC3':b'User is not a member of this unit, add user request cancelled.',
                        'AC4':b'Invalid user, add user request cancelled.',
                        'AC5':b'User is already a member of this group chat, add user request cancelled.'}[criterion]
                assert response.status_code==302 and wanted in owner.get(manage).data
                assert len(db.group_chats.find_one({'_id':chat['_id']})['membership_ids'])==1
    elif requirement=='FR-CHAT-03':
        if criterion=='AC1':
            page=owner.get(manage).data
            assert b'Remove participant' in page and b'name="username"' in page
        else:
            username={'AC2':'qa_member','AC3':'qa_outsider','AC4':'qa_missing','AC5':'qa_owner'}[criterion]
            response=submit(member if criterion=='AC5' else owner,manage+'/remove',username=username)
            if criterion=='AC2':
                assert response.status_code==302 and member.get(path).status_code==403
            elif criterion=='AC5':
                assert response.status_code==403
            else:
                wanted=(b'User is not a member of this group chat, remove user request cancelled.'
                        if criterion=='AC3' else b'Invalid user, remove user request cancelled.')
                assert response.status_code==302 and wanted in owner.get(manage).data
                assert len(db.group_chats.find_one({'_id':chat['_id']})['membership_ids'])==2
    elif requirement=='FR-CHAT-04':
        if criterion=='AC4':
            submit(owner,base+'/members',username='qa_outsider')
            assert submit(outsider,path+'/messages',body='Denied').status_code==403
            assert db.group_messages.count_documents({})==0
        elif criterion=='AC3':
            assert submit(member,path+'/messages',body='  ').status_code==302
            assert b'Message cannot be empty.' in member.get(path).data
            assert db.group_messages.count_documents({})==0
        else:
            assert submit(member,path+'/messages',body='Fictional private message').status_code==302
            message=db.group_messages.find_one({'chat_id':chat['_id']})
            assert message and message['body']=='Fictional private message'
            if criterion in ('AC1','AC2'):
                assert b'Fictional private message' in owner.get(path).data
                assert b'Fictional private message' in member.get(path).data
            else:
                assert message['author']=='qa_member' and message['author_id']==people['member']
                assert isinstance(message['created_at'],datetime)
    else:
        submit(owner,path+'/messages',body='Previously stored private message')
        if criterion=='AC1':
            assert b'Previously stored private message' in member.get(path).data
        elif criterion=='AC2':
            assert db.group_messages.find_one({'chat_id':chat['_id'],'unit_id':unit,
                                                'body':'Previously stored private message'})
        elif criterion=='AC3':
            submit(owner,manage+'/remove',username='qa_member')
            assert member.get(path).status_code==403
        elif criterion=='AC4':
            assert member.get(path).status_code==403
            submit(owner,manage,username='qa_member')
            assert b'Previously stored private message' in member.get(path).data
        else:
            submit(owner,base+'/members',username='qa_outsider')
            assert outsider.get(path).status_code==403
