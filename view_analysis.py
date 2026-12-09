
import sqlite3
import pandas as pd

conn = sqlite3.connect("wellcart.db")

# Create the SQL view
conn.execute("DROP VIEW IF EXISTS chronic_care_reorders")

conn.execute("""
CREATE VIEW chronic_care_reorders AS
SELECT
    c.customer_id,
    c.customer_name,
    p.prescription_id,
    COUNT(DISTINCT strftime('%Y-%m', o.order_date))
        AS months_ordered,
    12 - COUNT(DISTINCT strftime('%Y-%m', o.order_date))
        AS missed_months
FROM customer c
JOIN prescription p
    ON c.customer_id = p.customer_id
JOIN medicine m
    ON p.medicine_id = m.medicine_id
LEFT JOIN order_items oi
    ON p.prescription_id = oi.prescription_id
LEFT JOIN orders o
    ON oi.order_id = o.order_id
    AND o.order_date >= date('now', '-11 months', 'start of month')
WHERE m.chronic_care = 1
GROUP BY
    c.customer_id,
    c.customer_name,
    p.prescription_id
""")

conn.commit()

# Get results from SQL view
sql_df = pd.read_sql_query("""
SELECT customer_id, customer_name, prescription_id,
       months_ordered, missed_months
FROM chronic_care_reorders
""", conn)

print("===== SQL VIEW RESULTS =====")
print(sql_df.head(10))

# Get source data for Pandas calculation
df = pd.read_sql_query("""
SELECT
    c.customer_id,
    c.customer_name,
    p.prescription_id,
    o.order_date
FROM customer c
JOIN prescription p
    ON c.customer_id = p.customer_id
JOIN medicine m
    ON p.medicine_id = m.medicine_id
LEFT JOIN order_items oi
    ON p.prescription_id = oi.prescription_id
LEFT JOIN orders o
    ON oi.order_id = o.order_id
WHERE m.chronic_care = 1
""", conn)

# Apply the same 12-month date range
cutoff = pd.read_sql_query("""
SELECT date('now', '-11 months', 'start of month') AS cutoff
""", conn).iloc[0]["cutoff"]

df["order_date"] = pd.to_datetime(df["order_date"], errors="coerce")
df.loc[df["order_date"] < pd.to_datetime(cutoff), "order_date"] = pd.NaT

# Count distinct months ordered using Pandas
df["order_month"] = df["order_date"].dt.strftime("%Y-%m")

pandas_df = (
    df.groupby(
        ["customer_id", "customer_name", "prescription_id"]
    )
    .agg(months_ordered=("order_month", "nunique"))
    .reset_index()
)

pandas_df["missed_months"] = 12 - pandas_df["months_ordered"]

# Compare SQL and Pandas results
sql_df = sql_df.sort_values(
    "prescription_id"
).reset_index(drop=True)

pandas_df = pandas_df.sort_values(
    "prescription_id"
).reset_index(drop=True)

print("\n===== PANDAS RESULTS =====")
print(pandas_df.head(10))

print("\n===== CROSS-CHECK =====")

if sql_df.equals(pandas_df):
    print("SUCCESS: SQL and Pandas results match!")
else:
    print("WARNING: SQL and Pandas results do not match.")

conn.close()
