
# Daily Word API

A Python Flask application that serves one vocabulary word every day through an API and a simple interactive frontend.

![Word of the Day](readme-banner.png)

## Features

- Returns the same daily word to every user.
- Prevents words from repeating within 30 days.
- Stores word history using SQLite.
- Provides a Wordle-inspired frontend with animated letter reveals.
- Uses JavaScript Fetch API to connect the frontend to Flask.
- Includes Pytest integration testing.

## Tech Stack

- Python
- Flask
- SQLite
- HTML
- CSS
- JavaScript
- Pytest

## Project Structure

daily-word-api/
- app.py
- database.py
- words.py
- templates/index.html
- static/style.css
- static/script.js
- tests/test_api.py

## Run Locally

Install dependencies:

    pip install -r requirements.txt

Start the application:

    python app.py

Open:

    http://127.0.0.1:5000/

API endpoint:

    http://127.0.0.1:5000/word/today

## Run Tests

    python -m pytest -v
