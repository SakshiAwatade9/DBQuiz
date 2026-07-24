import re
from datetime import datetime, timedelta, timezone

from flask import Blueprint, current_app, flash, redirect, render_template, request, session, url_for
from werkzeug.security import check_password_hash, generate_password_hash

from database import get_connection

bp = Blueprint("auth", __name__)

USERNAME_RE = re.compile(r"^[a-zA-Z0-9_]{3,32}$")
MAX_FAILED_ATTEMPTS = 5
LOCKOUT_MINUTES = 15


@bp.route("/")
def index():
    if session.get("user_id"):
        return redirect(url_for("catalog.topics"))
    return render_template("index.html")


@bp.route("/register", methods=["GET", "POST"])
def register():
    if session.get("user_id"):
        return redirect(url_for("catalog.topics"))

    if request.method == "GET":
        return render_template("register.html")

    username = request.form.get("username", "").strip()
    password = request.form.get("password", "")
    confirm = request.form.get("confirm_password", "")

    if not USERNAME_RE.match(username):
        flash("Username must be 3-32 characters: letters, numbers, and underscores only.", "error")
        return render_template("register.html", username=username), 400

    if len(password) < 8:
        flash("Password must be at least 8 characters.", "error")
        return render_template("register.html", username=username), 400

    if password != confirm:
        flash("Passwords don't match.", "error")
        return render_template("register.html", username=username), 400

    conn = get_connection()
    existing = conn.execute("SELECT id FROM users WHERE username = ?", (username,)).fetchone()
    if existing:
        # Deliberately generic — don't confirm or deny which usernames exist
        # any more precisely than this single message.
        flash("That username is unavailable. Try another.", "error")
        return render_template("register.html", username=username), 400

    password_hash = generate_password_hash(password)
    cur = conn.execute(
        "INSERT INTO users (username, password_hash) VALUES (?, ?)",
        (username, password_hash),
    )
    conn.commit()

    session.clear()
    session["user_id"] = cur.lastrowid
    session["username"] = username
    current_app.logger.info("New user registered: %s", username)
    return redirect(url_for("catalog.topics"))


@bp.route("/login", methods=["GET", "POST"])
def login():
    if session.get("user_id"):
        return redirect(url_for("catalog.topics"))

    if request.method == "GET":
        return render_template("login.html")

    username = request.form.get("username", "").strip()
    password = request.form.get("password", "")
    generic_error = "Incorrect username or password."

    conn = get_connection()
    user = conn.execute(
        "SELECT * FROM users WHERE username = ?", (username,)
    ).fetchone()

    if not user:
        # Hash a dummy password anyway so login takes roughly the same time
        # whether or not the username exists — resists username enumeration
        # via response-time timing.
        generate_password_hash("dummy-timing-equalizer")
        flash(generic_error, "error")
        return render_template("login.html", username=username), 401

    if user["locked_until"] and datetime.fromisoformat(user["locked_until"]) > datetime.now(timezone.utc):
        flash("Too many failed attempts. Try again in a few minutes.", "error")
        return render_template("login.html", username=username), 429

    if not check_password_hash(user["password_hash"], password):
        failed = user["failed_login_count"] + 1
        locked_until = None
        if failed >= MAX_FAILED_ATTEMPTS:
            locked_until = (datetime.now(timezone.utc) + timedelta(minutes=LOCKOUT_MINUTES)).isoformat()
            failed = 0
            current_app.logger.warning("Account locked after repeated failed logins: %s", username)
        conn.execute(
            "UPDATE users SET failed_login_count = ?, locked_until = ? WHERE id = ?",
            (failed, locked_until, user["id"]),
        )
        conn.commit()
        flash(generic_error, "error")
        return render_template("login.html", username=username), 401

    conn.execute(
        "UPDATE users SET failed_login_count = 0, locked_until = NULL WHERE id = ?",
        (user["id"],),
    )
    conn.commit()

    session.clear()
    session["user_id"] = user["id"]
    session["username"] = user["username"]
    session.permanent = True
    return redirect(url_for("catalog.topics"))


@bp.route("/logout", methods=["POST"])
def logout():
    session.clear()
    return redirect(url_for("auth.index"))
