import sqlite3
import pytest
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from database import Database  # noqa: E402


@pytest.fixture
def db(tmp_path):
    database = Database(tmp_path / "test.db")
    database.connect()

    yield database

    database.close()


def test_database_connection(db):
    assert db.connection is not None


def test_insert_and_fetch(db):
    with db.transaction() as cursor:
        cursor.execute("""
            CREATE TABLE medicine_test (
                id INTEGER PRIMARY KEY,
                name TEXT NOT NULL
            )
        """)

        cursor.execute(
            "INSERT INTO medicine_test (name) VALUES (?)",
            ("Paracetamol",)
        )

    result = db.fetch_all(
        "SELECT name FROM medicine_test"
    )

    assert result == [("Paracetamol",)]


def test_transaction_rollback(db):
    with db.transaction() as cursor:
        cursor.execute("""
            CREATE TABLE unique_test (
                id INTEGER PRIMARY KEY,
                email TEXT UNIQUE
            )
        """)

    with pytest.raises(sqlite3.IntegrityError):
        with db.transaction() as cursor:
            cursor.execute(
                "INSERT INTO unique_test (email) VALUES (?)",
                ("test@example.com",)
            )

            cursor.execute(
                "INSERT INTO unique_test (email) VALUES (?)",
                ("test@example.com",)
            )

    result = db.fetch_all("SELECT * FROM unique_test")

    assert result == []


def test_foreign_key_constraint(db):
    with db.transaction() as cursor:
        cursor.execute("""
            CREATE TABLE parent_test (
                id INTEGER PRIMARY KEY
            )
        """)

        cursor.execute("""
            CREATE TABLE child_test (
                id INTEGER PRIMARY KEY,
                parent_id INTEGER,
                FOREIGN KEY (parent_id) REFERENCES parent_test(id)
            )
        """)

    with pytest.raises(sqlite3.IntegrityError):
        with db.transaction() as cursor:
            cursor.execute(
                "INSERT INTO child_test (parent_id) VALUES (?)",
                (999,)
            )

    result = db.fetch_all("SELECT * FROM child_test")

    assert result == []
