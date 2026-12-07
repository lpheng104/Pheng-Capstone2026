"""Actual additive upgrade, schema validation and idempotence on MongoDB 8."""
from contextlib import contextmanager
from datetime import datetime, timezone
from uuid import uuid4

from pymongo.errors import DuplicateKeyError, WriteError
import pytest

from migrations.run import apply, load_manifest
from migrations.group_chats import apply as apply_groups
from src.maintenance import seed
from src.persistence import verify_schema


@contextmanager
def initial_database(live_db):
    database=live_db.client['test_group_'+uuid4().hex]
    try:
        assert apply(database,*load_manifest())=='APPLIED 0001'
        yield database
    finally:
        assert database.name.startswith('test_group_')
        live_db.client.drop_database(database.name)


def test_populated_initial_database_upgrades_without_rewriting_legacy_data(live_db):
    with initial_database(live_db) as db:
        seed(db,'Disposable!FixtureOnly1')
        legacy={name:list(db[name].find()) for name in db.list_collection_names() if name!='schema_migrations'}
        with pytest.raises(RuntimeError,match='0002'):
            verify_schema(db)
        assert apply_groups(db)=='APPLIED 0002'
        assert apply_groups(db)=='ALREADY APPLIED 0002'
        with pytest.raises(RuntimeError,match='0003'):
            verify_schema(db)
        from migrations.command_calendar import apply as apply_commands
        assert apply_commands(db)=='APPLIED 0003'
        verify_schema(db)
        assert {name:list(db[name].find()) for name in legacy}==legacy
        assert db.schema_migrations.count_documents({})==3
        user=db.users.find_one({})
        unit=db.units.find_one({})
        membership=db.memberships.find_one({})
        chat={'unit_id':unit['_id'],'name':'Migration fixture','name_key':'migration fixture',
              'membership_ids':[membership['_id']],'created_by':user['_id'],
              'created_at':datetime.now(timezone.utc)}
        db.group_chats.insert_one(chat.copy())
        with pytest.raises(DuplicateKeyError):
            db.group_chats.insert_one(chat.copy())
        other=db.units.insert_one({'name':'Other migration unit','echelon':'Squad','created_by':user['_id']}).inserted_id
        db.group_chats.insert_one({**chat,'unit_id':other})
        with pytest.raises(WriteError):
            db.group_messages.insert_one({'unit_id':unit['_id'],'body':'Missing required fields'})
        # The old ledger/manifest still verifies independently; old code can ignore
        # the additive collections, but cannot render their private content.
        assert apply(db,*load_manifest())=='ALREADY APPLIED 0001'


def test_unversioned_group_data_is_not_adopted_or_erased_implicitly(live_db):
    with initial_database(live_db) as db:
        seed(db,'Disposable!FixtureOnly1')
        key=db.group_chats.insert_one({'legacy_custom_data':'Preserve this'}).inserted_id
        with pytest.raises(ValueError,match='adoption'):
            apply_groups(db)
        assert db.group_chats.find_one({'_id':key})['legacy_custom_data']=='Preserve this'
        assert db.users.count_documents({})==1
        assert db.schema_migrations.find_one({'_id':'0002'}) is None
        assert 'group_messages' not in db.list_collection_names()


def test_group_migration_requires_the_original_manifest_checksum(live_db):
    with initial_database(live_db) as db:
        db.schema_migrations.update_one({'_id':'0001'},{'$set':{'sha256':'0'*64}})
        with pytest.raises(ValueError,match='0001'):
            apply_groups(db)
        assert 'group_chats' not in db.list_collection_names()
        assert db.schema_migrations.find_one({'_id':'0002'}) is None


def test_changed_applied_group_manifest_is_rejected(live_db):
    live_db.schema_migrations.update_one({'_id':'0002'},{'$set':{'sha256':'0'*64}})
    with pytest.raises(ValueError,match='differs'):
        apply_groups(live_db)
    with pytest.raises(RuntimeError,match='0002'):
        verify_schema(live_db)
