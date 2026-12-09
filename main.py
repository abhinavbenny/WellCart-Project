
import sqlite3
from database import Database


def run_write(db, query, values):
    try:
        with db.transaction() as cursor:
            cursor.execute(query, values)

        print("Operation completed successfully!")

    except sqlite3.IntegrityError as e:
        print("Operation blocked by database constraints:", e)

    except sqlite3.Error as e:
        print("Database error:", e)


# ---------------- MEDICINES ----------------

def view_medicines(db):
    medicines = db.fetch_all("SELECT * FROM medicine")

    print("\n===== MEDICINES =====")

    for medicine in medicines:
        print(medicine)


def add_medicine(db):
    print("\n===== ADD MEDICINE =====")

    name = input("Enter medicine name: ")
    category = input("Enter medicine category: ")

    try:
        chronic = int(input("Chronic care (1 = Yes, 0 = No): "))

        if chronic not in (0, 1):
            print("Enter only 1 or 0.")
            return

        run_write(
            db,
            """INSERT INTO medicine
               (medicine_name, category, chronic_care)
               VALUES (?, ?, ?)""",
            (name, category, chronic)
        )

    except ValueError:
        print("Please enter a valid number.")


def update_medicine(db):
    print("\n===== UPDATE MEDICINE =====")

    try:
        medicine_id = int(input("Enter medicine ID: "))
        name = input("Enter new medicine name: ")
        category = input("Enter new category: ")
        chronic = int(input("Chronic care (1 = Yes, 0 = No): "))

        if chronic not in (0, 1):
            print("Enter only 1 or 0.")
            return

        run_write(
            db,
            """UPDATE medicine
               SET medicine_name = ?,
                   category = ?,
                   chronic_care = ?
               WHERE medicine_id = ?""",
            (name, category, chronic, medicine_id)
        )

    except ValueError:
        print("Please enter valid numbers.")


def delete_medicine(db):
    print("\n===== DELETE MEDICINE =====")

    try:
        medicine_id = int(input("Enter medicine ID: "))
        confirm = input("Are you sure? (y/n): ").lower()

        if confirm == "y":
            run_write(
                db,
                "DELETE FROM medicine WHERE medicine_id = ?",
                (medicine_id,)
            )
        else:
            print("Deletion cancelled.")

    except ValueError:
        print("Please enter a valid medicine ID.")


# ---------------- CUSTOMERS ----------------

def view_customers(db):
    customers = db.fetch_all("SELECT * FROM customer")

    print("\n===== CUSTOMERS =====")

    for customer in customers:
        print(customer)


def add_customer(db):
    print("\n===== ADD CUSTOMER =====")

    name = input("Enter customer name: ")
    email = input("Enter email: ")
    phone = input("Enter phone: ")

    run_write(
        db,
        """INSERT INTO customer
           (customer_name, email, phone)
           VALUES (?, ?, ?)""",
        (name, email, phone)
    )


def update_customer(db):
    print("\n===== UPDATE CUSTOMER =====")

    try:
        customer_id = int(input("Enter customer ID: "))
        name = input("Enter new customer name: ")
        email = input("Enter new email: ")
        phone = input("Enter new phone: ")

        run_write(
            db,
            """UPDATE customer
               SET customer_name = ?,
                   email = ?,
                   phone = ?
               WHERE customer_id = ?""",
            (name, email, phone, customer_id)
        )

    except ValueError:
        print("Please enter a valid customer ID.")


def delete_customer(db):
    print("\n===== DELETE CUSTOMER =====")

    try:
        customer_id = int(input("Enter customer ID: "))
        confirm = input("Are you sure? (y/n): ").lower()

        if confirm == "y":
            run_write(
                db,
                "DELETE FROM customer WHERE customer_id = ?",
                (customer_id,)
            )
        else:
            print("Deletion cancelled.")

    except ValueError:
        print("Please enter a valid customer ID.")


# ---------------- ORDERS ----------------

def view_orders(db):
    orders = db.fetch_all(
        "SELECT * FROM orders ORDER BY order_id LIMIT 10"
    )

    print("\n===== ORDERS (FIRST 10) =====")

    for order in orders:
        print(order)


