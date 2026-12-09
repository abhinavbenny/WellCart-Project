
import sqlite3
import random
import calendar
from faker import Faker
from datetime import date, timedelta

fake = Faker()
random.seed(42)

conn = sqlite3.connect("wellcart.db")
conn.execute("PRAGMA foreign_keys = ON")
cursor = conn.cursor()

try:
    # Clear old sample data
    cursor.execute("DELETE FROM order_items")
    cursor.execute("DELETE FROM orders")
    cursor.execute("DELETE FROM prescription")
    cursor.execute("DELETE FROM batch")
    cursor.execute("DELETE FROM medicine")
    cursor.execute("DELETE FROM customer")

    medicine_ids = []
    batch_ids = []
    customer_ids = []
    prescription_ids = {}

    # Generate 1000 medicines
    for i in range(1000):
        chronic = 1 if i < 100 else 0

        cursor.execute("""
            INSERT INTO medicine
            (medicine_name, category, chronic_care)
            VALUES (?, ?, ?)
        """, (
            f"Medicine_{i + 1}",
            random.choice(["Tablet", "Capsule", "Syrup"]),
            chronic
        ))
        medicine_ids.append(cursor.lastrowid)

    # Generate 1000 batches
    for i in range(1000):
        expiry = date.today() + timedelta(
            days=random.randint(-100, 1000)
        )

        cursor.execute("""
            INSERT INTO batch
            (medicine_id, batch_number, expiry_date, stock_quantity)
            VALUES (?, ?, ?, ?)
        """, (
            medicine_ids[i],
            f"BATCH_{i + 1}",
            expiry.isoformat(),
            random.randint(50, 500)
        ))
        batch_ids.append(cursor.lastrowid)

    # Generate 1000 customers
    for i in range(1000):
        cursor.execute("""
            INSERT INTO customer
            (customer_name, email, phone)
            VALUES (?, ?, ?)
        """, (
            fake.name(),
            f"customer{i}@wellcart.com",
            fake.numerify(text="##########")
        ))
        customer_ids.append(cursor.lastrowid)

    # Generate 500 prescriptions
    for i in range(500):
        cursor.execute("""
            INSERT INTO prescription
            (customer_id, medicine_id, prescribed_date,
             refill_interval_days, refills_allowed, refills_used)
            VALUES (?, ?, ?, ?, ?, ?)
        """, (
            customer_ids[i],
            medicine_ids[i],
            (date.today() - timedelta(days=365)).isoformat(),
            30,
            12,
            random.randint(0, 5)
        ))

        if i < 100:
            prescription_ids[customer_ids[i]] = cursor.lastrowid

    # Generate 3500 orders per month for 12 months
    today = date.today()
    month_index = today.year * 12 + today.month - 1
    first_month = month_index - 11

    for month_offset in range(12):
        current_index = first_month + month_offset
        year = current_index // 12
        month = current_index % 12 + 1

        month_start = date(year, month, 1)
        last_day = calendar.monthrange(year, month)[1]
        month_end = date(year, month, last_day)

        # Monthly chronic-care reorders
        for customer_id in customer_ids[:100]:
            order_date = month_start + timedelta(
                days=random.randint(
                    0, (month_end - month_start).days
                )
            )

            cursor.execute("""
                INSERT INTO orders
                (customer_id, order_date, status)
                VALUES (?, ?, ?)
            """, (
                customer_id,
                order_date.isoformat(),
                random.choice([
                    "Pending", "Processing",
                    "Dispatched", "Delivered"
                ])
            ))

            order_id = cursor.lastrowid

            cursor.execute("""
                INSERT INTO order_items
                (order_id, batch_id, prescription_id,
                 quantity, unit_price)
                VALUES (?, ?, ?, ?, ?)
            """, (
                order_id,
                batch_ids[customer_ids.index(customer_id)],
                prescription_ids[customer_id],
                random.randint(1, 5),
                round(random.uniform(10, 500), 2)
            ))

        # Remaining 3400 orders
        for i in range(3400):
            customer_index = random.randint(0, 999)
            medicine_index = random.randint(0, 999)

            order_date = month_start + timedelta(
                days=random.randint(
                    0, (month_end - month_start).days
                )
            )

            cursor.execute("""
                INSERT INTO orders
                (customer_id, order_date, status)
                VALUES (?, ?, ?)
            """, (
                customer_ids[customer_index],
                order_date.isoformat(),
                random.choice([
                    "Pending", "Processing",
                    "Dispatched", "Delivered"
                ])
            ))

            order_id = cursor.lastrowid

            cursor.execute("""
                INSERT INTO order_items
                (order_id, batch_id, prescription_id,
                 quantity, unit_price)
                VALUES (?, ?, ?, ?, ?)
            """, (
                order_id,
                batch_ids[medicine_index],
                None,
                random.randint(1, 5),
                round(random.uniform(10, 500), 2)
            ))

    conn.commit()

    print("WellCart sample data generated successfully!")

    for table in [
        "medicine", "batch", "customer",
        "prescription", "orders", "order_items"
    ]:
        cursor.execute(f"SELECT COUNT(*) FROM {table}")
        print(f"{table}: {cursor.fetchone()[0]} records")

except sqlite3.Error as e:
    conn.rollback()
    print("Error:", e)

finally:
    conn.close()
