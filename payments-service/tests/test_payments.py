from fastapi.testclient import TestClient
from app import app

client = TestClient(app)


def test_charge():
    r = client.post("/payments/charge", json={"order_id": "o1", "amount_cents": 500})
    assert r.status_code == 201
    assert r.json()["status"] == "ok"
