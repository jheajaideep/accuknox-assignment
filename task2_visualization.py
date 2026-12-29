"""
Task 2: Fetch student test scores from an API, calculate the average
score with Pandas, and create a bar chart with Matplotlib.

First start the API in another terminal:  python score_api.py
Then run:                                 python task2_visualization.py
Add --show if you also want the chart window to open.
"""

import sys
from pathlib import Path

import matplotlib

if "--show" not in sys.argv:
    matplotlib.use("Agg")  # save the chart to a file without needing a display
import matplotlib.pyplot as plt
import pandas as pd
import requests

API_URL = "http://127.0.0.1:5000/api/students"
CHART_PATH = Path(__file__).with_name("student_scores.png")


def fetch_students():
    """Fetch student names and scores from the API."""
    response = requests.get(API_URL, timeout=10)
    response.raise_for_status()
    return response.json()


def main():
    try:
        students = fetch_students()
    except requests.RequestException as error:
        print(f"Could not reach the scores API: {error}")
        print("Start it first in another terminal with: python score_api.py")
        return

    # Convert the JSON list into a Pandas DataFrame (a table).
    df = pd.DataFrame(students)
    if not {"name", "score"}.issubset(df.columns) or df.empty:
        print("The API did not return student names and scores.")
        return

    average = df["score"].mean()

    print("\nSTUDENT SCORES\n")
    print(df.to_string(index=False))
    print(f"\nAverage score: {average:.1f}")

    # Bar chart with a dashed line showing the average.
    plt.figure(figsize=(8, 5))
    bars = plt.bar(df["name"], df["score"], color="steelblue")
    plt.axhline(average, color="red", linestyle="--", label=f"Average ({average:.1f})")
    for bar, score in zip(bars, df["score"]):
        plt.text(bar.get_x() + bar.get_width() / 2, score + 1, str(score),
                 ha="center", va="bottom")
    plt.title("Student Test Scores")
    plt.xlabel("Student")
    plt.ylabel("Score")
    plt.ylim(0, max(100, df["score"].max() + 10))
    plt.legend(loc="upper left")
    plt.tight_layout()
    plt.savefig(CHART_PATH, dpi=150)
    print(f"Chart saved to {CHART_PATH.name}")

    if "--show" in sys.argv:
        plt.show()


if __name__ == "__main__":
    main()
