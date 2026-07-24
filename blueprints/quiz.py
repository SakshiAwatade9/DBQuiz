from flask import Blueprint, abort, current_app, flash, redirect, render_template, request, session, url_for

from database import get_connection
from blueprints.utils import login_required, current_user_id

bp = Blueprint("quiz", __name__)


@bp.route("/quiz/start", methods=["POST"])
@login_required
def quiz_start():
    cfg = current_app.config
    topic_slug = request.form.get("topic_slug", "mixed")
    difficulty = request.form.get("difficulty", "any")
    if difficulty not in cfg["VALID_DIFFICULTIES"]:
        difficulty = "any"

    try:
        requested_count = int(request.form.get("count", 5))
    except ValueError:
        requested_count = 5
    requested_count = max(cfg["MIN_QUIZ_QUESTIONS"], min(requested_count, cfg["MAX_QUIZ_QUESTIONS"]))

    conn = get_connection()

    clauses = []
    params = []
    topic_id = None
    topic_name = "this selection"
    if topic_slug != "mixed":
        topic = conn.execute("SELECT id, name FROM topics WHERE slug = ?", (topic_slug,)).fetchone()
        if not topic:
            abort(404)
        topic_id = topic["id"]
        topic_name = topic["name"]
        clauses.append("topic_id = ?")
        params.append(topic_id)
    if difficulty != "any":
        clauses.append("difficulty = ?")
        params.append(difficulty)

    # How many questions actually match this filter combo, so we can tell
    # the person clearly if we're about to give them fewer than they asked for.
    where_sql = f"WHERE {' AND '.join(clauses)}" if clauses else ""
    available = conn.execute(
        f"SELECT COUNT(*) AS n FROM questions {where_sql}", params
    ).fetchone()["n"]

    if available == 0:
        diff_label = f"{difficulty} " if difficulty != "any" else ""
        flash(
            f"There are no {diff_label}questions for {topic_name} yet. "
            "Try a different difficulty.",
            "error",
        )
        return redirect(url_for("catalog.topics"))

    actual_count = min(requested_count, available)
    questions = conn.execute(
        f"SELECT id FROM questions {where_sql} ORDER BY RANDOM() LIMIT ?",
        (*params, actual_count),
    ).fetchall()
    question_ids = [q["id"] for q in questions]

    if actual_count < requested_count:
        diff_label = f"{difficulty} " if difficulty != "any" else ""
        flash(
            f"Only {available} {diff_label}question(s) available for {topic_name} — "
            f"starting a {available}-question quiz instead of {requested_count}.",
            "info",
        )

    cur = conn.execute(
        "INSERT INTO quiz_attempts (user_id, topic_id, total_questions) VALUES (?,?,?)",
        (current_user_id(), topic_id, len(question_ids)),
    )
    attempt_id = cur.lastrowid
    conn.commit()

    session["active_attempt"] = attempt_id
    session["active_questions"] = question_ids
    return redirect(url_for("quiz.quiz_take"))


@bp.route("/quiz")
@login_required
def quiz_take():
    question_ids = session.get("active_questions")
    attempt_id = session.get("active_attempt")
    if not question_ids or not attempt_id:
        return redirect(url_for("catalog.topics"))

    conn = get_connection()
    placeholders = ",".join("?" * len(question_ids))
    rows = conn.execute(
        f"""SELECT q.*, t.name AS topic_name, t.tab_label
            FROM questions q JOIN topics t ON t.id = q.topic_id
            WHERE q.id IN ({placeholders})""",
        question_ids,
    ).fetchall()

    by_id = {r["id"]: r for r in rows}
    ordered = [by_id[qid] for qid in question_ids if qid in by_id]

    return render_template("quiz.html", questions=ordered, attempt_id=attempt_id)


@bp.route("/quiz/submit", methods=["POST"])
@login_required
def quiz_submit():
    attempt_id = session.get("active_attempt")
    question_ids = session.get("active_questions")
    if not attempt_id or not question_ids:
        return redirect(url_for("catalog.topics"))

    conn = get_connection()
    correct_count = 0

    for qid in question_ids:
        selected = request.form.get(f"q{qid}")
        row = conn.execute("SELECT correct_option FROM questions WHERE id = ?", (qid,)).fetchone()
        is_correct = 1 if (selected and selected == row["correct_option"]) else 0
        correct_count += is_correct
        conn.execute(
            """INSERT INTO attempt_answers (attempt_id, question_id, selected_option, is_correct)
               VALUES (?,?,?,?)""",
            (attempt_id, qid, selected, is_correct),
        )

    conn.execute(
        """UPDATE quiz_attempts SET correct_count = ?, completed_at = datetime('now')
           WHERE id = ?""",
        (correct_count, attempt_id),
    )
    conn.commit()

    session.pop("active_attempt", None)
    session.pop("active_questions", None)
    return redirect(url_for("quiz.results", attempt_id=attempt_id))


@bp.route("/results/<int:attempt_id>")
@login_required
def results(attempt_id):
    conn = get_connection()
    attempt = conn.execute(
        "SELECT * FROM quiz_attempts WHERE id = ? AND user_id = ?",
        (attempt_id, current_user_id()),
    ).fetchone()
    if not attempt:
        abort(404)

    breakdown = conn.execute(
        """
        SELECT aa.selected_option, aa.is_correct,
               q.question_text, q.option_a, q.option_b, q.option_c, q.option_d,
               q.correct_option, q.hint, q.difficulty, t.name AS topic_name,
               c.title AS concept_title, c.explanation AS concept_explanation
        FROM attempt_answers aa
        JOIN questions q ON q.id = aa.question_id
        JOIN topics t ON t.id = q.topic_id
        LEFT JOIN concepts c ON c.id = q.concept_id
        WHERE aa.attempt_id = ?
        ORDER BY aa.id
        """,
        (attempt_id,),
    ).fetchall()

    score_pct = round(100 * attempt["correct_count"] / attempt["total_questions"]) \
        if attempt["total_questions"] else 0

    return render_template("results.html", attempt=attempt, breakdown=breakdown, score_pct=score_pct)
