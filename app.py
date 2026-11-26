
from flask import Flask, jsonify, render_template

from database import initialize_database, get_daily_word
from datetime import date

app = Flask(__name__)

# Initialize the database
initialize_database()

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/word/today", methods=["GET"])
def today_word():
    try:
        word = get_daily_word()

        return jsonify({
            "word": word,
            "date": date.today().isoformat()
        }), 200

    except ValueError as error:
        return jsonify({
            "error": str(error)
        }), 503


if __name__ == "__main__":
    app.run(debug=True)
