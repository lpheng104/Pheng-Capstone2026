"""Real MongoDB validation, migration idempotence and legacy-data preservation."""
from datetime import datetime, timezone
from uuid import uuid4

import pytest
from bson import ObjectId
from pymongo.errors import DuplicateKeyError, WriteError

from migrations.command_calendar import apply, verify
from migrations.group_chats import apply as groups
from migrations.run import apply as initial, load_manifest


def test_calendar_migration_preserves_populated_legacy_database(live_db):
    db = live_db.client['test_command_'+uuid4().hex]
    try:
        initial(db, *load_manifest())
        groups(db)
        owner = ObjectId()
        unit = db.units.insert_one({'name': 'Fictional migration', 'echelon': 'Squad', 'created_by': owner}).inserted_id
        event = {'unit_id': unit, 'title': 'Legacy', 'starts_at': datetime.now(timezone.utc),
                 'location': 'Test', 'uniform': '', 'details': '', 'created_by': owner}
        key = db.events.insert_one(event).inserted_id
        before = db.events.find_one({'_id': key})
        assert apply(db) == 'APPLIED 0003'
        assert apply(db) == 'ALREADY APPLIED 0003'
        verify(db)
        assert db.events.find_one({'_id': key}) == before
        assert db.calendars.count_documents({'unit_id': unit}) == 1
        with pytest.raises(DuplicateKeyError):
            db.calendars.insert_one({'unit_id': unit, 'created_by': owner, 'created_at': datetime.now(timezone.utc)})
        with pytest.raises(WriteError):
            db.calendars.insert_one({'unit_id': unit, 'created_by': owner})
        db.schema_migrations.update_one({'_id': '0003'}, {'$set': {'sha256': '0'*64}})
        with pytest.raises(RuntimeError, match='0003'):
            verify(db)
    finally:
        live_db.client.drop_database(db.name)
