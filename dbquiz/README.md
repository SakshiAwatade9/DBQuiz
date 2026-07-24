# DBQuiz — a SQL & DBMS learning platform with no API keys

A self-contained learning tool covering the SQL query language and the DBMS
theory behind it, as two clearly separated tracks. There is no call out to
any AI service anywhere in this codebase — the "tutor" is a hand-written
knowledge base, and every stat on the dashboard is plain SQL aggregation
over your own quiz history.

## Two tracks, thirteen topics

**SQL** (the query language) — SQL Basics, Joins, Aggregation & Grouping,
Subqueries & Set Operations, Views/Indexes/Optimization, Stored Procedures &
Triggers, Window Functions.

**DBMS** (systems theory) — Keys & Normalization, Transactions &
Concurrency, ER Modeling & Constraints, DBMS Architecture & Data Models,
Indexing Structures & File Organization, Concurrency Control & Recovery.

Each topic has a **theory overview** (a full paragraph introducing the
topic), **4 detailed concept cards** with explanations and SQL examples
where relevant, and an **8-question quiz** generated directly from that
theory — every question links back to the concept it tests, so a wrong
answer surfaces the exact explanation you need.

**104 questions, 52 concept cards, 13 topics** in total.

## Why no API keys are needed

- **Quiz generation** — `SELECT ... WHERE topic_id = ? AND difficulty = ? ORDER BY RANDOM() LIMIT n`.
- **Grading** — each submitted answer is compared to `correct_option` in SQL.
- **Tutoring** — every question links to a `concepts` row; on a wrong
  answer, that explanation and a topic-specific hint render immediately.
- **Progress tracking** — SQL views (`topic_performance`, `user_summary`,
  `category_performance`) compute everything the dashboard shows, including
  your accuracy split by SQL vs. DBMS track.

## Design

A clean, professional interface: neutral grays, a restrained blue primary,
Inter for UI text and JetBrains Mono for code/data. The SQL and DBMS tracks
each get a distinct accent color (blue / violet) so you can tell at a glance
which track a topic or stat belongs to, without the interface being noisy.

## Architecture

Application factory + blueprints, the way a small production Flask service
is usually structured:

```
dbquiz/
├── app.py               Application factory (create_app), error handlers
├── config.py             Config: DB path, secret key, quiz limits
├── database.py             Request-scoped connections (flask.g), schema init/seed
├── schema.sql                Tables, indexes, and views — the DBMS design
├── seed_data.py                13 topics' worth of theory, concepts, and questions
├── blueprints/
│   ├── auth.py                  Onboarding (username-based session)
│   ├── catalog.py                 Topic listing (split by track) + theory pages
│   ├── quiz.py                      Quiz generation, grading, results
│   ├── dashboard.py                   SQL-aggregated progress view
│   ├── api.py                           Read-only JSON API
│   └── utils.py                           Shared login_required decorator
├── templates/            Jinja2 HTML
├── static/css/style.css    Design system
└── requirements.txt
```

## Running it

```bash
pip install -r requirements.txt
python app.py
```

Open **http://localhost:5000**. The database (`dbquiz.sqlite3`) and all
tables/seed data are created automatically on first run.

To reset all data (wipe scores, start fresh):

```bash
python3 -c "
from app import create_app
from database import init_db
app = create_app()
with app.app_context():
    init_db(app, force=True)
"
```

Environment variables (all optional):

- `SECRET_KEY` — Flask session signing key (set this in production)
- `DBQUIZ_DB_PATH` — override the SQLite file location

## Data model

- `users` — one row per learner (username only — this is a demo, no auth)
- `topics` — the 13 topics, each tagged `category = 'sql' | 'dbms'`, with a
  `theory_intro` overview column plus its short card description
- `concepts` — the tutor's knowledge base, one row per explainable idea
- `questions` — the question bank, each linked to a topic, a concept, and a difficulty
- `quiz_attempts` / `attempt_answers` — your history

Indexes cover every column the app actually filters or joins on
(`category`, `topic_id`, `difficulty`, `user_id`, `attempt_id`,
`question_id`) — see `schema.sql`.

## JSON API

| Route | Description |
|---|---|
| `GET /api/topics` | All topics (with category) and question/concept counts |
| `GET /api/topics/<slug>/concepts` | A topic's tutor explanations |
| `GET /api/me/summary` | The logged-in user's overall stats |
| `GET /api/me/topic-performance` | The logged-in user's per-topic accuracy |
| `GET /api/me/category-performance` | The logged-in user's SQL vs. DBMS accuracy |

## Extending it

- Add more questions/theory in `seed_data.py` (tag new topics with
  `"category": "sql"` or `"category": "dbms"`), then re-run
  `init_db(app, force=True)`.
- Swap SQLite for Postgres/MySQL by changing the connection logic in
  `database.py` — the schema and queries are close to standard SQL already.
- Add real authentication (passwords, OAuth) in `blueprints/auth.py` — the
  session-based `login_required` decorator in `blueprints/utils.py` already
  gates every protected route.
