"""
Production WSGI entry point.

Run with:  gunicorn -c gunicorn_conf.py wsgi:app
Do NOT use `python app.py` or Flask's built-in dev server in production —
it is single-threaded, unoptimized, and not hardened against real traffic.
"""
from app import create_app

app = create_app()
