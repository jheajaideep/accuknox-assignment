"""
Task 3: Read user information from a CSV file and insert it into SQLite,
then read it back and display it.

Run:  python task3_csv.py
"""

import csv
import sqlite3
from pathlib import Path

CSV_PATH = Path(__file__).with_name("users.csv")
DB_PATH = Path(__file__).with_name("users.db")


def read_users():
    """Read (name, email) pairs from the CSV file."""
    users = []
    # utf-8-sig reads plain UTF-8 and also strips a BOM if present.
    with open(CSV_PATH, newline="", encoding="utf-8-sig") as csv_file:
        reader = csv.DictReader(csv_file)
        for row in reader:
            name = (row.get("name") or "").strip()
            email = (row.get("email") or "").strip()
            if name and email:
                users.append((name, email))
    return users


def store_users(users):
    """Create the users table (if needed) and insert the users."""
    connection = sqlite3.connect(DB_PATH)
    try:
        cursor = connection.cursor()
        cursor.execute(
            """
            CREATE TABLE IF NOT EXISTS users (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT NOT NULL,
                email TEXT NOT NULL UNIQUE
            )
            """
        )
        # UNIQUE(email) + INSERT OR IGNORE means re-running the script
        # does not create duplicate users.
        cursor.executemany(
            "INSERT OR IGNORE INTO users (name, email) VALUES (?, ?)",
            users,
        )
        connection.commit()
    finally:
        connection.close()


def display_users():
    """Read the stored users back from SQLite and print them."""
    connection = sqlite3.connect(DB_PATH)
    try:
        cursor = connection.cursor()
        cursor.execute("SELECT id, name, email FROM users ORDER BY id")
        rows = cursor.fetchall()
    finally:
        connection.close()

    print("\nUSER DATABASE\n")
    for row in rows:
        print(row)
    print(f"\nTotal users: {len(rows)}")


def main():
    users = read_users()
    print(f"Users read from CSV: {len(users)}")
    store_users(users)
    display_users()


if __name__ == "__main__":
    main()
