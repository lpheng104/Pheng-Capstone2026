"""C5: assemble upcoming events and attendance intentions for current members."""
from src.unit_access import roster
from src.command_policy import can_lead, event_visible, in_command


def event_roster(store, unit_id, user_id):
    unit, actor, members = roster(store, unit_id, user_id)
    return events_for_authorized_roster(store, unit, actor, members, user_id)


def events_for_authorized_roster(store, unit, actor, members, user_id):
    """Reuse only the authorized roster already fetched for this HTTP request."""
    events = store.many('events', {'unit_id': unit['_id']},
                        [('starts_at', 1), ('_id', 1)])
    events = [e for e in events if event_visible(store.database, unit, actor, e, members)]
    by_event = {}
    for response in store.many('responses', {'event_id': {'$in': [e['_id'] for e in events]}}):
        by_event.setdefault(response['event_id'], {})[str(response['user_id'])] = response['status']
    for event in events:
        responses = by_event.get(event['_id'], {})
        event['mine'] = responses.get(str(user_id), 'pending')
        event['attendance'] = [
            {'name': member['user']['name'],
             'status': responses.get(str(member['user_id']), 'pending')}
            for member in members if in_command(actor, member, members)
        ] if can_lead(actor) else []
    return events
