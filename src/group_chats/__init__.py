"""Group authorization binds participation to a current unit-membership instance."""
from bson import ObjectId

from src.unit_access import AccessDenied, authorized_unit
from src.command_policy import can_lead, in_command


class GroupNotFound(Exception):
    pass


def authorized_chat(store,unit_id,chat_id,user_id,manage=False):
    unit,member=authorized_unit(store,unit_id,user_id)
    if not ObjectId.is_valid(chat_id):
        raise GroupNotFound()
    chat=store.one('group_chats',{'_id':ObjectId(chat_id),'unit_id':unit['_id']})
    if not chat:
        raise GroupNotFound()
    if manage:
        if not can_lead(member):
            raise AccessDenied()
        if member['role'] != 'owner':
            members = store.many('memberships', {'unit_id': unit['_id']})
            participants = [m for m in members if m['_id'] in chat['membership_ids']]
            if any(not in_command(member, target, members) for target in participants):
                raise AccessDenied()
    elif member['_id'] not in chat['membership_ids']:
        raise AccessDenied()
    return unit,member,chat


def catalog(store,unit,member):
    if can_lead(member):
        managed=store.many('group_chats',{'unit_id':unit['_id']},[('name_key',1)])
        visible=[chat for chat in managed if member['_id'] in chat['membership_ids']]
        if member['role'] != 'owner':
            members = store.many('memberships', {'unit_id': unit['_id']})
            managed = [chat for chat in managed if all(in_command(member, m, members)
                       for m in members if m['_id'] in chat['membership_ids'])]
    else:
        visible=store.many('group_chats',{'unit_id':unit['_id'],'membership_ids':member['_id']},[('name_key',1)])
        managed=[]
    return visible,managed


def history(store,unit,chat,before=None):
    query={'unit_id':unit['_id'],'chat_id':chat['_id']}
    if before:
        query['_id']={'$lt':before}
    rows=store.many('group_messages',query,[('_id',-1)],limit=101)
    older=rows[99]['_id'] if len(rows)>100 else None
    return rows[:100][::-1],older
