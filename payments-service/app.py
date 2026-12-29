from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()


class ChargeIn(BaseModel):
    order_id: str
    amount_cents: int


class ChargeOut(BaseModel):
    payment_id: str
    status: str


@app.post("/payments/charge", response_model=ChargeOut, status_code=201)
def charge(body: ChargeIn):
    return {"payment_id": f"pay_{body.order_id}", "status": "ok"}
