"""C3: enforce unit membership before returning protected data."""
from bson import ObjectId


class UnitNotFound(Exception):
    pass


class AccessDenied(Exception):
    pass


def authorized_unit(store, unit_id, user_id):
    if not ObjectId.is_valid(unit_id):
        raise UnitNotFound()
    unit = store.one('units', {'_id': ObjectId(unit_id)})
    if not unit:
        raise UnitNotFound()
    member = store.one('memberships', {'unit_id': unit['_id'], 'user_id': user_id})
    if not member:
        raise AccessDenied()
    return unit, member


def roster(store, unit_id, user_id):
    unit, member = authorized_unit(store, unit_id, user_id)
    members = store.many('memberships', {'unit_id': unit['_id']})
    users = {row['_id']: row for row in store.many('users', {'_id': {'$in': [m['user_id'] for m in members]}})}
    for row in members:
        row['user'] = users.get(row['user_id'], {'name': 'Unavailable account', 'username': 'unavailable'})
    return unit, member, members
