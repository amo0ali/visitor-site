from flask import Flask
from datetime import datetime
import sqlite3

app = Flask(__name__)

def setup_db():
    with sqlite3.connect("visitors.db") as db:
        db.execute("""
            CREATE TABLE IF NOT EXISTS visits (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                visit_time TEXT
            )
        """)

setup_db()

@app.route("/")
def home():
    now = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    with sqlite3.connect("visitors.db") as db:
        db.execute(
            "INSERT INTO visits (visit_time) VALUES (?)",
            (now,)
        )
        count = db.execute(
            "SELECT COUNT(*) FROM visits"
        ).fetchone()[0]

    return f"""
    <h1>Welcome!</h1>
    <p>Total visits: {count}</p>
    <p>Time: {now}</p>
    """

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8080)
