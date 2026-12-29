# AccuKnox Assignment

All three assignments are in this repository. Assignment 1 is the Python code below. Assignments 2 and 3 are in `Jhea_Jaideep_AccuKnox_Assignment_2_3.pdf`.

Three Python tasks covering REST APIs, SQLite, CSV processing, Pandas
data analysis, and Matplotlib visualisation.

## Project structure

| File | Purpose |
| --- | --- |
| `task1_books.py` | Fetch 10 books from the Open Library API, store them in SQLite (`books.db`), then display them |
| `score_api.py` | Small Flask REST API that serves student scores as JSON |
| `task2_visualization.py` | Fetch student scores from the API, calculate the average with Pandas, and save a bar chart (`student_scores.png`) |
| `task3_csv.py` | Read users from `users.csv`, insert them into SQLite (`users.db`), then display them |
| `users.csv` | Sample user names and email addresses |
| `requirements.txt` | Python dependencies |
| `Jhea_Jaideep_AccuKnox_Assignment_2_3.pdf` | Assignments 2 and 3: self-rating, LLM chatbot architecture, vector databases, and proud project |

## Setup

```bash
python3 -m venv venv
source venv/bin/activate        # Windows: venv\Scripts\activate
pip install -r requirements.txt
```

Note: `sqlite3` and `csv` are part of Python's standard library, so
they do not need to be installed.

## Task 1 — API data retrieval and storage

```bash
python task1_books.py
```

Fetches 10 science-fiction books (title, author, first publication
year) from the Open Library API, inserts them into the `books` table
in `books.db`, then reads them back with `SELECT` and prints them.
Re-running the script replaces the old rows instead of duplicating them.

## Task 2 — Data analysis and chart

Start the scores API in one terminal:

```bash
python score_api.py
```

Then run the analysis in a second terminal:

```bash
python task2_visualization.py          # add --show to open the chart window
```

Note: the student data is mocked sample data served by `score_api.py`, not real student records.

This fetches the student scores from `http://127.0.0.1:5000/api/students`,
loads them into a Pandas DataFrame, prints the average score (81.4 for
the sample data), and saves a bar chart with an average-score line to
`student_scores.png`.

![Student scores chart](student_scores.png)

## Task 3 — CSV to SQLite

```bash
python task3_csv.py
```

Reads `users.csv` with `csv.DictReader`, inserts the users into the
`users` table in `users.db` (the `email` column is `UNIQUE`, so
duplicates are ignored on re-runs), then displays the stored records.

## Concepts demonstrated

- REST APIs and HTTP GET requests with `requests`
- JSON parsing and nested dictionaries/lists
- SQLite: `CREATE TABLE`, `INSERT`, `SELECT`, primary keys, `UNIQUE`
  constraints, and transactions (`commit`)
- CSV reading with `csv.DictReader`
- Pandas DataFrames and `mean()`
- Matplotlib bar charts
- Basic error handling for failed API requests

## Task 4 — Most complex Python code

Face Authentication Attendance System (Python, OpenCV, LBPH):
https://github.com/jheajaideep/Face-Authentication-Attendance-System

## Task 5 — Most complex database code

Logistics management system, order routes (PostgreSQL, Redis, Redpanda):
https://github.com/jheajaideep/logistics-management-system/blob/main/backend/src/routes/orders.js
