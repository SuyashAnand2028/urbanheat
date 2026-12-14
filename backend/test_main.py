from main import risk, zones
from fastapi.testclient import TestClient
from main import app
client=TestClient(app)
def test_risk(): assert [risk(t) for t in [31,32,35]]==['low','moderate','high']
def test_filter(): assert len(client.get('/zones?min_temp=35').json()['features'])==2
def test_invalid(): assert client.get('/zones?min_temp=99').status_code==422
def test_geojson(): assert client.get('/zones').json()['features'][0]['geometry']['coordinates']==[77.5946,12.9716]
