
import sqlite3


def run_analysis():
    conn = sqlite3.connect("wellcart.db")
    cursor = conn.cursor()

    try:
        # 1. JOIN: Display customer orders and medicine details
        print("\n===== CUSTOMER ORDER DETAILS =====")

        join_query = """
        SELECT
            c.customer_name,
            o.order_id,
            o.order_date,
            m.medicine_name,
            oi.quantity,
            b.batch_number
        FROM customer c
        JOIN orders o
            ON c.customer_id = o.customer_id
        JOIN order_items oi
            ON o.order_id = oi.order_id
        JOIN batch b
            ON oi.batch_id = b.batch_id
        JOIN medicine m
            ON b.medicine_id = m.medicine_id
        ORDER BY o.order_date DESC
        LIMIT 10
        """

        cursor.execute(join_query)

        for row in cursor.fetchall():
            print(row)

        # 2. AGGREGATE: Total quantity sold per medicine
        print("\n===== TOTAL MEDICINE SALES =====")

        aggregate_query = """
        SELECT
            m.medicine_name,
            SUM(oi.quantity) AS total_quantity_sold
        FROM medicine m
        JOIN batch b
            ON m.medicine_id = b.medicine_id
        JOIN order_items oi
            ON b.batch_id = oi.batch_id
        GROUP BY m.medicine_id, m.medicine_name
        ORDER BY total_quantity_sold DESC
        """

        cursor.execute(aggregate_query)

        for row in cursor.fetchall():
            print(row)

        # 3. CTE: Count orders placed by each customer
        print("\n===== CUSTOMER ORDER COUNTS =====")

        cte_query = """
        WITH customer_orders AS (
            SELECT
                customer_id,
                COUNT(order_id) AS total_orders
            FROM orders
            GROUP BY customer_id
        )
        SELECT
            c.customer_name,
            co.total_orders
        FROM customer_orders co
        JOIN customer c
            ON co.customer_id = c.customer_id
        ORDER BY co.total_orders DESC
        """

        cursor.execute(cte_query)

        for row in cursor.fetchall():
            print(row)

        # 4. WINDOW FUNCTION: Rank medicines by sales
        print("\n===== MEDICINE SALES RANKING =====")

        window_query = """
        SELECT
            m.medicine_name,
            SUM(oi.quantity) AS total_quantity_sold,
            RANK() OVER (
                ORDER BY SUM(oi.quantity) DESC
            ) AS sales_rank
        FROM medicine m
        JOIN batch b
            ON m.medicine_id = b.medicine_id
        JOIN order_items oi
            ON b.batch_id = oi.batch_id
        GROUP BY m.medicine_id, m.medicine_name
        ORDER BY sales_rank
        """

        cursor.execute(window_query)

        for row in cursor.fetchall():
            print(row)

    except sqlite3.Error as error:
        print("Database error:", error)

    finally:
        conn.close()


if __name__ == "__main__":
    run_analysis()
