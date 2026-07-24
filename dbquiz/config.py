import os
from pathlib import Path


class Config:
    BASE_DIR = Path(__file__).resolve().parent
    SECRET_KEY = os.environ.get("SECRET_KEY", "dbquiz-dev-secret-key-change-in-production")
    DB_PATH = Path(os.environ.get("DBQUIZ_DB_PATH", BASE_DIR / "dbquiz.sqlite3"))
    SCHEMA_PATH = BASE_DIR / "schema.sql"

    # Quiz generation limits
    MIN_QUIZ_QUESTIONS = 3
    MAX_QUIZ_QUESTIONS = 20
    VALID_DIFFICULTIES = ("easy", "medium", "hard")
