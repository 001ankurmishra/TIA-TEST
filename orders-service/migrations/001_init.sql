CREATE TABLE orders (
    id           VARCHAR(64) PRIMARY KEY,
    customer_id  VARCHAR(64) NOT NULL,
    total_cents  INTEGER NOT NULL,
    status       VARCHAR(32) NOT NULL DEFAULT 'pending',
    payment_id   VARCHAR(64),
    created_at   TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE order_items (
    id           VARCHAR(64) PRIMARY KEY,
    order_id     VARCHAR(64) NOT NULL REFERENCES orders(id),
    sku          VARCHAR(64) NOT NULL,
    quantity     INTEGER NOT NULL,
    price_cents  INTEGER NOT NULL
);
