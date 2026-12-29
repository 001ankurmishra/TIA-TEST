from unittest.mock import patch
from fastapi.testclient import TestClient
from app import app

client = TestClient(app)


@patch("app.charge_payment", return_value="pay_1")
def test_create_order(_mock):
    r = client.post("/orders", json={"customer_id": "c1", "subtotal_cents": 500})
    assert r.status_code == 201
    assert r.json()["total_cents"] == 500


@patch("app.charge_payment", return_value="pay_2")
def test_get_order(_mock):
    oid = client.post("/orders", json={"customer_id": "c2", "subtotal_cents": 300}).json()["id"]
    assert client.get(f"/orders/{oid}").status_code == 200
