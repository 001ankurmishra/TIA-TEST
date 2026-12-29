import os
import uuid
from typing import Optional

import httpx
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field

app = FastAPI(title="Orders Service")

PAYMENTS_BASE_URL = os.environ.get("PAYMENTS_BASE_URL", "http://payments.internal:8001")
TAX_RATE = float(os.environ.get("TAX_RATE", "0.18"))

_ORDERS: dict[str, dict] = {}


class OrderCreate(BaseModel):
    customer_id: str = Field(..., min_length=1)
    subtotal_cents: int = Field(..., gt=0)
    coupon_code: Optional[str] = None


class OrderResponse(BaseModel):
    id: str
    customer_id: str
    total_cents: int
    status: str
    payment_id: Optional[str] = None


def calculate_total(subtotal_cents: int) -> int:
    return int(round(subtotal_cents * (1.0 + TAX_RATE)))


def charge_payment(order_id: str, amount_cents: int, customer_id: str) -> str:
    url = f"{PAYMENTS_BASE_URL}/payments/charge"
    resp = httpx.post(
        url,
        json={"order_id": order_id, "amount_cents": amount_cents, "customer_id": customer_id},
        timeout=5.0,
    )
    if resp.status_code == 409:
        raise HTTPException(status_code=409, detail="duplicate payment")
    resp.raise_for_status()
    return resp.json()["payment_id"]


@app.post("/orders", response_model=OrderResponse, status_code=201)
def create_order(body: OrderCreate) -> OrderResponse:
    order_id = str(uuid.uuid4())
    total_cents = calculate_total(body.subtotal_cents)
    payment_id = charge_payment(order_id, total_cents, body.customer_id)
    record = {
        "id": order_id,
        "customer_id": body.customer_id,
        "total_cents": total_cents,
        "status": "paid",
        "payment_id": payment_id,
    }
    _ORDERS[order_id] = record
    return OrderResponse(**record)


@app.get("/orders/{order_id}", response_model=OrderResponse)
def get_order(order_id: str) -> OrderResponse:
    record = _ORDERS.get(order_id)
    if not record:
        raise HTTPException(status_code=404, detail="order not found")
    return OrderResponse(**record)


@app.delete("/orders/{order_id}", status_code=204)
def delete_order(order_id: str) -> None:
    if order_id not in _ORDERS:
        raise HTTPException(status_code=404, detail="order not found")
    _ORDERS[order_id]["status"] = "cancelled"
