"""Real MongoDB 8 integration, explicitly isolated from Atlas."""
from datetime import datetime, timezone
from uuid import uuid4

from bson import ObjectId
from pymongo.errors import DuplicateKeyError, WriteError
import pytest

from migrations.run import apply, load_manifest
from src.persistence import Store, verify_schema


def test_real_migration_ledger_and_validator(live_db):
    assert apply(live_db, *load_manifest()) == 'ALREADY APPLIED 0001'
    verify_schema(live_db)
    with pytest.raises(WriteError) as failure:
        live_db.users.insert_one({'username': 'fictional_incomplete'})
    assert failure.value.code == 121


def test_real_unique_username_survives_duplicate_write(live_db):
    user = {'username':'fictional_unique', 'name':'Synthetic', 'password_hash':uuid4().hex}
    live_db.users.insert_one(user.copy())
    with pytest.raises(DuplicateKeyError):
        live_db.users.insert_one(user.copy())
    assert live_db.users.count_documents({'username': user['username']}) == 1


def test_real_message_read_through_store(live_db, fictional_data):
    unit = ObjectId()
    body = fictional_data['happy']['message']
    live_db.messages.insert_one({'unit_id':unit, 'author_id':ObjectId(),
                                 'author':'fictional', 'body':body,
                                 'created_at':datetime.now(timezone.utc)})
    assert Store(live_db).many('messages', {'unit_id':unit})[0]['body'] == body
    assert Store(live_db).many('messages', {'unit_id':ObjectId()}) == []


def test_member_removal_real_http_and_mongodb_rejects_existing_session(live_db):
    import http.cookiejar
    import re
    import secrets
    import threading
    from urllib.error import HTTPError
    from urllib.parse import urlencode
    from urllib.request import build_opener, HTTPCookieProcessor
    from werkzeug.serving import make_server
    from src.app import create_app
    from src.maintenance import seed

    password='Fixture!'+secrets.token_urlsafe(16)
    unit=seed(live_db,password)
    owner=live_db.users.find_one({'username':'skeleton_member'})
    target=live_db.users.insert_one({'username':'removal_guest','name':'Fictional removal guest',
                                    'password_hash':owner['password_hash']}).inserted_id
    live_db.memberships.insert_one({'unit_id':ObjectId(unit),'user_id':target,'role':'member','rank':''})
    app=create_app({'TESTING':True,'SECRET_KEY':secrets.token_urlsafe(32),
                    'ADMIN_USERNAME':'skeleton_member','ADMIN_SETUP_TOKEN':secrets.token_urlsafe(32)},live_db)
    server=make_server('127.0.0.1',0,app)
    thread=threading.Thread(target=server.serve_forever,daemon=True)
    thread.start()
    base=f'http://127.0.0.1:{server.server_port}'
    leader=build_opener(HTTPCookieProcessor(http.cookiejar.CookieJar()))
    guest=build_opener(HTTPCookieProcessor(http.cookiejar.CookieJar()))

    def post(opener,path,**data):
        with opener.open(base+'/login',timeout=5) as response:
            csrf=re.search(r'name="csrf" value="([^"]+)"',response.read().decode())[1]
        with opener.open(base+path,urlencode({'csrf':csrf,**data}).encode(),timeout=5) as response:
            return response.read()
    try:
        post(leader,'/login',username='skeleton_member',password=password)
        post(guest,'/login',username='removal_guest',password=password)
        with guest.open(base+'/units/'+unit,timeout=5) as response:
            assert response.status==200
        page=post(leader,'/units/'+unit+'/members/remove',username='removal_guest')
        assert b'Member removed.' in page
        assert live_db.memberships.find_one({'unit_id':ObjectId(unit),'user_id':target}) is None
        with pytest.raises(HTTPError) as denied:
            guest.open(base+'/units/'+unit,timeout=5)
        assert denied.value.code==403
        assert live_db.users.find_one({'_id':target})
        assert live_db.sessions.find_one({'user_id':target})
        assert live_db.messages.count_documents({'unit_id':ObjectId(unit)})==1
    finally:
        server.shutdown()
        server.server_close()
        thread.join(timeout=5)
