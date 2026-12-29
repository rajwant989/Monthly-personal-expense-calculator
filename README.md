# 💰 Personal Expense Tracker

A lightweight, full-stack web application built with **Python Flask**, **SQLite**, and **HTML/CSS/JavaScript** to track daily and monthly expenses.

## ✨ Features
- **Add Expenses:** Log expenses with a title, amount, category (`Food`, `Travel`, `Bills`, `Shopping`, `Other`), and date.
- **Automatic Total Calculation:** Displays the real-time sum of all recorded expenses.
- **Delete Entries:** Remove any expense entry with instant UI and database updates.
- **Input Validation:** Prevents empty fields and invalid/negative amounts on both frontend and backend.
- **Responsive UI:** Clean, mobile-friendly layout built with pure CSS.

## 🛠️ Tech Stack
- **Backend:** Python 3, Flask
- **Database:** SQLite (`expenses.db`)
- **Frontend:** HTML5, CSS3, Vanilla JavaScript (`fetch` API)
- **Deployment:** Render (with `gunicorn`)

## 📂 Project Structure
```text
expense-tracker/
├── app.py                # Flask backend & SQLite database logic
├── requirements.txt      # Python dependencies (flask, gunicorn)
├── .gitignore            # Ignores local DB and cache files
├── templates/
│   └── index.html        # Frontend UI & JavaScript
└── README.md             # Project documentation