from flask import Flask, request, jsonify, send_from_directory
import sqlite3
from datetime import datetime

app = Flask(__name__, static_folder="static")
DB = "messages.db"


def init_db():
    conn = sqlite3.connect(DB)
    conn.execute(
        "CREATE TABLE IF NOT EXISTS messages ("
        "id INTEGER PRIMARY KEY AUTOINCREMENT, "
        "name TEXT, message TEXT, created_at TEXT)"
    )
    conn.commit()
    conn.close()


@app.route("/")
def home():
    return send_from_directory("static", "index.html")


@app.route("/<path:filename>")
def pages(filename):
    return send_from_directory("static", filename)


@app.route("/contact", methods=["POST"])
def contact():
    data = request.get_json(silent=True) or {}
    name = (data.get("name") or "").strip()
    message = (data.get("message") or "").strip()

    # Backend validation: refuse empty messages
    if message == "":
        return jsonify({"error": "Message cannot be empty."}), 400

    conn = sqlite3.connect(DB)
    conn.execute(
        "INSERT INTO messages (name, message, created_at) VALUES (?, ?, ?)",
        (name, message, datetime.now().isoformat()),
    )
    conn.commit()
    conn.close()
    return jsonify({"status": "saved"}), 201


@app.route("/messages")
def list_messages():
    # للـ demo بس: عشان تورّي الرسايل المحفوظة
    conn = sqlite3.connect(DB)
    rows = conn.execute(
        "SELECT id, name, message, created_at FROM messages"
    ).fetchall()
    conn.close()
    return jsonify(rows)


init_db()

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)