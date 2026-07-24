-- ============================================================
-- DBQuiz schema — SQLite
-- This is the DBMS core of the project: every quiz, score, and
-- tutor lookup is answered with a SQL query against these tables.
-- ============================================================

PRAGMA foreign_keys = ON;

DROP TABLE IF EXISTS attempt_answers;
DROP TABLE IF EXISTS quiz_attempts;
DROP TABLE IF EXISTS questions;
DROP TABLE IF EXISTS concepts;
DROP TABLE IF EXISTS topics;
DROP TABLE IF EXISTS users;

CREATE TABLE users (
    id                  INTEGER PRIMARY KEY AUTOINCREMENT,
    username            TEXT NOT NULL UNIQUE,
    password_hash       TEXT NOT NULL,
    failed_login_count  INTEGER NOT NULL DEFAULT 0,
    locked_until        TEXT,
    created_at          TEXT NOT NULL DEFAULT (datetime('now'))
);

CREATE TABLE topics (
    id            INTEGER PRIMARY KEY AUTOINCREMENT,
    slug          TEXT NOT NULL UNIQUE,
    name          TEXT NOT NULL,
    category      TEXT NOT NULL CHECK (category IN ('sql', 'dbms')),
    tab_label     TEXT NOT NULL,       -- short reference code shown on the topic card (e.g. "A — BASICS")
    description   TEXT NOT NULL,       -- one-line summary shown on the topic card
    theory_intro  TEXT NOT NULL DEFAULT ''  -- a fuller theory overview shown at the top of the learn page
);

-- The rule-based tutor's knowledge base. No API calls: explanations
-- are authored once and looked up by concept/topic at request time.
CREATE TABLE concepts (
    id          INTEGER PRIMARY KEY AUTOINCREMENT,
    topic_id    INTEGER NOT NULL REFERENCES topics(id),
    title       TEXT NOT NULL,
    explanation TEXT NOT NULL,
    example_sql TEXT
);

CREATE TABLE questions (
    id              INTEGER PRIMARY KEY AUTOINCREMENT,
    topic_id        INTEGER NOT NULL REFERENCES topics(id),
    concept_id      INTEGER REFERENCES concepts(id),
    question_text   TEXT NOT NULL,
    option_a        TEXT NOT NULL,
    option_b        TEXT NOT NULL,
    option_c        TEXT NOT NULL,
    option_d        TEXT NOT NULL,
    correct_option  TEXT NOT NULL CHECK (correct_option IN ('A','B','C','D')),
    difficulty      TEXT NOT NULL CHECK (difficulty IN ('easy','medium','hard')),
    hint            TEXT NOT NULL   -- shown immediately when the answer is wrong
);

CREATE TABLE quiz_attempts (
    id              INTEGER PRIMARY KEY AUTOINCREMENT,
    user_id         INTEGER NOT NULL REFERENCES users(id),
    topic_id        INTEGER REFERENCES topics(id),   -- NULL = mixed/all topics
    total_questions INTEGER NOT NULL,
    correct_count   INTEGER NOT NULL DEFAULT 0,
    started_at      TEXT NOT NULL DEFAULT (datetime('now')),
    completed_at    TEXT
);

CREATE TABLE attempt_answers (
    id              INTEGER PRIMARY KEY AUTOINCREMENT,
    attempt_id      INTEGER NOT NULL REFERENCES quiz_attempts(id),
    question_id     INTEGER NOT NULL REFERENCES questions(id),
    selected_option TEXT CHECK (selected_option IN ('A','B','C','D')),
    is_correct      INTEGER NOT NULL DEFAULT 0
);

-- ------------------------------------------------------------
-- Indexes: speed up the columns this app actually filters and
-- joins on. Without these, every dashboard/quiz query above a
-- trivial data size degrades to a full table scan.
-- ------------------------------------------------------------
CREATE INDEX idx_topics_category        ON topics(category);
CREATE INDEX idx_concepts_topic         ON concepts(topic_id);
CREATE INDEX idx_questions_topic        ON questions(topic_id);
CREATE INDEX idx_questions_difficulty   ON questions(difficulty);
CREATE INDEX idx_attempts_user          ON quiz_attempts(user_id);
CREATE INDEX idx_attempts_topic         ON quiz_attempts(topic_id);
CREATE INDEX idx_answers_attempt        ON attempt_answers(attempt_id);
CREATE INDEX idx_answers_question       ON attempt_answers(question_id);

-- ------------------------------------------------------------
-- Views: this is where the "intelligence" of the tutor actually
-- lives — plain SQL aggregation, no external model required.
-- ------------------------------------------------------------

-- Per-user, per-topic accuracy. Powers the dashboard and the
-- "practice your weak topics" recommendation.
CREATE VIEW topic_performance AS
SELECT
    qa.user_id,
    t.id                                            AS topic_id,
    t.name                                          AS topic_name,
    t.category                                      AS topic_category,
    COUNT(aa.id)                                    AS questions_answered,
    SUM(aa.is_correct)                              AS correct_answers,
    ROUND(100.0 * SUM(aa.is_correct) / COUNT(aa.id), 1) AS accuracy_pct
FROM attempt_answers aa
JOIN quiz_attempts qa ON qa.id = aa.attempt_id
JOIN questions q      ON q.id = aa.question_id
JOIN topics t         ON t.id = q.topic_id
GROUP BY qa.user_id, t.id;

-- Overall summary per user.
CREATE VIEW user_summary AS
SELECT
    u.id                                             AS user_id,
    u.username,
    COUNT(DISTINCT qa.id)                            AS attempts_taken,
    COALESCE(SUM(qa.correct_count), 0)               AS total_correct,
    COALESCE(SUM(qa.total_questions), 0)             AS total_questions,
    CASE WHEN COALESCE(SUM(qa.total_questions), 0) = 0 THEN 0
         ELSE ROUND(100.0 * SUM(qa.correct_count) / SUM(qa.total_questions), 1)
    END                                               AS overall_accuracy
FROM users u
LEFT JOIN quiz_attempts qa ON qa.user_id = u.id AND qa.completed_at IS NOT NULL
GROUP BY u.id;

-- Per-user accuracy split by SQL vs. DBMS theory track.
CREATE VIEW category_performance AS
SELECT
    qa.user_id,
    t.category                                          AS category,
    COUNT(aa.id)                                         AS questions_answered,
    SUM(aa.is_correct)                                   AS correct_answers,
    ROUND(100.0 * SUM(aa.is_correct) / COUNT(aa.id), 1)  AS accuracy_pct
FROM attempt_answers aa
JOIN quiz_attempts qa ON qa.id = aa.attempt_id
JOIN questions q      ON q.id = aa.question_id
JOIN topics t         ON t.id = q.topic_id
GROUP BY qa.user_id, t.category;
