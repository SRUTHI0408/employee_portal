from flask import Flask, render_template, request, redirect, session

app = Flask(__name__)
app.secret_key = "secret123"

# Temporary storage (acts like database)
users = {}


# LOGIN PAGE
@app.route("/", methods=["GET", "POST"])
def login():

    if request.method == "POST":
        email = request.form.get("email")
        password = request.form.get("password")

        # Check user
        if email in users and users[email] == password:
            session["employee"] = email
            return redirect("/dashboard")
        else:
            return render_template("login.html", error="Invalid email or password ❌")

    return render_template("login.html")


# REGISTER PAGE
@app.route("/register", methods=["GET", "POST"])
def register():

    if request.method == "POST":
        email = request.form.get("email")
        password = request.form.get("password")

        # Save user
        users[email] = password

        return redirect("/")

    return render_template("register.html")


# DASHBOARD
@app.route("/dashboard")
def dashboard():

    if "employee" not in session:
        return redirect("/")

    return render_template("dashboard.html", name=session["employee"])


# LOGOUT
@app.route("/logout")
def logout():
    session.pop("employee", None)
    return redirect("/")


if __name__ == "__main__":
    app.run(debug=True)