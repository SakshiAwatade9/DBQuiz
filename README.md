# DBQuiz — a SQL & DBMS learning platform with no API keys

A self-contained learning tool covering the SQL query language and the DBMS
theory behind it, as two clearly separated tracks. There is no call out to
any AI service anywhere in this codebase — the "tutor" is a hand-written
knowledge base, and every stat on the dashboard is plain SQL aggregation
over your own quiz history.

## What's in it

- **13 topics, 104 questions, 78 concept cards** across two tracks: **SQL**
  (the query language) and **DBMS** (systems theory — architecture,
  indexing, concurrency, recovery).
- **Real authentication** — password-based accounts with hashing, account
  lockout after repeated failed logins, and CSRF-protected forms throughout.
- **A rule-based tutor** — every question links to an authored concept card;
  wrong answers immediately surface a hint plus the relevant explanation.
- **A SQL-driven dashboard** — SQL views compute your accuracy per topic,
  overall, and split by SQL vs. DBMS track.
- **A test suite** (pytest, 18 tests) covering auth, access control, CSRF,
  and the full quiz journey, run automatically in CI on every push.

## Security

- **Passwords** are hashed with Werkzeug's `generate_password_hash`
  (scrypt), never stored or logged in plaintext.
- **Account lockout**: 5 failed login attempts locks the account for 15
  minutes.
- **Generic auth errors** — login never reveals whether a username exists,
  and a dummy hash is computed on unknown usernames so response time doesn't
  leak that information either.
- **CSRF protection** on every state-changing request via Flask-WTF.
- **Rate limiting** via Flask-Limiter — 10 requests/minute on all auth
  routes, 200/minute globally by default.
- **Security headers** on every response: `X-Content-Type-Options`,
  `X-Frame-Options`, `Referrer-Policy`, a `Content-Security-Policy`, and
  `Strict-Transport-Security` when served over HTTPS.
- **Session cookies** are `HttpOnly`, `SameSite=Lax`, and `Secure` in
  production (HTTPS-only).
- **Fail-fast config validation** — the app refuses to start in production
  (`APP_ENV=production`) without a real `SECRET_KEY` set.
- **SQL injection**: every query in the codebase uses parameterized `?`
  placeholders — no string-built SQL anywhere.
- **`SECRET_KEY` and all secrets** are read from environment variables only,
  never hardcoded or committed (`.env` is gitignored; see `.env.example`).

## Architecture

Application factory + blueprints, the way a small production Flask service
is usually structured:

```
dbquiz/
├── app.py                Application factory: config validation, CSRF,
│                            rate limiting, security headers, error handlers
├── wsgi.py                 Production entry point for gunicorn
├── gunicorn_conf.py          Gunicorn worker/thread/logging config
├── Procfile                    For Heroku/Railway-style platforms
├── config.py                     Dev/Production/Testing config classes
├── database.py                     Request-scoped connections (flask.g, WAL mode)
├── schema.sql                        Tables, indexes, views — the DBMS design
├── seed_data.py                        13 topics' worth of theory + questions
├── blueprints/
│   ├── auth.py                          Registration, login, logout (hashed passwords)
│   ├── catalog.py                         Topic listing (by track) + theory pages
│   ├── quiz.py                              Quiz generation, grading, results
│   ├── dashboard.py                           SQL-aggregated progress view
│   ├── api.py                                   Read-only JSON API
│   └── utils.py                                   Shared login_required decorator
├── tests/                     pytest suite (auth, access control, CSRF, quiz flow)
├── .github/workflows/           CI: runs tests on every push/PR
├── templates/                Jinja2 HTML
├── static/css/style.css        Design system
├── requirements.txt             Production dependencies
├── requirements-dev.txt           + pytest, for local development
└── .env.example                     Environment variable template
```

## Running it locally

```bash
pip install -r requirements-dev.txt
python app.py
```

Open **http://localhost:5000**. The database (`dbquiz.sqlite3`) and all
tables/theory/questions are created automatically on first run.

Run the tests:

```bash
pytest tests/ -v
```

## Running it in production

```bash
cp .env.example .env
# edit .env: set SECRET_KEY (generate with the command below), APP_ENV=production
python3 -c "import secrets; print(secrets.token_hex(32))"

pip install -r requirements.txt
gunicorn -c gunicorn_conf.py wsgi:app
```

Or on a Heroku/Railway-style platform, the included `Procfile` is picked up
automatically — just set the environment variables from `.env.example` in
the platform's dashboard.

**Required in production:**
- `APP_ENV=production`
- `SECRET_KEY` — the app will refuse to start without one (see validation above)

**Recommended in production:**
- `BEHIND_PROXY=true` if running behind nginx/a load balancer, so HTTPS
  detection and client IPs are read correctly from `X-Forwarded-*` headers
- `RATELIMIT_STORAGE_URI=redis://...` if running more than one gunicorn
  worker — the default in-memory rate limit storage is per-process, so with
  multiple workers each one tracks its own separate counters
- `DBQUIZ_DB_PATH` pointed at a persistent volume — most PaaS platforms wipe
  the local filesystem on redeploy, which would silently reset all user data

### A note on SQLite in production

This app uses SQLite in WAL (Write-Ahead Logging) mode, which handles a
modest number of concurrent readers and one writer well — fine for a small
number of simultaneous users. It was not built for high write concurrency.
`gunicorn_conf.py` deliberately keeps worker count low (2) and leans on
threads instead. If you outgrow this, the cleanest path is swapping SQLite
for Postgres: the schema and queries in `schema.sql` / the blueprints are
close to standard SQL already, and the only file that needs real surgery is
`database.py`'s connection logic.

## Data model

- `users` — username, hashed password, failed-login tracking (no plaintext
  passwords, ever)
- `topics` — the 13 topics, tagged `category = 'sql' | 'dbms'`, with a
  `theory_intro` overview plus a short card description
- `concepts` — the tutor's knowledge base, one row per explainable idea
- `questions` — the question bank, each linked to a topic, a concept, and a difficulty
- `quiz_attempts` / `attempt_answers` — quiz history

Indexes cover every column the app actually filters or joins on
(`category`, `topic_id`, `difficulty`, `user_id`, `attempt_id`,
`question_id`) — see `schema.sql`.

## JSON API

| Route | Auth required | Description |
|---|---|---|
| `GET /healthz` | No | Liveness check for load balancers/uptime monitors |
| `GET /api/topics` | No | All topics (with category) and question/concept counts |
| `GET /api/topics/<slug>/concepts` | No | A topic's tutor explanations |
| `GET /api/me/summary` | Yes | The logged-in user's overall stats |
| `GET /api/me/topic-performance` | Yes | The logged-in user's per-topic accuracy |
| `GET /api/me/category-performance` | Yes | The logged-in user's SQL vs. DBMS accuracy |

## Extending it

- Add more questions/theory in `seed_data.py`, then reseed:
  ```bash
  python3 -c "
  from app import create_app
  from database import init_db
  app = create_app()
  with app.app_context():
      init_db(app, force=True)
  "
  ```
- Swap SQLite for Postgres/MySQL by changing the connection logic in
  `database.py` — see the note above.
- Add OAuth/SSO in `blueprints/auth.py` — the session-based
  `login_required` decorator in `blueprints/utils.py` already gates every
  protected route, so swapping the login mechanism underneath it doesn't
  require touching the other blueprints.
- Known follow-ups not yet implemented: email verification, password reset
  flow, and moving the Content-Security-Policy off `unsafe-inline` for
  styles (currently needed for the inline progress-bar widths).
