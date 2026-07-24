from flask import Blueprint, render_template

from database import get_connection
from blueprints.utils import login_required, current_user_id

bp = Blueprint("dashboard", __name__)


@bp.route("/dashboard")
@login_required
def dashboard():
    uid = current_user_id()
    conn = get_connection()

    summary = conn.execute("SELECT * FROM user_summary WHERE user_id = ?", (uid,)).fetchone()
    topic_stats = conn.execute(
        "SELECT * FROM topic_performance WHERE user_id = ? ORDER BY accuracy_pct ASC", (uid,)
    ).fetchall()
    category_stats = conn.execute(
        "SELECT * FROM category_performance WHERE user_id = ?", (uid,)
    ).fetchall()
    recent_attempts = conn.execute(
        """
        SELECT qa.id, qa.total_questions, qa.correct_count, qa.completed_at,
               COALESCE(t.name, 'Mixed') AS topic_name
        FROM quiz_attempts qa
        LEFT JOIN topics t ON t.id = qa.topic_id
        WHERE qa.user_id = ? AND qa.completed_at IS NOT NULL
        ORDER BY qa.completed_at DESC
        LIMIT 8
        """,
        (uid,),
    ).fetchall()

    weakest = None
    if topic_stats:
        candidates = [t for t in topic_stats if t["questions_answered"] >= 3]
        if candidates:
            weakest = candidates[0]

    return render_template(
        "dashboard.html",
        summary=summary,
        topic_stats=topic_stats,
        category_stats=category_stats,
        recent_attempts=recent_attempts,
        weakest=weakest,
    )
