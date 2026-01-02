from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)

def test_root():
    r = client.get("/")
    assert r.status_code == 200
    assert r.json()["status"] == "ok"

# Basic flow using API key

def test_ingest_and_list():
    headers = {"X-API-Key": "adminkey123"}
    r = client.post("/content/ingest", json={"title":"t","body":"b","locale":"en"}, headers=headers)
    assert r.status_code == 200
    r2 = client.get("/content/")
    assert r2.status_code == 200
    assert len(r2.json()) >= 1

