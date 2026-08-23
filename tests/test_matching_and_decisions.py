import os
os.environ["DATABASE_URL"] = "sqlite:///./test_food_resilience.db"

from datetime import datetime, timedelta, timezone
from fastapi.testclient import TestClient

from app.db import Base, engine
from app.main import app

client = TestClient(app)


def setup_function():
    Base.metadata.drop_all(engine)
    Base.metadata.create_all(engine)


def make_demo():
    p=client.post('/products',json={'code':'POT','name':'Potatoes','category':'veg','default_unit':'tonne'}).json()
    prod=client.post('/organisations',json={'name':'Producer','org_type':'producer','region':'A'}).json()
    buyer=client.post('/organisations',json={'name':'Buyer','org_type':'municipality','region':'B'}).json()
    ploc=client.post('/locations',json={'organisation_id':prod['id'],'name':'farm','region':'A','latitude':59.0,'longitude':17.0}).json()
    bloc=client.post('/locations',json={'organisation_id':buyer['id'],'name':'kitchen','region':'B','latitude':59.3,'longitude':18.0}).json()
    now=datetime.now(timezone.utc)
    client.post('/offers',json={'organisation_id':prod['id'],'location_id':ploc['id'],'product_id':p['id'],'quantity':10,'unit':'tonne','unit_price':4,'available_from':now.isoformat(),'available_to':(now+timedelta(days=10)).isoformat(),'visibility':'network'})
    need=client.post('/needs',json={'organisation_id':buyer['id'],'location_id':bloc['id'],'product_id':p['id'],'quantity':7,'unit':'tonne','max_unit_price':5,'required_from':now.isoformat(),'required_to':(now+timedelta(days=5)).isoformat(),'max_distance_km':500,'priority':30}).json()
    return buyer, need


def test_proposal_does_not_commit():
    buyer, need = make_demo()
    r=client.post('/matches/propose',json={'need_id':need['id'],'policy_mode':'normal'})
    assert r.status_code==200
    prop=r.json()
    assert prop['decision_status']=='proposed'
    assert client.get('/needs').json()[0]['status']=='open'
    assert client.get('/offers').json()[0]['quantity']==10


def test_human_decision_commits():
    buyer, need = make_demo()
    prop=client.post('/matches/propose',json={'need_id':need['id'],'policy_mode':'normal'}).json()
    r=client.post('/decisions/commit',json={'action':'accept_match','object_id':prop['proposal_id'],'actor_id':'alice','actor_role':'buyer','organisation_id':buyer['id'],'rationale':'Approved municipal purchase after review.'})
    assert r.status_code==200
    assert client.get('/needs').json()[0]['status']=='allocated'
    assert client.get('/offers').json()[0]['quantity']==3
    assert len(client.get('/decisions').json())==1


def test_emergency_mode_requires_authority_and_legal_basis():
    make_demo()
    r=client.post('/decisions/commit',json={'action':'set_mode','object_id':'policy_mode','actor_id':'bob','actor_role':'regional_coordinator','rationale':'Escalate','requested_mode':'emergency'})
    assert r.status_code==403
    r=client.post('/decisions/commit',json={'action':'set_mode','object_id':'policy_mode','actor_id':'eve','actor_role':'emergency_authority','rationale':'Declared regional food emergency','requested_mode':'emergency'})
    assert r.status_code==409
    r=client.post('/decisions/commit',json={'action':'set_mode','object_id':'policy_mode','actor_id':'eve','actor_role':'emergency_authority','rationale':'Declared regional food emergency','requested_mode':'emergency','legal_basis':'Emergency food supply order 2026-09'})
    assert r.status_code==200
    assert client.get('/health').json()['policy_mode']=='emergency'

def test_buyer_cannot_accept_for_another_organisation():
    buyer, need = make_demo()
    prop=client.post('/matches/propose',json={'need_id':need['id'],'policy_mode':'normal'}).json()
    r=client.post('/decisions/commit',json={'action':'accept_match','object_id':prop['proposal_id'],'actor_id':'mallory','actor_role':'buyer','organisation_id':'not-the-buying-org','rationale':'Attempted cross-organisation approval.'})
    assert r.status_code==403
    assert client.get('/needs').json()[0]['status']=='open'
