import React, { useState } from "react";
import { createOrder, Order } from "../api/ordersClient";

export function OrdersPage() {
  const [customerId, setCustomerId] = useState("");
  const [subtotalCents, setSubtotalCents] = useState("1000");
  const [order, setOrder] = useState<Order | null>(null);

  async function handleSubmit(e: React.FormEvent) {
    e.preventDefault();
    const created = await createOrder(customerId, Number(subtotalCents));
    setOrder(created);
  }

  return (
    <main data-testid="orders-page">
      <h1>Orders</h1>
      <form onSubmit={handleSubmit}>
        <label htmlFor="customer-id">Customer ID</label>
        <input
          id="customer-id"
          data-testid="customer-id-input"
          required
          value={customerId}
          onChange={(e) => setCustomerId(e.target.value)}
        />
        <label htmlFor="subtotal-cents">Subtotal (cents)</label>
        <input
          id="subtotal-cents"
          data-testid="subtotal-input"
          type="number"
          required
          value={subtotalCents}
          onChange={(e) => setSubtotalCents(e.target.value)}
        />
        <button type="submit" data-testid="create-order-btn">
          Create Order
        </button>
      </form>
      {order && (
        <div data-testid="order-summary">
          Total: {order.total_cents} ({order.status})
        </div>
      )}
    </main>
  );
}
