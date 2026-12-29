from fastapi.testclient import TestClient

from app import app

client = TestClient(app)


def test_charge_and_duplicate_conflict():
    payload = {"order_id": "ord_unique_1", "amount_cents": 2500, "customer_id": "cust_1"}
    r1 = client.post("/payments/charge", json=payload)
    assert r1.status_code == 201
    payment_id = r1.json()["payment_id"]

    r2 = client.post("/payments/charge", json=payload)
    assert r2.status_code == 409

    r3 = client.get(f"/payments/{payment_id}")
    assert r3.status_code == 200
    assert r3.json()["status"] == "succeeded"
