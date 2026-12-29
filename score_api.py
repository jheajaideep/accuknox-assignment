"""
A small Flask REST API that serves student test scores as JSON.

Run this first, in its own terminal:
    python score_api.py

Then, in a second terminal, run:
    python task2_visualization.py

Endpoint:  GET http://127.0.0.1:5000/api/students
"""

from flask import Flask, jsonify

app = Flask(__name__)

STUDENTS = [
    {"name": "Anu", "score": 85},
    {"name": "Rahul", "score": 72},
    {"name": "Meera", "score": 90},
    {"name": "Arjun", "score": 65},
    {"name": "Sara", "score": 95},
]


@app.get("/api/students")
def get_students():
    """Return the student scores as JSON."""
    return jsonify(STUDENTS)


@app.get("/")
def index():
    return jsonify({"message": "Student scores API", "endpoint": "/api/students"})


if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5000)
