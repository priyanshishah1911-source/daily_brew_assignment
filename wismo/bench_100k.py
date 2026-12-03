# bench_100k.py: is search still fast with 1 lakh (100,000) orders? Measures with and without the index.
import random
import sqlite3
import time

random.seed(1)
con = sqlite3.connect(":memory:")
con.execute("CREATE TABLE orders (order_id TEXT PRIMARY KEY, customer_phone TEXT, created_at TEXT, awb TEXT)")
rows = [(f"DB{100000 + i}", f"9{random.randint(100000000, 999999999)}",
         f"2026-{random.randint(1, 11):02d}-{random.randint(1, 28):02d}T10:00:00", f"DL{i:07d}")
        for i in range(100_000)]
con.executemany("INSERT INTO orders VALUES (?, ?, ?, ?)", rows)
phones = [r[1] for r in random.sample(rows, 200)]


def avg_search_ms():
    start = time.perf_counter()
    for phone in phones:
        con.execute("SELECT * FROM orders WHERE customer_phone = ? ORDER BY created_at DESC", (phone,)).fetchall()
    return (time.perf_counter() - start) / len(phones) * 1000


print(f"100,000 orders, no index:   {avg_search_ms():.3f} ms per search (reads every row)")
con.execute("CREATE INDEX idx_orders_phone_created ON orders (customer_phone, created_at DESC)")
print(f"100,000 orders, with index: {avg_search_ms():.3f} ms per search (jumps straight to the rows)")
