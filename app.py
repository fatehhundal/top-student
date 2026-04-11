from flask import Flask, render_template, request, redirect
import sqlite3

app = Flask(__name__)

# Database setup
def init_db():
    conn = sqlite3.connect("students.db")
    cursor = conn.cursor()
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS students (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT,
            marks INTEGER,
            test_date TEXT)
        ''')
    conn.commit()
    conn.close()

init_db()

@app.route("/index.html")
def index():
    return render_template("index.html")

@app.route("/add", methods=["POST"])
def add():
    name = request.form['name']
    marks = request.form['marks']
    test_date = request.form['test_date']

    conn = sqlite3.connect("students.db")
    cursor = conn.cursor()
    cursor.execute("INSERT INTO students (name, marks, test_date) VALUES (?, ?, ?)", (name, marks, test_date))
    conn.commit()
    conn.close()

    return redirect("/")

@app.route('/toppers.html', methods=['POST'])
def topper():
    result = None
    if request.method == "POST":
        date = request.form['test_date']

        conn = sqlite3.connect("students.db")
        cursor = conn.cursor()
        cursor.execute("""
                    SELECT name, marks FROM students
                    WHERE test_date = ?
                    ORDER BY marks DESC
                    LIMIT 1
                    """, (date,))
        result = cursor.fetchone()
        conn.close()

    return render_template("toppers.html", topper=result)

if __name__ == "__main__":
    app.run(debug=True)