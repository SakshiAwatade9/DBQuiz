import sqlite3
from flask import current_app, g


def get_connection():
    """Return a request-scoped SQLite connection, reused across a single request."""
    if "db" not in g:
        conn = sqlite3.connect(current_app.config["DB_PATH"], timeout=10)
        conn.row_factory = sqlite3.Row
        conn.execute("PRAGMA foreign_keys = ON")
        # WAL lets readers and a writer work concurrently instead of
        # blocking on the whole-file lock SQLite uses by default —
        # important once more than one gunicorn worker/thread is live.
        conn.execute("PRAGMA journal_mode = WAL")
        conn.execute("PRAGMA busy_timeout = 5000")
        g.db = conn
    return g.db


def close_connection(exception=None):
    conn = g.pop("db", None)
    if conn is not None:
        conn.close()


def init_db(app, force=False):
    """Create tables from schema.sql and seed with topics/concepts/questions.
    If force=True, wipes and rebuilds even if the DB already has data."""
    db_path = app.config["DB_PATH"]
    fresh = force or not db_path.exists()

    conn = sqlite3.connect(db_path)
    conn.row_factory = sqlite3.Row
    cur = conn.cursor()

    if not fresh:
        try:
            count = cur.execute("SELECT COUNT(*) FROM topics").fetchone()[0]
            if count > 0:
                conn.close()
                return
        except sqlite3.OperationalError:
            fresh = True

    conn.executescript(app.config["SCHEMA_PATH"].read_text())

    from seed_data import TOPICS, CONCEPTS, QUESTIONS

    topic_ids = {}
    for t in TOPICS:
        cur.execute(
            """INSERT INTO topics (slug, name, category, tab_label, description, theory_intro)
               VALUES (?,?,?,?,?,?)""",
            (t["slug"], t["name"], t["category"], t["tab_label"], t["description"],
             t.get("theory_intro", "")),
        )
        topic_ids[t["slug"]] = cur.lastrowid

    concept_ids = {}  # (slug, title) -> id
    for slug, concepts in CONCEPTS.items():
        for title, explanation, example_sql in concepts:
            cur.execute(
                "INSERT INTO concepts (topic_id, title, explanation, example_sql) VALUES (?,?,?,?)",
                (topic_ids[slug], title, explanation, example_sql),
            )
            concept_ids[(slug, title)] = cur.lastrowid

    for slug, questions in QUESTIONS.items():
        for (qtext, a, b, c, d, correct, difficulty, hint, concept_title) in questions:
            cid = concept_ids.get((slug, concept_title))
            cur.execute(
                """INSERT INTO questions
                   (topic_id, concept_id, question_text, option_a, option_b, option_c, option_d,
                    correct_option, difficulty, hint)
                   VALUES (?,?,?,?,?,?,?,?,?,?)""",
                (topic_ids[slug], cid, qtext, a, b, c, d, correct, difficulty, hint),
            )

    conn.commit()
    conn.close()
