"""
Task 1: Fetch books from the Open Library REST API, store them in
SQLite, then read them back and display them.

Run:  python task1_books.py
"""

import sqlite3
from pathlib import Path

import requests

API_URL = "https://openlibrary.org/subjects/science_fiction.json?limit=10"
DB_PATH = Path(__file__).with_name("books.db")


def fetch_books():
    """Fetch 10 books from the API and return a list of tuples."""
    response = requests.get(
        API_URL,
        timeout=20,
        headers={"User-Agent": "accuknox-assignment/1.0"},
    )
    response.raise_for_status()  # raise an error for 4xx/5xx responses
    data = response.json()

    books = []
    for work in data.get("works", []):
        title = work.get("title", "Unknown title")
        authors = work.get("authors") or []
        # Store every author, not just the first one:
        # [{"name": "Author One"}, {"name": "Author Two"}]
        # becomes "Author One, Author Two".
        author_names = [
            author.get("name", "").strip()
            for author in authors
            if author.get("name", "").strip()
        ]
        author = ", ".join(author_names) if author_names else "Unknown author"
        year = work.get("first_publish_year")  # may be None if unknown
        books.append((title, author, year))
    return books


def store_books(books):
    """Create the books table (if needed) and insert the books."""
    connection = sqlite3.connect(DB_PATH)
    try:
        cursor = connection.cursor()
        cursor.execute(
            """
            CREATE TABLE IF NOT EXISTS books (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                title TEXT NOT NULL,
                author TEXT NOT NULL,
                year INTEGER
            )
            """
        )
        # Clear old rows so re-running the script does not create duplicates.
        cursor.execute("DELETE FROM books")
        cursor.execute("DELETE FROM sqlite_sequence WHERE name = 'books'")
        cursor.executemany(
            "INSERT INTO books (title, author, year) VALUES (?, ?, ?)",
            books,
        )
        connection.commit()
    finally:
        connection.close()


def display_books():
    """Read the stored books back from SQLite and print them."""
    connection = sqlite3.connect(DB_PATH)
    try:
        cursor = connection.cursor()
        cursor.execute("SELECT id, title, author, year FROM books ORDER BY id")
        rows = cursor.fetchall()
    finally:
        connection.close()

    print("\nBOOKS IN DATABASE\n")
    for book_id, title, author, year in rows:
        year_text = year if year is not None else "Unknown"
        print(f"{book_id}. {title} by {author} ({year_text})")
    print(f"\nTotal books stored: {len(rows)}")


def main():
    try:
        books = fetch_books()
    except requests.RequestException as error:
        print(f"Could not fetch books from the API: {error}")
        return

    print(f"Total books fetched: {len(books)}")
    if not books:
        # Empty response: keep the existing database instead of wiping it.
        print("API returned no books. Existing database left unchanged.")
        return
    store_books(books)
    print("Books stored in books.db")
    display_books()


if __name__ == "__main__":
    main()
