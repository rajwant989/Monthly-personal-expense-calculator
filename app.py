import sqlite3
from flask import Flask, request, jsonify, render_template

app = Flask(__name__)
DB_NAME = "expenses.db"


def get_db():
    conn = sqlite3.connect(DB_NAME)
    conn.row_factory = sqlite3.Row
    return conn


def init_db():
    conn = get_db()
    conn.execute("""
        CREATE TABLE IF NOT EXISTS expenses (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            title TEXT NOT NULL,
            amount REAL NOT NULL,
            category TEXT NOT NULL,
            date TEXT NOT NULL,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    """)
    conn.commit()
    conn.close()


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/api/expenses", methods=["POST"])
def add_expense():
    data = request.get_json() or {}

    title = data.get("title", "").strip()
    category = data.get("category", "").strip()
    date = data.get("date", "").strip()
    amount = data.get("amount")

    # Basic validation
    if not title or not category or not date:
        return jsonify({"error": "Title, category, and date are required."}), 400

    try:
        amount = float(amount)
        if amount <= 0:
            return jsonify({"error": "Amount must be greater than 0."}), 400
    except (TypeError, ValueError):
        return jsonify({"error": "Please enter a valid number for amount."}), 400

    # Save to database
    conn = get_db()
    conn.execute(
        "INSERT INTO expenses (title, amount, category, date) VALUES (?, ?, ?, ?)",
        (title, amount, category, date)
    )
    conn.commit()
    conn.close()

    return jsonify({"message": "Expense added successfully"}), 201


@app.route("/api/expenses", methods=["GET"])
def get_expenses():
    conn = get_db()
    rows = conn.execute(
        "SELECT id, title, amount, category, date, created_at FROM expenses ORDER BY date DESC, id DESC"
    ).fetchall()
    total_row = conn.execute("SELECT COALESCE(SUM(amount), 0) AS total FROM expenses").fetchone()
    conn.close()

    expenses = [dict(row) for row in rows]
    return jsonify({
        "expenses": expenses,
        "total": round(total_row["total"], 2)
    }), 200


@app.route("/api/expenses/<int:expense_id>", methods=["DELETE"])
def delete_expense(expense_id):
    conn = get_db()
    conn.execute("DELETE FROM expenses WHERE id = ?", (expense_id,))
    conn.commit()
    conn.close()

    return jsonify({"message": "Expense deleted successfully"}), 200


init_db()

if __name__ == "__main__":
    app.run(debug=True)