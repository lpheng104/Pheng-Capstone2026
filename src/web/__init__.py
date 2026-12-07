"""C1: convert service results into the server-rendered unit page."""
from flask import render_template

from src.messaging import messages_for_authorized_unit
from src.scheduling import events_for_authorized_roster
from src.unit_access import roster
from src.group_chats import catalog


def render_unit(store, unit_id, user_id):
    unit, member, members = roster(store, unit_id, user_id)
    chats,managed_chats=catalog(store,unit,member)
    return render_template('unit.html', unit=unit, member=member, members=members,
                           messages=messages_for_authorized_unit(store, unit),
                           events=events_for_authorized_roster(store, unit, member, members, user_id),
                           calendar=store.one('calendars', {'unit_id': unit['_id']}),
                           chats=chats,managed_chats=managed_chats)
