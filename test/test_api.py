
import sqlite3
from datetime import date, timedelta

import database
from app import app
from words import WORDS


def test_daily_word_is_consistent_and_not_repeated_within_30_days(
    tmp_path, monkeypatch
):
    # Use a temporary database for testing
    test_database = tmp_path / "test_daily_words.db"
    monkeypatch.setattr(database, "DATABASE_PATH", test_database)

    database.initialize_database()

    # Simulate 30 words already used in the previous 30 days
    connection = database.get_connection()

    today = date.today()

    for i, word in enumerate(WORDS[:30], start=1):
        previous_date = (today - timedelta(days=i)).isoformat()

        connection.execute(
            """
            INSERT INTO daily_words (word, selected_date)
            VALUES (?, ?)
            """,
            (word, previous_date)
        )

    connection.commit()
    connection.close()

    # Make two API requests
    client = app.test_client()

    first_response = client.get("/word/today")
    second_response = client.get("/word/today")

    first_data = first_response.get_json()
    second_data = second_response.get_json()

    # Both requests must return the same word
    assert first_response.status_code == 200
    assert second_response.status_code == 200
    assert first_data["word"] == second_data["word"]

    # The selected word must not be among the previous 30 words
    assert first_data["word"] not in WORDS[:30]

    # Confirm the returned date is today
    assert first_data["date"] == today.isoformat()
