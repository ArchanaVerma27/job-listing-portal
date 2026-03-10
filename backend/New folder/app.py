from flask import Flask, render_template, request, redirect, session
import sqlite3
import os

app = Flask(__name__)
app.secret_key = "secretkey"

UPLOAD_FOLDER = "uploads"
os.makedirs(UPLOAD_FOLDER, exist_ok=True)


# DATABASE CONNECTION
def get_db():
    conn = sqlite3.connect("database.db")
    conn.row_factory = sqlite3.Row
    return conn


# LOGIN PAGE
@app.route("/login", methods=["GET","POST"])
def login():

    if request.method == "POST":

        email = request.form.get("email")
        password = request.form.get("password")

        db = get_db()

        user = db.execute(
            "SELECT * FROM users WHERE email=? AND password=?",
            (email, password)
        ).fetchone()

        db.close()

        if user:
            session["user"] = user["username"]
            return redirect("/dashboard")
        else:
            return "Invalid login. Check email or password."

    return render_template("login.html")


# REGISTER PAGE
@app.route("/register", methods=["GET","POST"])
def register():

    if request.method == "POST":

        username = request.form.get("username")
        email = request.form.get("email")
        password = request.form.get("password")

        db = get_db()

        db.execute(
            "INSERT INTO users (username,email,password) VALUES (?,?,?)",
            (username, email, password)
        )

        db.commit()
        db.close()

        return redirect("/login")

    return render_template("register.html")


# DASHBOARD
@app.route("/dashboard")
def dashboard():

    if "user" not in session:
        return redirect("/login")

    username = session["user"]

    return render_template("dashboard.html", username=username)


# JOBS PAGE
@app.route("/jobs")
def jobs():

    if "user" not in session:
        return redirect("/login")

    return render_template("jobs.html")


# APPLY INTERNSHIP FORM
@app.route("/apply/<job>", methods=["GET","POST"])
def apply(job):

    if "user" not in session:
        return redirect("/login")

    if request.method == "POST":

        name = request.form.get("name")
        email = request.form.get("email")

        resume = request.files["resume"]

        if resume:
            filepath = os.path.join(UPLOAD_FOLDER, resume.filename)
            resume.save(filepath)

        db = get_db()

        db.execute(
            "INSERT INTO applications (username, job_title) VALUES (?, ?)",
            (name, job)
        )

        db.commit()
        db.close()

        return render_template("success.html")

    return render_template("apply.html", job=job)


# LOGOUT
@app.route("/logout")
def logout():
    session.clear()
    return redirect("/login")


if __name__ == "__main__":
    app.run(debug=True)