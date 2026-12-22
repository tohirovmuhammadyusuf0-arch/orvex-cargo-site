
from flask import (
    Flask,
    render_template,
    request,
    redirect,
    url_for,
    session,
    flash,
    jsonify
)

from werkzeug.security import (
    generate_password_hash,
    check_password_hash
)

import os

# =====================================
# ORVEX CARGO - FLASK SOZLAMALARI
# =====================================

app = Flask(__name__)

# Maxfiy kalit
app.secret_key = os.environ.get("VALUE_SECRET_KEY")

# Admin sozlamalari
ADMIN_USERNAME = "admin"
ADMIN_PASSWORD = os.environ.get("VALUE_ADMIN_PASSWORD")

# Xavfsizlik tekshiruvi
if not app.secret_key:
    raise RuntimeError("VALUE_SECRET_KEY sozlanmagan!")

if not ADMIN_PASSWORD:
    raise RuntimeError("VALUE_ADMIN_PASSWORD sozlanmagan!")

# Admin parolini hash qilish
ADMIN_PASSWORD_HASH = generate_password_hash(ADMIN_PASSWORD)


# =====================================
# BOSH SAHIFA
# =====================================

@app.route("/")
def home():
    return render_template("index.html")


# =====================================
# XIZMATLAR
# =====================================

@app.route("/services")
def services():
    return render_template("services.html")


# =====================================
# KALKULYATOR
# =====================================

@app.route("/calculator")
def calculator():
    return render_template("calculator.html")


# =====================================
# BIZ HAQIMIZDA
# =====================================

@app.route("/about")
def about():
    return render_template("about.html")


# =====================================
# ALOQA
# =====================================

@app.route("/contact")
def contact():
    return render_template("contact.html")


# =====================================
# ADMIN LOGIN
# =====================================

@app.route("/admin/login", methods=["GET", "POST"])
def admin_login():

    if request.method == "POST":

        username = request.form.get("username", "")
        password = request.form.get("password", "")

        if (
            username == ADMIN_USERNAME
            and check_password_hash(
                ADMIN_PASSWORD_HASH,
                password
            )
        ):

            session.clear()
            session["admin_logged_in"] = True

            return redirect(url_for("admin_dashboard"))

        flash("Login yoki parol noto‘g‘ri!")

    return render_template("admin_login.html")


# =====================================
# ADMIN PANEL
# =====================================

@app.route("/admin")
def admin_dashboard():

    if not session.get("admin_logged_in"):
        return redirect(url_for("admin_login"))

    return render_template("admin_dashboard.html")


# =====================================
# ADMIN LOGOUT
# =====================================

@app.route("/admin/logout")
def admin_logout():

    session.clear()

    return redirect(url_for("admin_login"))


# =====================================
# BACKEND TEKSHIRISH
# =====================================

@app.route("/api/health")
def health():

    return jsonify({
        "status": "success",
        "message": "ORVEX CARGO backend ishlayapti!"
    })


# =====================================
# SERVER
# =====================================

if __name__ == "__main__":

    app.run(
        host="0.0.0.0",
        port=5000,
        debug=False
    )
