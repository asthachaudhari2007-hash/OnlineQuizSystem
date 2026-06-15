from flask import Flask, render_template, request, redirect
import sqlite3

app = Flask(__name__)


# HOME PAGE
@app.route('/')
def home():
    return render_template('index.html')


# REGISTER
@app.route('/register', methods=['GET', 'POST'])
def register():

    if request.method == 'POST':

        username = request.form['username']
        password = request.form['password']

        conn = sqlite3.connect('database.db')

        conn.execute(
            "INSERT INTO users(username,password) VALUES(?,?)",
            (username, password)
        )

        conn.commit()
        conn.close()

        return redirect('/login')

    return render_template('register.html')


# LOGIN
@app.route('/login', methods=['GET', 'POST'])
def login():

    if request.method == 'POST':

        username = request.form['username']
        password = request.form['password']

        conn = sqlite3.connect('database.db')

        user = conn.execute(
            "SELECT * FROM users WHERE username=? AND password=?",
            (username, password)
        ).fetchone()

        conn.close()

        if user:
            return redirect('/quiz')

        return "Invalid Username or Password"

    return render_template('login.html')


# QUIZ
@app.route('/quiz')
def quiz():

    conn = sqlite3.connect('database.db')

    questions = conn.execute(
        "SELECT * FROM questions ORDER BY RANDOM() LIMIT 10"
    ).fetchall()

    conn.close()

    return render_template(
        'quiz.html',
        questions=questions
    )


# SUBMIT
@app.route('/submit', methods=['POST'])
def submit():

    conn = sqlite3.connect('database.db')

    questions = conn.execute(
        "SELECT * FROM questions"
    ).fetchall()

    conn.close()

    score = 0

    for q in questions:

        user_answer = request.form.get(str(q[0]))

        if user_answer == q[6]:
            score += 1

    total_questions = 10

    percentage = round(
        (score / total_questions) * 100,
        2
    )

    return render_template(
        'result.html',
        score=score,
        total_questions=total_questions,
        percentage=percentage
    )
if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)