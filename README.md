# TIA-TEST

Multi-service sandbox repository designed to exercise **TIA (Technical Impact Analysis)** end-to-end:

| Folder | What it tests in TIA |
|---|---|
| `tia-services.yaml` | Service identity, ownership, criticality, and `R4` service map (`config_keys` / `hosts`) |
| `orders-service/` | FastAPI endpoints, Pydantic schemas, outbound HTTP call to `payments-service`, env vars, SQLAlchemy ORM, SQL migrations, OpenAPI spec (with intentional drift for `/spec-check`), pytest tests |
| `payments-service/` | Target REST service called by `orders-service`, AsyncAPI event (`payments.charged`), env var, pytest tests |
| `web-client/` | TypeScript API client (`fetch`) consuming `/orders` + React UI page with labels and `data-testid` locators |
| `testcases/orders.yaml` | Written manual test cases for coverage analysis |

## Branches for Impact Analysis
- `main` — baseline landscape
- `feat/breaking-order-change` — breaking REST contract change (`total_cents` → `amount_cents`, new required `currency`), new SQL migration (`002_order_currency.sql`), and new env var (`ORDER_AUDIT_ENABLED`)
