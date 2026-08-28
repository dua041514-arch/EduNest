from flask import Flask, render_template, request, redirect, url_for, session

app = Flask(__name__)

# Session ke liye secret key
app.secret_key = "edunest-secret-key"


# ---------------- HOME / LOGIN ----------------

@app.route("/", methods=["GET", "POST"])
def login():

    if request.method == "POST":
        username = request.form.get("username")
        password = request.form.get("password")

        # Temporary student login
        if username == "student" and password == "1234":
            session["student_logged_in"] = True
            session["student_name"] = "Student"
            return redirect(url_for("dashboard"))

        return render_template(
            "login.html",
            error="Invalid username or password."
        )

    return render_template("login.html")


# ---------------- DASHBOARD ----------------

@app.route("/dashboard")
def dashboard():

    if not session.get("student_logged_in"):
        return redirect(url_for("login"))

    return render_template("dashboard.html")


# ---------------- ATTENDANCE ----------------

@app.route("/attendance")
def attendance():

    if not session.get("student_logged_in"):
        return redirect(url_for("login"))

    return render_template("attendance.html")


# ---------------- SYLLABUS ----------------

@app.route("/syllabus")
def syllabus():

    if not session.get("student_logged_in"):
        return redirect(url_for("login"))

    return render_template("syllabus2.html")


# ---------------- MONTHLY TESTS ----------------

@app.route("/tests")
def tests():

    if not session.get("student_logged_in"):
        return redirect(url_for("login"))

    return render_template("tests.html")


# ---------------- COMPUTER PROJECTS ----------------

@app.route("/projects")
def projects():

    if not session.get("student_logged_in"):
        return redirect(url_for("login"))

    return render_template("projects.html")


# ---------------- STUDENT PROFILE ----------------

@app.route("/profile")
def profile():

    if not session.get("student_logged_in"):
        return redirect(url_for("login"))

    return render_template("profile.html")


# ---------------- LOGOUT ----------------

@app.route("/logout")
def logout():

    session.clear()
    return redirect(url_for("login"))


# ---------------- RUN APP ----------------

if __name__ == "__main__":
    app.run(debug=True)