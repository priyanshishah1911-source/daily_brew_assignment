# build_db.py: loads orders.csv and tickets.csv into one SQLite file (wismo.db) with indexes.
import csv
import os
import sqlite3

HERE = os.path.dirname(os.path.abspath(__file__))
DATA = os.path.join(HERE, "data")
DB = os.path.join(HERE, "wismo.db")

con = sqlite3.connect(DB)
con.executescript("""
DROP TABLE IF EXISTS orders;
DROP TABLE IF EXISTS tickets;

CREATE TABLE orders (
    order_id TEXT PRIMARY KEY,          -- primary key = automatic index, fast lookup by order ID
    customer_phone TEXT, customer_name TEXT, created_at TEXT, status TEXT,
    courier TEXT, awb TEXT, pincode TEXT, items TEXT, total INTEGER
);
CREATE TABLE tickets (
    ticket_id TEXT PRIMARY KEY,
    customer_phone TEXT, created_at TEXT, channel TEXT, message TEXT, status TEXT
);

-- One customer's orders, already sorted newest first
CREATE INDEX idx_orders_phone_created ON orders(customer_phone, created_at DESC);
-- Lookup by courier tracking number
CREATE INDEX idx_orders_awb ON orders(awb);
-- Only shipped orders, by date: keeps the "stuck in transit" flag fast
CREATE INDEX idx_orders_shipped ON orders(created_at) WHERE status = 'shipped';
-- Open tickets per customer
CREATE INDEX idx_tickets_phone_status ON tickets(customer_phone, status);
""")

for table in ("orders", "tickets"):
    with open(os.path.join(DATA, f"{table}.csv"), encoding="utf-8") as f:
        rows = list(csv.DictReader(f))
    cols = list(rows[0])
    con.executemany(f"INSERT INTO {table} ({','.join(cols)}) VALUES ({','.join('?' * len(cols))})",
                    [tuple(r[c] for c in cols) for r in rows])
    print(f"{table}: {len(rows)} rows")

con.commit()
con.close()
print("Built", DB)
