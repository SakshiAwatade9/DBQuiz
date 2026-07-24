from functools import wraps

from flask import redirect, session, url_for


def login_required(view):
    """Redirect anonymous visitors to the landing page instead of 500ing."""
    @wraps(view)
    def wrapped(*args, **kwargs):
        if not session.get("user_id"):
            return redirect(url_for("auth.index"))
        return view(*args, **kwargs)
    return wrapped


def current_user_id():
    return session.get("user_id")
