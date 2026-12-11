"""Private messages, migration and stale-cookie revocation over actual HTTP."""
import http.cookiejar
import re
import secrets
import threading
from urllib.error import HTTPError
from urllib.parse import urlencode
from urllib.request import build_opener, HTTPCookieProcessor

from bson import ObjectId
import pytest
from werkzeug.serving import make_server

from src.app import create_app
from src.maintenance import seed


def test_real_group_http_persists_messages_and_requires_reinvite_after_unit_readdition(live_db):
    password='Fixture!'+secrets.token_urlsafe(16)
    unit=seed(live_db,password)
    owner=live_db.users.find_one({'username':'skeleton_member'})
    target=live_db.users.insert_one({'username':'group_guest','name':'Fictional group guest',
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
        with opener.open(base+path,urlencode({'csrf':csrf,**data},doseq=True).encode(),timeout=5) as response:
            return response.read()
    def denied(path):
        with pytest.raises(HTTPError) as failure:
            guest.open(base+path,timeout=5)
        assert failure.value.code==403
    try:
        post(leader,'/login',username='skeleton_member',password=password)
        post(guest,'/login',username='group_guest',password=password)
        post(leader,'/units/'+unit+'/chats',name='Private real HTTP fixture',user_ids=[str(owner['_id']),str(target)])
        chat=live_db.group_chats.find_one({'unit_id':ObjectId(unit)})
        path='/units/'+unit+'/chats/'+str(chat['_id'])
        post(guest,path+'/messages',body='Persisted private fixture')
        assert live_db.group_messages.find_one({'chat_id':chat['_id'],'author':'group_guest'})
        with leader.open(base+'/units/'+unit,timeout=5) as response:
            assert b'Persisted private fixture' not in response.read()
        post(leader,path+'/members/remove',username='group_guest')
        denied(path)
        post(leader,path+'/members',username='group_guest')
        with guest.open(base+path,timeout=5) as response:
            assert b'Persisted private fixture' in response.read()
        post(leader,'/units/'+unit+'/members/remove',username='group_guest')
        denied(path)
        post(leader,'/units/'+unit+'/members',username='group_guest')
        with guest.open(base+'/units/'+unit,timeout=5) as response:
            assert response.status==200
        denied(path)
        post(leader,path+'/members',username='group_guest')
        with guest.open(base+path,timeout=5) as response:
            assert b'Persisted private fixture' in response.read()
        assert live_db.sessions.find_one({'user_id':target})
        assert live_db.messages.count_documents({'unit_id':ObjectId(unit)})==1
    finally:
        server.shutdown()
        server.server_close()
        thread.join(timeout=5)
