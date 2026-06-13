from flask import Flask, render_template
import sqlite3

app = Flask(__name__)

def init_db():
    conn = sqlite3.connect("team.db")
    cursor = conn.cursor()

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS team (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT,
        role TEXT,
        status TEXT
    )
    """)

    cursor.execute("SELECT COUNT(*) FROM team")

    if cursor.fetchone()[0] == 0:
        members = [
            ("Alex Rivers", "Senior Developer", "Available"),
            ("Samantha Chen", "UX Designer", "Busy"),
            ("Jordan Taylor", "Project Manager", "Available"),
            ("Maria Garcia", "Marketing Lead", "Busy")
        ]

        cursor.executemany(
            "INSERT INTO team(name, role, status) VALUES (?, ?, ?)",
            members
        )

    conn.commit()
    conn.close()

@app.route("/")
def home():
    conn = sqlite3.connect("team.db")
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM team")
    members = cursor.fetchall()

    conn.close()

    return render_template("index.html", members=members)

if __name__ == "__main__":
    init_db()
    app.run(debug=True)