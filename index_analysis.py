import sqlite3

conn = sqlite3.connect("wellcart.db")
cursor = conn.cursor()

print("===== BEFORE INDEX =====")

cursor.execute("""
EXPLAIN QUERY PLAN
SELECT *
FROM orders
WHERE customer_id = 1
""")

for row in cursor.fetchall():
    print(row)

cursor.execute("""
CREATE INDEX IF NOT EXISTS idx_orders_customer
ON orders(customer_id)
""")

print("\n===== AFTER INDEX =====")

cursor.execute("""
EXPLAIN QUERY PLAN
SELECT *
FROM orders
WHERE customer_id = 1
""")

for row in cursor.fetchall():
    print(row)

conn.commit()
conn.close()
