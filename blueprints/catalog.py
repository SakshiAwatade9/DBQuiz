from flask import Blueprint, abort, render_template

from database import get_connection
from blueprints.utils import login_required, current_user_id

bp = Blueprint("catalog", __name__)


@bp.route("/topics")
@login_required
def topics():
    conn = get_connection()
    rows = conn.execute(
        """
        SELECT t.id, t.slug, t.name, t.category, t.tab_label, t.description,
               COALESCE(tp.accuracy_pct, NULL) AS accuracy_pct,
               COALESCE(tp.questions_answered, 0) AS questions_answered,
               (SELECT COUNT(*) FROM questions q WHERE q.topic_id = t.id) AS question_count
        FROM topics t
        LEFT JOIN topic_performance tp
               ON tp.topic_id = t.id AND tp.user_id = ?
        ORDER BY t.id
        """,
        (current_user_id(),),
    ).fetchall()

    sql_topics = [r for r in rows if r["category"] == "sql"]
    dbms_topics = [r for r in rows if r["category"] == "dbms"]

    category_stats = conn.execute(
        "SELECT * FROM category_performance WHERE user_id = ?", (current_user_id(),)
    ).fetchall()
    cat_map = {r["category"]: r for r in category_stats}

    return render_template(
        "topics.html",
        sql_topics=sql_topics,
        dbms_topics=dbms_topics,
        cat_map=cat_map,
    )


@bp.route("/learn/<slug>")
@login_required
def learn(slug):
    conn = get_connection()
    topic = conn.execute("SELECT * FROM topics WHERE slug = ?", (slug,)).fetchone()
    if not topic:
        abort(404)
    concepts = conn.execute(
        "SELECT * FROM concepts WHERE topic_id = ? ORDER BY id", (topic["id"],)
    ).fetchall()
    return render_template("learn.html", topic=topic, concepts=concepts)
