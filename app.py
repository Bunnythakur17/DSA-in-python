from flask import Flask, render_template, request, redirect, url_for, session, flash

app = Flask(__name__)
app.secret_key = "dev-secret-key-change-this"

# Demo credentials (replace with real auth in production)
DEMO_USER = "admin"
DEMO_PASS = "password"


def is_logged_in():
    return session.get("logged_in")


@app.route("/")
def index():
    if is_logged_in():
        return redirect(url_for("dashboard"))
    return redirect(url_for("login"))


@app.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        username = request.form.get("username", "").strip()
        password = request.form.get("password", "")
        if username == DEMO_USER and password == DEMO_PASS:
            session["logged_in"] = True
            session["username"] = username
            flash("Successfully logged in.", "success")
            return redirect(url_for("dashboard"))
        flash("Invalid username or password.", "error")
        return render_template("login.html", username=username)
    return render_template("login.html")


@app.route("/dashboard")
def dashboard():
    if not is_logged_in():
        flash("Please log in to view the dashboard.", "error")
        return redirect(url_for("login"))
    username = session.get("username", "User")
    return render_template("dashboard.html", username=username)


@app.route("/logout")
def logout():
    session.clear()
    flash("You have been logged out.", "info")
    return redirect(url_for("login"))


if __name__ == "__main__":
    app.run(debug=True)
