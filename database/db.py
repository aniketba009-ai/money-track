"""SQLite connections, schema initialization, and development sample data."""

import sqlite3
from datetime import date
from pathlib import Path

from werkzeug.security import generate_password_hash


DATABASE_PATH = Path(__file__).resolve().parent.parent / "expense_tracker.db"


def get_db():
    """Return a configured connection; the caller must close it."""
    connection = sqlite3.connect(DATABASE_PATH)
    try:
        connection.row_factory = sqlite3.Row
        connection.execute("PRAGMA foreign_keys = ON")
    except Exception:
        connection.close()
        raise
    return connection


def init_db():
    """Create the schema without changing existing tables or data."""
    connection = get_db()
    try:
        with connection:
            connection.execute("""
                CREATE TABLE IF NOT EXISTS users (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    name TEXT NOT NULL,
                    email TEXT UNIQUE NOT NULL,
                    password_hash TEXT NOT NULL,
                    created_at TEXT DEFAULT (datetime('now'))
                )
            """)
            connection.execute("""
                CREATE TABLE IF NOT EXISTS expenses (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    user_id INTEGER NOT NULL REFERENCES users(id),
                    amount REAL NOT NULL,
                    category TEXT NOT NULL,
                    date TEXT NOT NULL,
                    description TEXT,
                    created_at TEXT DEFAULT (datetime('now'))
                )
            """)
    finally:
        connection.close()


def seed_db():
    """Insert a demo user and eight expenses only when no users exist."""
    connection = get_db()
    try:
        with connection:
            if connection.execute("SELECT 1 FROM users LIMIT 1").fetchone():
                return

            cursor = connection.execute(
                "INSERT INTO users (name, email, password_hash) VALUES (?, ?, ?)",
                ("Demo User", "demo@spendly.com", generate_password_hash("demo123")),
            )
            user_id = cursor.lastrowid
            current_month = date.today().replace(day=1)
            samples = [
                (1, 12.50, "Food", "Lunch"),
                (4, 25.00, "Transport", "Bus pass"),
                (7, 80.00, "Bills", "Electricity bill"),
                (10, 30.00, "Health", "Pharmacy supplies"),
                (13, 15.00, "Entertainment", "Movie ticket"),
                (16, 45.50, "Shopping", "Household supplies"),
                (19, 10.00, "Other", "Miscellaneous expense"),
                (22, 35.75, "Food", "Groceries"),
            ]
            connection.executemany(
                """INSERT INTO expenses
                   (user_id, amount, category, date, description)
                   VALUES (?, ?, ?, ?, ?)""",
                [
                    (
                        user_id, amount, category,
                        current_month.replace(day=day).isoformat(), description,
                    )
                    for day, amount, category, description in samples
                ],
            )
    finally:
        connection.close()
