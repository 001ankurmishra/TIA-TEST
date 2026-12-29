from unittest.mock import patch

from fastapi.testclient import TestClient

from app import app, calculate_total

client = TestClient(app)


def test_calculate_total_applies_tax():
    assert calculate_total(1000) == 1180


@patch("app.charge_payment", return_value="pay_123")
def test_create_and_get_order(mock_charge):
    resp = client.post("/orders", json={"customer_id": "cust_1", "subtotal_cents": 1000})
    assert resp.status_code == 201
    data = resp.json()
    assert data["total_cents"] == 1180
    assert data["payment_id"] == "pay_123"

    got = client.get(f"/orders/{data['id']}")
    assert got.status_code == 200
    assert got.json()["status"] == "paid"


@patch("app.charge_payment", return_value="pay_456")
def test_delete_order_marks_cancelled(mock_charge):
    created = client.post("/orders", json={"customer_id": "cust_2", "subtotal_cents": 500}).json()
    resp = client.delete(f"/orders/{created['id']}")
    assert resp.status_code == 204
    assert client.get(f"/orders/{created['id']}").json()["status"] == "cancelled"
