from fastapi.testclient import TestClient
from backend.main import app
client=TestClient(app)
def test_health(): assert client.get('/health').status_code==200
def test_normal_reading():
 r=client.post('/readings',json={'device_id':'test','heart_rate':75,'spo2':98,'temperature':36.8}); assert r.status_code==200 and r.json()['state']=='NORMAL'
def test_alert():
 r=client.post('/readings',json={'device_id':'test','heart_rate':130,'spo2':98,'temperature':36.8}); assert r.json()['state']=='ALERT'
