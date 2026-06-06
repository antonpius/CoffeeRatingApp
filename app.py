from flask import Flask, render_template, redirect, url_for
import sqlite3

app = Flask(__name__)

def init_db():
    conn = sqlite3.connect("coffee.db")
    c = conn.cursor()

    c.execute("""
        CREATE TABLE IF NOT EXISTS coffee (
            id INTEGER PRIMARY KEY,
            name TEXT,
            votes INTEGER
        )
    """)

    c.execute("SELECT COUNT(*) FROM coffee")
    if c.fetchone()[0] == 0:
        c.execute("INSERT INTO coffee (name, votes) VALUES ('Espresso', 0)")
        c.execute("INSERT INTO coffee (name, votes) VALUES ('Latte', 0)")
        c.execute("INSERT INTO coffee (name, votes) VALUES ('Cappuccino', 0)")

    conn.commit()
    conn.close()

@app.route("/")
def index():
    conn = sqlite3.connect("coffee.db")
    c = conn.cursor()
    c.execute("SELECT * FROM coffee")
    coffees = c.fetchall()
    conn.close()
    return render_template("index.html", coffees=coffees)

@app.route("/vote/<int:id>")
def vote(id):
    conn = sqlite3.connect("coffee.db")
    c = conn.cursor()
    c.execute("UPDATE coffee SET votes = votes + 1 WHERE id=?", (id,))
    conn.commit()
    conn.close()
    return redirect(url_for("index"))

if __name__ == "__main__":
    init_db()
    app.run(debug=True)