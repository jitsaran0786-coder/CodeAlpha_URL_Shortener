
from flask import Flask, request, redirect, jsonify, render_template
import sqlite3
import secrets
from urllib.parse import urlsplit

app = Flask(__name__)

DATABASE = "urls.db"


# Create database and table
def init_db():
    conn = sqlite3.connect(DATABASE)

    conn.execute("""
        CREATE TABLE IF NOT EXISTS urls (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            short_code TEXT UNIQUE NOT NULL,
            original_url TEXT NOT NULL
        )
    """)

    conn.commit()
    conn.close()


# Home page
@app.route("/")
def home():
    return render_template("index.html")


# API to shorten URL
@app.route("/api/shorten", methods=["POST"])
def shorten_url():

    data = request.get_json(silent=True) or {}
    original_url = data.get("url", "").strip()

    # Validate URL
    parsed_url = urlsplit(original_url)

    if parsed_url.scheme not in ("http", "https") or not parsed_url.netloc:
        return jsonify({"error": "Please enter a valid URL"}), 400

    conn = sqlite3.connect(DATABASE)

    # Generate unique short code
    while True:
        short_code = secrets.token_urlsafe(5)

        existing = conn.execute(
            "SELECT id FROM urls WHERE short_code = ?",
            (short_code,)
        ).fetchone()

        if existing is None:
            break

    # Save URL in database
    conn.execute(
        "INSERT INTO urls (short_code, original_url) VALUES (?, ?)",
        (short_code, original_url)
    )

    conn.commit()
    conn.close()

    short_url = request.host_url + short_code

    return jsonify({
        "original_url": original_url,
        "short_url": short_url,
        "short_code": short_code
    })


# Redirect to original URL
@app.route("/<short_code>")
def redirect_url(short_code):

    conn = sqlite3.connect(DATABASE)

    result = conn.execute(
        "SELECT original_url FROM urls WHERE short_code = ?",
        (short_code,)
    ).fetchone()

    conn.close()

    if result:
        return redirect(result[0])

    return "Short URL not found!", 404


if __name__ == "__main__":
    init_db()
    app.run(debug=True)
