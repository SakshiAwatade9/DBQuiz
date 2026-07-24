from flask import Blueprint, render_template, request, redirect, url_for, session

from database import get_connection

bp = Blueprint("auth", __name__)


@bp.route("/")
def index():
    if session.get("user_id"):
        return redirect(url_for("catalog.topics"))
    return render_template("index.html")


@bp.route("/start", methods=["POST"])
def start():
    username = request.form.get("username", "").strip()
    if not username:
        return redirect(url_for("auth.index"))

    conn = get_connection()
    row = conn.execute("SELECT id FROM users WHERE username = ?", (username,)).fetchone()
    if row:
        user_id = row["id"]
    else:
        cur = conn.execute("INSERT INTO users (username) VALUES (?)", (username,))
        conn.commit()
        user_id = cur.lastrowid

    session["user_id"] = user_id
    session["username"] = username
    return redirect(url_for("catalog.topics"))


@bp.route("/logout")
def logout():
    session.clear()
    return redirect(url_for("auth.index"))
