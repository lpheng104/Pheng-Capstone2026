"""Unit-scoped Army rank catalog and live reporting-line authorization.

Rank alone never grants leadership. Owners assign roles and reporting lines.
Legacy leaders without a rank retain the SGT-equivalent leadership boundary;
explicitly assigning a junior non-NCO rank removes management permission.
"""
ARMY_RANKS = ('PVT', 'PV2', 'PFC', 'SPC', 'CPL', 'SGT', 'SSG', 'SFC', 'MSG',
              '1SG', 'SGM', 'CSM', 'SMA', 'WO1', 'CW2', 'CW3', 'CW4', 'CW5',
              '2LT', '1LT', 'CPT', 'MAJ', 'LTC', 'COL', 'BG', 'MG', 'LTG', 'GEN')
JUNIOR_RANKS = frozenset(('PVT', 'PV2', 'PFC', 'SPC'))


def can_lead(member):
    return member['role'] == 'owner' or (
        member['role'] == 'leader' and (not member.get('rank') or
        member['rank'] in ARMY_RANKS and member['rank'] not in JUNIOR_RANKS))


def in_command(actor, target, members):
    if actor['role'] == 'owner' or actor['_id'] == target['_id']:
        return True
    if not can_lead(actor):
        return False
    lookup = {m['_id']: m for m in members}
    current, seen = target, set()
    while current.get('supervisor_id'):
        parent = current['supervisor_id']
        if parent in seen or parent not in lookup:
            return False
        if parent == actor['_id']:
            return True
        seen.add(parent)
        current = lookup[parent]
    # Legacy flat units: unassigned ordinary members are managed by unit leaders.
    # An explicit reporting line always takes precedence over that fallback.
    return target['role'] == 'member' and not target.get('supervisor_id')


def event_visible(db, unit, member, event, members=None):
    if member['role'] == 'owner' or 'audience_membership_ids' not in event:
        return True
    if member['_id'] not in event['audience_membership_ids']:
        return False
    if members is None:
        members = list(db.memberships.find({'unit_id': unit['_id']}))
    creator = next((m for m in members if m['user_id'] == event['created_by']), None)
    return bool(creator and can_lead(creator) and in_command(
        creator, member, members))
