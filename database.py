import sqlite3
from pathlib import Path
from contextlib import contextmanager


class Database:

    def __init__(self, db_name="wellcart.db"):
        self.db_name = str(Path(db_name))
        self.connection = None

    def connect(self):
        try:
            self.connection = sqlite3.connect(self.db_name)
            self.connection.execute("PRAGMA foreign_keys = ON")
            print("Database connected successfully!")

        except sqlite3.Error as e:
            print("Database connection error:", e)
            raise

    @contextmanager
    def transaction(self):
        if self.connection is None:
            raise RuntimeError("Database is not connected.")

        cursor = self.connection.cursor()

        try:
            yield cursor
            self.connection.commit()

        except Exception:
            self.connection.rollback()
            raise

        finally:
            cursor.close()

    def execute_query(self, query, values=()):
        try:
            cursor = self.connection.cursor()
            cursor.execute(query, values)
            self.connection.commit()
            return cursor

        except sqlite3.Error as e:
            self.connection.rollback()
            print("Query error:", e)
            return None

    def fetch_all(self, query, values=()):
        try:
            cursor = self.connection.cursor()
            cursor.execute(query, values)
            return cursor.fetchall()

        except sqlite3.Error as e:
            print("Fetch error:", e)
            return []

    def close(self):
        if self.connection:
            self.connection.close()
            self.connection = None
            print("Database connection closed!")


if __name__ == "__main__":

    db = Database()
    db.connect()

    tables = db.fetch_all(
        "SELECT name FROM sqlite_master WHERE type='table'"
    )

    print("\nAvailable Tables:")

    for table in tables:
        print(table[0])

    db.close()
