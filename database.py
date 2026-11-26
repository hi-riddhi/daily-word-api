import random
from datetime import date, timedelta
from words import WORDS
import sqlite3
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent
DATABASE_PATH = BASE_DIR / "daily_words.db"


def get_connection():
    connection = sqlite3.connect(DATABASE_PATH)
    connection.row_factory = sqlite3.Row
    return connection


def initialize_database():
    connection = get_connection()

    connection.execute("""
        CREATE TABLE IF NOT EXISTS daily_words (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            word TEXT NOT NULL,
            selected_date TEXT NOT NULL UNIQUE
        )
    """)

    connection.commit()
    connection.close()


def get_daily_word():
    today = date.today()
    today_string = today.isoformat()

    connection = get_connection()

    # Check whether today's word already exists
    existing = connection.execute(
        "SELECT word FROM daily_words WHERE selected_date = ?",
        (today_string,)
    ).fetchone()

    if existing:
        connection.close()
        return existing["word"]

    # Calculate the 30-day exclusion period
    cutoff_date = (today - timedelta(days=30)).isoformat()

    # Get words used during the last 30 days
    recent_words = connection.execute(
        """
        SELECT word FROM daily_words
        WHERE selected_date >= ?
        """,
        (cutoff_date,)
    ).fetchall()

    used_words = {row["word"] for row in recent_words}

    # Find words that have not been used recently
    available_words = [
        word for word in WORDS
        if word not in used_words
    ]

    if not available_words:
        connection.close()
        raise ValueError("No eligible words available")

    # Select and save today's word
    selected_word = random.choice(available_words)

    connection.execute(
        """
        INSERT INTO daily_words (word, selected_date)
        VALUES (?, ?)
        """,
        (selected_word, today_string)
    )

    connection.commit()
    connection.close()

    return selected_word
