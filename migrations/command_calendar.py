"""Forward-only 0003: explicit calendars and optional command/event-scope fields."""
import hashlib
import json
from datetime import datetime, timezone
from pathlib import Path

from migrations.group_chats import verify as verify_groups


def load_manifest():
    data = json.loads(Path(__file__).with_name('0003_command_calendar.json').read_text(encoding='utf-8'))
    digest = hashlib.sha256(json.dumps(data, sort_keys=True, separators=(',', ':')).encode()).hexdigest()
    return data, digest


def verify(db):
    manifest, digest = load_manifest()
    row = db.schema_migrations.find_one({'_id': manifest['version']})
    if not row or row.get('sha256') != digest:
        raise RuntimeError('Calendar/command schema is not ready. Apply migration 0003.')


def apply(db):
    verify_groups(db)
    manifest, digest = load_manifest()
    prior = db.schema_migrations.find_one({'_id': manifest['version']})
    if prior:
        verify(db)
        return 'ALREADY APPLIED 0003'
    # Quiesce writes and retain a backup before running any schema migration.
    if 'calendars' in db.list_collection_names() and db.calendars.find_one({}):
        raise ValueError('Unversioned calendars require operator inspection; no automatic adoption.')
    for collection in manifest['collections']:
        opts = {'validator': collection['validator'], 'validationLevel': 'strict', 'validationAction': 'error'}
        if collection['name'] in db.list_collection_names():
            db.command('collMod', collection['name'], **opts)
        else:
            db.create_collection(collection['name'], **opts)
        for index in collection['indexes']:
            db[collection['name']].create_index([tuple(k) for k in index['keys']],
                                               **{k: v for k, v in index.items() if k != 'keys'})
    for collection in manifest['update_collections']:
        db.command('collMod', collection['name'], validator=collection['validator'],
                   validationLevel='strict', validationAction='error')
    # Existing scheduled events preserve their unit-wide visibility. Empty units
    # remain without a calendar so leaders explicitly request one in the new UI.
    for unit_id in db.events.distinct('unit_id'):
        unit = db.units.find_one({'_id': unit_id})
        if not unit:
            raise ValueError('Orphan event unit requires inspection before migration.')
        db.calendars.update_one({'unit_id': unit_id}, {'$setOnInsert': {
            'created_by': unit['created_by'], 'created_at': datetime.now(timezone.utc)}}, upsert=True)
    db.schema_migrations.insert_one({'_id': '0003', 'sha256': digest, 'applied_at': datetime.now(timezone.utc)})
    return 'APPLIED 0003'
