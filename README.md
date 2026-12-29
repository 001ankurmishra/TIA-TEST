# TIA-TEST (Simple Edition)

A tiny repo to test **TIA** easily:

- `tia-services.yaml` — tells TIA which env var (`PAYMENTS_BASE_URL`) points to `payments-service`
- `orders-service/app.py` — `POST /orders` and `GET /orders/{order_id}`, calls `payments-service`
- `orders-service/models.py` + `migrations/001_init.sql` — simple `orders` table
- `orders-service/openapi.yaml` — OpenAPI spec with 1 missing endpoint (`/orders/{order_id}/receipt`) for `/spec-check`
- `orders-service/tests/test_orders.py` — 2 simple tests
- `payments-service/app.py` — `POST /payments/charge`
- `payments-service/tests/test_payments.py` — 1 simple test
- `web-client/ordersClient.ts` — frontend `fetch` calling `POST /orders`

## Branches
- `main` — normal working code
- `feat/breaking-order-change` — renames `total_cents` → `amount_cents`, requires `currency`, adds a SQL column
