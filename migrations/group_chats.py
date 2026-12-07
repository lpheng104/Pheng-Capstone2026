"""Additive group-chat schema; never rewrites initial data or migration 0001."""
import hashlib
import json
from datetime import datetime, timezone
from pathlib import Path

from migrations.run import load_manifest as initial_manifest


def load_manifest():
    manifest=json.loads(Path(__file__).with_name('0002_group_chats.json').read_text(encoding='utf-8'))
    canonical=json.dumps(manifest,sort_keys=True,separators=(',',':')).encode()
    return manifest,hashlib.sha256(canonical).hexdigest()


def verify(database):
    manifest,digest=load_manifest()
    row=database.schema_migrations.find_one({'_id':manifest['version']})
    if not row or row.get('sha256')!=digest:
        raise RuntimeError('Group-chat schema is not ready. Apply migration 0002; see docs/group-chat-review.md.')


def apply(database):
    initial,digest=initial_manifest()
    prerequisite=database.schema_migrations.find_one({'_id':initial['version']})
    if not prerequisite or prerequisite.get('sha256')!=digest:
        raise ValueError('Apply and verify migration 0001 before 0002.')
    manifest,digest=load_manifest()
    prior=database.schema_migrations.find_one({'_id':manifest['version']})
    if prior:
        if prior.get('sha256')!=digest:
            raise ValueError('Applied group-chat manifest differs; create a new migration.')
        return 'ALREADY APPLIED 0002'
    # Stop web writes and use a single migration operator. Fail before changing
    # anything if unversioned group data would need an explicit adoption plan.
    existing=set(database.list_collection_names())
    for spec in manifest['collections']:
        if spec['name'] in existing and database[spec['name']].find_one({}) is not None:
            raise ValueError('Unversioned group data exists; use an explicit adoption migration.')
    for spec in manifest['collections']:
        options={'validator':spec['validator'],'validationLevel':'strict','validationAction':'error'}
        if spec['name'] in existing:
            database.command('collMod',spec['name'],**options)
        else:
            database.create_collection(spec['name'],**options)
        for index in spec['indexes']:
            database[spec['name']].create_index([tuple(key) for key in index['keys']],
                **{k:v for k,v in index.items() if k!='keys'})
    database.schema_migrations.insert_one({'_id':'0002','sha256':digest,'applied_at':datetime.now(timezone.utc)})
    return 'APPLIED 0002'
