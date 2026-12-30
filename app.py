import os
import time

import psycopg
from flask import Flask, jsonify, request
from psycopg.rows import dict_row

app = Flask(__name__)

DATABASE_URL = os.getenv("DATABASE_URL")


def get_db_connection():
    if not DATABASE_URL:
        raise RuntimeError("DATABASE_URL environment variable is not set.")

    return psycopg.connect(DATABASE_URL, row_factory=dict_row)


def init_db():
    """Wait for PostgreSQL and create the notes table if necessary."""
    for attempt in range(10):
        try:
            with get_db_connection() as connection:
                connection.execute("""
                    CREATE TABLE IF NOT EXISTS notes (
                        id SERIAL PRIMARY KEY,
                        content TEXT NOT NULL,
                        created_at TIMESTAMPTZ DEFAULT CURRENT_TIMESTAMP
                    )
                """)

            print("Database is ready. Notes table initialized.")
            return

        except psycopg.OperationalError as error:
            print(f"Database connection attempt {attempt + 1}/10 failed: {error}")
            time.sleep(2)

    raise RuntimeError("Could not connect to PostgreSQL after 10 attempts.")


@app.route("/", methods=["GET"])
def home():
    return jsonify({
        "message": "Welcome to DevDeploy Notes API!",
        "project": "DevDeploy",
        "status": "running"
    })


@app.route("/notes", methods=["GET"])
def get_notes():
    try:
        with get_db_connection() as connection:
            notes = connection.execute("""
                SELECT id, content, created_at
                FROM notes
                ORDER BY id
            """).fetchall()

        return jsonify({
            "total": len(notes),
            "notes": notes
        })

    except psycopg.Error:
        return jsonify({"error": "Could not retrieve notes."}), 503


@app.route("/notes", methods=["POST"])
def create_note():
    data = request.get_json(silent=True) or {}
    content = data.get("content")

    if not isinstance(content, str) or not content.strip():
        return jsonify({
            "error": "A non-empty content field is required."
        }), 400

    try:
        with get_db_connection() as connection:
            note = connection.execute("""
                INSERT INTO notes (content)
                VALUES (%s)
                RETURNING id, content, created_at
            """, (content.strip(),)).fetchone()

        return jsonify({
            "message": "Note created successfully.",
            "note": note
        }), 201

    except psycopg.Error:
        return jsonify({"error": "Could not save note."}), 503


@app.route("/health", methods=["GET"])
def health():
    return jsonify({"status": "ok"})


if __name__ == "__main__":
    init_db()
    app.run(host="0.0.0.0", port=8000, debug=False)