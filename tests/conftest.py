import os

import pytest

os.environ.setdefault("APP_ENV", "testing")

from app import create_app  # noqa: E402
from config import TestingConfig  # noqa: E402


def _make_config(db_path, csrf_enabled=False):
    class _TestConfig(TestingConfig):
        DB_PATH = db_path
        SECRET_KEY = "pytest-secret-key"
        WTF_CSRF_ENABLED = csrf_enabled
        RATELIMIT_ENABLED = False
    return _TestConfig


@pytest.fixture()
def app(tmp_path):
    db_path = tmp_path / "test.sqlite3"
    application = create_app(_make_config(db_path))
    yield application


@pytest.fixture()
def csrf_app(tmp_path):
    """A second app instance with CSRF actually enforced, for the one test
    that needs to verify protection is active."""
    db_path = tmp_path / "test_csrf.sqlite3"
    application = create_app(_make_config(db_path, csrf_enabled=True))
    yield application


@pytest.fixture()
def client(app):
    return app.test_client()


@pytest.fixture()
def csrf_client(csrf_app):
    return csrf_app.test_client()


def register(client, username="alice", password="correcthorsebattery"):
    return client.post(
        "/register",
        data={"username": username, "password": password, "confirm_password": password},
        follow_redirects=False,
    )
