import sqlite3
from datetime import date, timedelta


class RefillReminder:

    def __init__(self, db_name="wellcart.db"):
        self.db_name = db_name

    def check_refills(self):
        conn = sqlite3.connect(self.db_name)
        cursor = conn.cursor()

        cursor.execute("""
            SELECT prescription_id, customer_id,
                   prescribed_date, refill_interval_days,
                   refills_allowed, refills_used
            FROM prescription
        """)

        prescriptions = cursor.fetchall()
        today = date.today()

        for prescription in prescriptions:
            prescription_id = prescription[0]
            customer_id = prescription[1]

            prescribed_date = date.fromisoformat(
                prescription[2]
            )

            interval = prescription[3]
            allowed = prescription[4]
            used = prescription[5]

            next_refill = prescribed_date + timedelta(
                days=interval * (used + 1)
            )

            if used < allowed and next_refill <= today:
                print(
                    f"Customer {customer_id}: "
                    f"Prescription {prescription_id} "
                    f"refill is due!"
                )

        conn.close()


if __name__ == "__main__":
    reminder = RefillReminder()
    reminder.check_refills()
