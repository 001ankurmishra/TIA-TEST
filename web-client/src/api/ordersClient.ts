const BASE_URL = process.env.ORDERS_API_URL || "http://orders.internal:8000";

export interface Order {
  id: string;
  customer_id: string;
  total_cents: number;
  status: string;
  payment_id?: string;
}

export async function createOrder(customer_id: string, subtotal_cents: number): Promise<Order> {
  const res = await fetch(`${BASE_URL}/orders`, {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({ customer_id, subtotal_cents }),
  });
  if (!res.ok) throw new Error(`Failed to create order: ${res.status}`);
  return res.json();
}

export async function getOrder(orderId: string): Promise<Order> {
  const res = await fetch(`${BASE_URL}/orders/${orderId}`);
  if (!res.ok) throw new Error(`Failed to load order: ${res.status}`);
  return res.json();
}
