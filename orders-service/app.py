import os
import httpx
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

app = FastAPI()
PAYMENTS_BASE_URL = os.environ.get("PAYMENTS_BASE_URL", "http://payments.internal:8001")
ORDERS = {}


class OrderIn(BaseModel):
    customer_id: str
    subtotal_cents: int
    currency: str


class OrderOut(BaseModel):
    id: str
    customer_id: str
    amount_cents: int
    currency: str
    payment_id: str


def charge_payment(order_id: str, amount_cents: int) -> str:
    r = httpx.post(f"{PAYMENTS_BASE_URL}/payments/charge", json={"order_id": order_id, "amount_cents": amount_cents})
    r.raise_for_status()
    return r.json()["payment_id"]


@app.post("/orders", response_model=OrderOut, status_code=201)
def create_order(body: OrderIn):
    oid = f"ord_{len(ORDERS) + 1}"
    total = body.subtotal_cents
    pay_id = charge_payment(oid, total)
    ORDERS[oid] = {"id": oid, "customer_id": body.customer_id, "amount_cents": total, "currency": body.currency, "payment_id": pay_id}
    return ORDERS[oid]


@app.get("/orders/{order_id}", response_model=OrderOut)
def get_order(order_id: str):
    if order_id not in ORDERS:
        raise HTTPException(404, "not found")
    return ORDERS[order_id]
