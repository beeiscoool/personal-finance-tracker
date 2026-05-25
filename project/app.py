from flask import Flask, render_template, request, redirect, session
from flask_session import Session
from cs50 import SQL

app = Flask(__name__)

# Configure session
app.config["SESSION_PERMANENT"] = False
app.config["SESSION_TYPE"] = "filesystem"
Session(app)

# Connect database
db = SQL("sqlite:///finance.db")


@app.route("/")
def index():
    if "user_id" not in session:
        return redirect("/login")

    transactions = db.execute(
        "SELECT * FROM transactions WHERE user_id = ?",
        session["user_id"]
    )

    balance = 0

    for transaction in transactions:
        if transaction["type"] == "Income":
            balance += transaction["amount"]
        else:
            balance -= transaction["amount"]

    return render_template("index.html", transactions=transactions, balance=balance)


@app.route("/register", methods=["GET", "POST"])
def register():
    if request.method == "POST":

        username = request.form.get("username")
        password = request.form.get("password")

        if not username or not password:
            return "Missing username or password"

        rows = db.execute(
            "SELECT * FROM users WHERE username = ?",
            username
        )

        if len(rows) != 0:
            return "Username already exists"

        db.execute(
            "INSERT INTO users (username, password) VALUES (?, ?)",
            username,
            password
        )

        return redirect("/login")

    return render_template("register.html")


@app.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":

        username = request.form.get("username")
        password = request.form.get("password")

        rows = db.execute(
            "SELECT * FROM users WHERE username = ? AND password = ?",
            username,
            password
        )

        if len(rows) != 1:
            return "Invalid username or password"

        session.clear()
        session["user_id"] = rows[0]["id"]

        return redirect("/")

    return render_template("login.html")


@app.route("/logout")
def logout():
    session.clear()
    return redirect("/login")


@app.route("/add", methods=["GET", "POST"])
def add():
    if "user_id" not in session:
        return redirect("/login")

    if request.method == "POST":

        title = request.form.get("title")
        amount = request.form.get("amount")
        transaction_type = request.form.get("type")

        if not title or not amount or not transaction_type:
            return "Missing title, amount, or type"

        amount = float(amount)

        db.execute(
            """
            INSERT INTO transactions
            (user_id, title, amount, type)
            VALUES (?, ?, ?, ?)
            """,
            session["user_id"],
            title,
            amount,
            transaction_type
        )

        return redirect("/")

    return render_template("add.html")


@app.route("/history")
def history():
    if "user_id" not in session:
        return redirect("/login")

    transactions = db.execute(
        "SELECT * FROM transactions WHERE user_id = ?",
        session["user_id"]
    )

    return render_template("history.html", transactions=transactions)


if __name__ == "__main__":
    app.run(debug=True)
