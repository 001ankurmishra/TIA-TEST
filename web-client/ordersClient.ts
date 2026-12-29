const BASE_URL = "http://orders.internal:8000";

export async function createOrder(customer_id: string, subtotal_cents: number) {
  const res = await fetch(`${BASE_URL}/orders`, {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({ customer_id, subtotal_cents }),
  });
  return res.json();
}
