import os
import uuid

from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field

app = FastAPI(title="Payments Service")

PAYMENT_PROVIDER_TIMEOUT_S = float(os.environ.get("PAYMENT_PROVIDER_TIMEOUT_S", "3.0"))

_PAYMENTS: dict[str, dict] = {}
_ORDERS_SEEN: set[str] = set()


class ChargeRequest(BaseModel):
    order_id: str = Field(..., min_length=1)
    amount_cents: int = Field(..., gt=0)
    customer_id: str = Field(..., min_length=1)


class ChargeResponse(BaseModel):
    payment_id: str
    order_id: str
    amount_cents: int
    status: str


@app.post("/payments/charge", response_model=ChargeResponse, status_code=201)
def charge(req: ChargeRequest) -> ChargeResponse:
    if req.order_id in _ORDERS_SEEN:
        raise HTTPException(status_code=409, detail="order already charged")
    payment_id = f"pay_{uuid.uuid4().hex[:12]}"
    rec = {
        "payment_id": payment_id,
        "order_id": req.order_id,
        "amount_cents": req.amount_cents,
        "status": "succeeded",
    }
    _ORDERS_SEEN.add(req.order_id)
    _PAYMENTS[payment_id] = rec
    return ChargeResponse(**rec)


@app.get("/payments/{payment_id}", response_model=ChargeResponse)
def get_payment(payment_id: str) -> ChargeResponse:
    rec = _PAYMENTS.get(payment_id)
    if not rec:
        raise HTTPException(status_code=404, detail="payment not found")
    return ChargeResponse(**rec)
