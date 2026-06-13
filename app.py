from flask import Flask, render_template
import sqlite3
import random

app = Flask(__name__)

quotes = [
    "Believe in yourself.",
    "Success comes from consistency.",
    "Never stop learning.",
    "Dream big and work hard.",
    "Stay positive and focused."
]

def init_db():
    conn = sqlite3.connect("quotes.db")
    c = conn.cursor()

    c.execute("""
    CREATE TABLE IF NOT EXISTS history(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        quote TEXT
    )
    """)

    conn.commit()
    conn.close()

@app.route("/")
def home():
    quote = random.choice(quotes)

    conn = sqlite3.connect("quotes.db")
    c = conn.cursor()

    c.execute("INSERT INTO history(quote) VALUES(?)", (quote,))
    conn.commit()

    c.execute("SELECT quote FROM history ORDER BY id DESC LIMIT 5")
    history = c.fetchall()

    conn.close()

    return render_template("index.html", quote=quote, history=history)

if __name__ == "__main__":
    init_db()
    app.run(debug=True)