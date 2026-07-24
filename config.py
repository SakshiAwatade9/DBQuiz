import os
from pathlib import Path


class Config:
    """Shared defaults. Never used directly — pick DevelopmentConfig or
    ProductionConfig via APP_ENV, see get_config() below."""
    BASE_DIR = Path(__file__).resolve().parent
    SCHEMA_PATH = BASE_DIR / "schema.sql"
    DB_PATH = Path(os.environ.get("DBQUIZ_DB_PATH", BASE_DIR / "dbquiz.sqlite3"))

    SECRET_KEY = os.environ.get("SECRET_KEY", "dbquiz-dev-secret-key-change-in-production")

    # Rate limiting storage — defaults to in-process memory, which is fine
    # for a single worker. Point at Redis for multi-worker production use.
    RATELIMIT_STORAGE_URI = os.environ.get("RATELIMIT_STORAGE_URI", "memory://")


    # Quiz generation limits
    MIN_QUIZ_QUESTIONS = 3
    MAX_QUIZ_QUESTIONS = 20
    VALID_DIFFICULTIES = ("easy", "medium", "hard")

    # Session / cookie behavior
    SESSION_COOKIE_HTTPONLY = True
    SESSION_COOKIE_SAMESITE = "Lax"
    PERMANENT_SESSION_LIFETIME = 60 * 60 * 24 * 30  # 30 days

    DEBUG = False
    TESTING = False


class DevelopmentConfig(Config):
    DEBUG = True
    SESSION_COOKIE_SECURE = False  # allow plain http on localhost


class ProductionConfig(Config):
    DEBUG = False
    SESSION_COOKIE_SECURE = True  # cookies only sent over HTTPS


class TestingConfig(Config):
    TESTING = True
    DB_PATH = Path(os.environ.get("DBQUIZ_DB_PATH", ":memory:"))


def get_config():
    """Select config class from APP_ENV (development | production | testing)."""
    env = os.environ.get("APP_ENV", "development").lower()
    return {
        "development": DevelopmentConfig,
        "production": ProductionConfig,
        "testing": TestingConfig,
    }.get(env, DevelopmentConfig)
