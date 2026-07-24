"""
A small read-only JSON API over the same SQLite database the web UI uses.
No answers or hints are ever exposed here — only what a client app would
legitimately need (catalog metadata, a user's own stats).
"""
from flask import Blueprint, jsonify, session

from database import get_connection
from blueprints.utils import current_user_id

bp = Blueprint("api", __name__, url_prefix="/api")


def _row_to_dict(row):
    return dict(row) if row else None


@bp.route("/topics")
def api_topics():
    conn = get_connection()
    rows = conn.execute(
        """
        SELECT t.slug, t.name, t.category, t.tab_label, t.description,
               (SELECT COUNT(*) FROM questions q WHERE q.topic_id = t.id) AS question_count,
               (SELECT COUNT(*) FROM concepts c WHERE c.topic_id = t.id) AS concept_count
        FROM topics t ORDER BY t.id
        """
    ).fetchall()
    return jsonify([_row_to_dict(r) for r in rows])


@bp.route("/topics/<slug>/concepts")
def api_topic_concepts(slug):
    conn = get_connection()
    topic = conn.execute("SELECT id, name FROM topics WHERE slug = ?", (slug,)).fetchone()
    if not topic:
        return jsonify({"error": "topic not found"}), 404
    concepts = conn.execute(
        "SELECT title, explanation, example_sql FROM concepts WHERE topic_id = ? ORDER BY id",
        (topic["id"],),
    ).fetchall()
    return jsonify({
        "topic": topic["name"],
        "concepts": [_row_to_dict(c) for c in concepts],
    })


@bp.route("/me/summary")
def api_me_summary():
    uid = current_user_id()
    if not uid:
        return jsonify({"error": "not logged in"}), 401
    conn = get_connection()
    summary = conn.execute("SELECT * FROM user_summary WHERE user_id = ?", (uid,)).fetchone()
    return jsonify(_row_to_dict(summary))


@bp.route("/me/topic-performance")
def api_me_topic_performance():
    uid = current_user_id()
    if not uid:
        return jsonify({"error": "not logged in"}), 401
    conn = get_connection()
    rows = conn.execute(
        "SELECT * FROM topic_performance WHERE user_id = ? ORDER BY accuracy_pct ASC", (uid,)
    ).fetchall()
    return jsonify([_row_to_dict(r) for r in rows])


@bp.route("/me/category-performance")
def api_me_category_performance():
    uid = current_user_id()
    if not uid:
        return jsonify({"error": "not logged in"}), 401
    conn = get_connection()
    rows = conn.execute(
        "SELECT * FROM category_performance WHERE user_id = ?", (uid,)
    ).fetchall()
    return jsonify([_row_to_dict(r) for r in rows])
