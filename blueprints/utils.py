from functools import wraps

from flask import flash, g, redirect, session, url_for

from database import get_connection


def login_required(view):
    """Redirect anonymous visitors to the landing page instead of 500ing.

    Also guards against a stale session: if the browser has a signed
    session cookie referencing a user_id that no longer exists in the
    database (e.g. the DB was reset/reseeded during development, or the
    account was deleted), we clear the session and send them to log in
    again instead of letting a later INSERT hit a FOREIGN KEY constraint.
    """
    @wraps(view)
    def wrapped(*args, **kwargs):
        user_id = session.get("user_id")
        if not user_id:
            return redirect(url_for("auth.index"))

        if not _user_exists(user_id):
            session.clear()
            flash("Your session has expired. Please log in again.", "error")
            return redirect(url_for("auth.login"))

        return view(*args, **kwargs)
    return wrapped


def _user_exists(user_id):
    """Cache the check per-request in flask.g so login_required doesn't
    run an extra query on every route when called multiple times."""
    cache_key = f"_user_exists_{user_id}"
    if not hasattr(g, cache_key):
        conn = get_connection()
        row = conn.execute("SELECT 1 FROM users WHERE id = ?", (user_id,)).fetchone()
        setattr(g, cache_key, row is not None)
    return getattr(g, cache_key)


def current_user_id():
    return session.get("user_id")