def add_order(db):
    print("\n===== ADD ORDER =====")

    try:
        customer_id = int(input("Enter customer ID: "))
        order_date = input("Enter order date (YYYY-MM-DD): ")
        status = input(
            "Enter status (Pending/Processing/Dispatched/"
            "Delivered/Cancelled): "
        )

        run_write(
            db,
            """INSERT INTO orders
               (customer_id, order_date, status)
               VALUES (?, ?, ?)""",
            (customer_id, order_date, status)
        )

    except ValueError:
        print("Please enter a valid customer ID.")


def update_order(db):
    print("\n===== UPDATE ORDER =====")

    try:
        order_id = int(input("Enter order ID: "))
        order_date = input("Enter new order date (YYYY-MM-DD): ")
        status = input(
            "Enter new status (Pending/Processing/Dispatched/"
            "Delivered/Cancelled): "
        )

        run_write(
            db,
            """UPDATE orders
               SET order_date = ?, status = ?
               WHERE order_id = ?""",
            (order_date, status, order_id)
        )

    except ValueError:
        print("Please enter a valid order ID.")


def delete_order(db):
    print("\n===== DELETE ORDER =====")

    try:
        order_id = int(input("Enter order ID: "))
        confirm = input("Are you sure? (y/n): ").lower()

        if confirm == "y":
            run_write(
                db,
                "DELETE FROM orders WHERE order_id = ?",
                (order_id,)
            )
        else:
            print("Deletion cancelled.")

    except ValueError:
        print("Please enter a valid order ID.")


# ---------------- SUBMENUS ----------------

def medicine_menu(db):
    while True:
        print("\n===== MEDICINE MANAGEMENT =====")
        print("1. View Medicines")
        print("2. Add Medicine")
        print("3. Update Medicine")
        print("4. Delete Medicine")
        print("5. Back")

        choice = input("Enter your choice: ")

        if choice == "1":
            view_medicines(db)
        elif choice == "2":
            add_medicine(db)
        elif choice == "3":
            update_medicine(db)
        elif choice == "4":
            delete_medicine(db)
        elif choice == "5":
            break
        else:
            print("Invalid choice.")


def customer_menu(db):
    while True:
        print("\n===== CUSTOMER MANAGEMENT =====")
        print("1. View Customers")
        print("2. Add Customer")
        print("3. Update Customer")
        print("4. Delete Customer")
        print("5. Back")

        choice = input("Enter your choice: ")

        if choice == "1":
            view_customers(db)
        elif choice == "2":
            add_customer(db)
        elif choice == "3":
            update_customer(db)
        elif choice == "4":
            delete_customer(db)
        elif choice == "5":
            break
        else:
            print("Invalid choice.")


def order_menu(db):
    while True:
        print("\n===== ORDER MANAGEMENT =====")
        print("1. View Orders")
        print("2. Add Order")
        print("3. Update Order")
        print("4. Delete Order")
        print("5. Back")

        choice = input("Enter your choice: ")

        if choice == "1":
            view_orders(db)
        elif choice == "2":
            add_order(db)
        elif choice == "3":
            update_order(db)
        elif choice == "4":
            delete_order(db)
        elif choice == "5":
            break
        else:
            print("Invalid choice.")


# ---------------- MAIN APPLICATION ----------------

def main():
    db = Database()

    try:
        db.connect()

        while True:
            print(
                "\n===== WELLCART INVENTORY "
                "AND ORDER MANAGEMENT ====="
            )
            print("1. Medicine Management")
            print("2. Customer Management")
            print("3. Order Management")
            print("4. Exit")

            choice = input("Enter your choice: ")

            if choice == "1":
                medicine_menu(db)
            elif choice == "2":
                customer_menu(db)
            elif choice == "3":
                order_menu(db)
            elif choice == "4":
                print("Thank you for using WellCart!")
                break
            else:
                print("Invalid choice. Please try again.")

    except (sqlite3.Error, RuntimeError) as e:
        print("Application error:", e)

    finally:
        db.close()


if __name__ == "__main__":
    main()
