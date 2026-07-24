from tests.conftest import register


class TestHealthCheck:
    def test_healthz_ok(self, client):
        resp = client.get("/healthz")
        assert resp.status_code == 200
        assert resp.get_json() == {"status": "ok"}


class TestRegistration:
    def test_register_success_logs_in_and_redirects(self, client):
        resp = register(client, "alice", "correcthorsebattery")
        assert resp.status_code == 302
        assert resp.headers["Location"].endswith("/topics")

    def test_register_rejects_short_password(self, client):
        resp = client.post(
            "/register",
            data={"username": "bob", "password": "short", "confirm_password": "short"},
        )
        assert resp.status_code == 400
        assert b"at least 8 characters" in resp.data

    def test_register_rejects_mismatched_passwords(self, client):
        resp = client.post(
            "/register",
            data={"username": "carol", "password": "correcthorsebattery",
                  "confirm_password": "differentpassword"},
        )
        assert resp.status_code == 400
        assert b"don&#39;t match" in resp.data or b"don't match" in resp.data

    def test_register_rejects_invalid_username_chars(self, client):
        resp = client.post(
            "/register",
            data={"username": "bad name!", "password": "correcthorsebattery",
                  "confirm_password": "correcthorsebattery"},
        )
        assert resp.status_code == 400

    def test_register_rejects_duplicate_username(self, client):
        register(client, "dave", "correcthorsebattery")
        client.post("/logout", data={})  # CSRF disabled in this fixture
        resp = client.post(
            "/register",
            data={"username": "dave", "password": "anotherpassword",
                  "confirm_password": "anotherpassword"},
        )
        assert resp.status_code == 400
        assert b"unavailable" in resp.data

    def test_password_is_hashed_not_stored_plaintext(self, app, client):
        register(client, "erin", "correcthorsebattery")
        with app.app_context():
            from database import get_connection
            with app.test_request_context():
                conn = get_connection()
                row = conn.execute("SELECT password_hash FROM users WHERE username='erin'").fetchone()
                assert row["password_hash"] != "correcthorsebattery"
                assert row["password_hash"].startswith(("scrypt:", "pbkdf2:"))


class TestLogin:
    def test_login_success(self, client):
        register(client, "frank", "correcthorsebattery")
        client.post("/logout", data={})
        resp = client.post("/login", data={"username": "frank", "password": "correcthorsebattery"})
        assert resp.status_code == 302
        assert resp.headers["Location"].endswith("/topics")

    def test_login_wrong_password_generic_error(self, client):
        register(client, "grace", "correcthorsebattery")
        client.post("/logout", data={})
        resp = client.post("/login", data={"username": "grace", "password": "wrongpassword"})
        assert resp.status_code == 401
        assert b"Incorrect username or password" in resp.data

    def test_login_nonexistent_user_same_generic_error(self, client):
        resp = client.post("/login", data={"username": "nobody_here", "password": "whatever123"})
        assert resp.status_code == 401
        assert b"Incorrect username or password" in resp.data

    def test_account_lockout_after_repeated_failures(self, client):
        register(client, "hank", "correcthorsebattery")
        client.post("/logout", data={})
        for _ in range(5):
            client.post("/login", data={"username": "hank", "password": "wrongpassword"})
        # 6th attempt, even with the correct password, should now be locked
        resp = client.post("/login", data={"username": "hank", "password": "correcthorsebattery"})
        assert resp.status_code == 429
        assert b"Too many failed attempts" in resp.data


class TestAccessControl:
    def test_topics_requires_login(self, client):
        resp = client.get("/topics")
        assert resp.status_code == 302
        assert resp.headers["Location"].endswith("/")

    def test_dashboard_requires_login(self, client):
        resp = client.get("/dashboard")
        assert resp.status_code == 302

    def test_quiz_start_requires_login(self, client):
        resp = client.post("/quiz/start", data={"topic_slug": "mixed", "count": "5"})
        assert resp.status_code == 302

    def test_api_me_summary_requires_login(self, client):
        resp = client.get("/api/me/summary")
        assert resp.status_code == 401

    def test_stale_session_redirects_to_login_instead_of_crashing(self, app, client):
        """Regression test: a session cookie can outlive the user row it
        points at (DB reset/reseed during dev, or account deletion). That
        used to reach quiz_start's INSERT and raise a raw
        sqlite3.IntegrityError (FOREIGN KEY constraint failed) instead of
        being handled. login_required must catch this before any query
        that assumes the user still exists."""
        with client.session_transaction() as sess:
            sess["user_id"] = 999999  # does not exist
            sess["username"] = "ghost"

        resp = client.get("/topics")
        assert resp.status_code == 302
        assert resp.headers["Location"].endswith("/login")

        # login_required clears the stale session as soon as it's detected,
        # so re-inject it to independently verify the fix also covers the
        # route that originally crashed (quiz_start's INSERT).
        with client.session_transaction() as sess:
            sess["user_id"] = 999999
            sess["username"] = "ghost"

        resp = client.post(
            "/quiz/start",
            data={"topic_slug": "sql-basics", "difficulty": "any", "count": "5"},
        )
        assert resp.status_code == 302
        assert resp.headers["Location"].endswith("/login")

        with client.session_transaction() as sess:
            assert "user_id" not in sess


class TestCSRFProtection:
    def test_post_without_csrf_token_is_rejected(self, csrf_client):
        resp = csrf_client.post(
            "/register",
            data={"username": "csrftest", "password": "correcthorsebattery",
                  "confirm_password": "correcthorsebattery"},
        )
        assert resp.status_code == 400  # Flask-WTF rejects missing/invalid token


class TestQuizFlow:
    def test_full_quiz_journey(self, client):
        register(client, "ivy", "correcthorsebattery")

        resp = client.post(
            "/quiz/start",
            data={"topic_slug": "sql-basics", "difficulty": "any", "count": "5"},
        )
        assert resp.status_code == 302

        resp = client.get("/quiz")
        assert resp.status_code == 200
        assert b"index-card" in resp.data

        import re
        question_ids = set(re.findall(rb'name="q(\d+)"', resp.data))
        assert len(question_ids) >= 5
        form_data = {f"q{qid.decode()}": "A" for qid in question_ids}

        resp = client.post("/quiz/submit", data=form_data)
        assert resp.status_code == 302
        assert "/results/" in resp.headers["Location"]

        resp = client.get(resp.headers["Location"])
        assert resp.status_code == 200

        resp = client.get("/dashboard")
        assert resp.status_code == 200
        assert b"attempts" in resp.data.lower() or b"Attempts" in resp.data

    def test_quiz_start_invalid_topic_redirects_gracefully(self, client):
        register(client, "jack", "correcthorsebattery")
        resp = client.post(
            "/quiz/start",
            data={"topic_slug": "not-a-real-topic", "difficulty": "any", "count": "5"},
        )
        assert resp.status_code == 404

    def test_quiz_shortfall_gives_all_available_and_flashes_a_message(self, client):
        """transactions/hard only has 1 question in the seed data — asking for
        8 should silently give back all 1 available, with a clear message,
        rather than erroring or hanging."""
        register(client, "kate", "correcthorsebattery")
        resp = client.post(
            "/quiz/start",
            data={"topic_slug": "transactions", "difficulty": "hard", "count": "8"},
        )
        assert resp.status_code == 302

        resp = client.get("/quiz", follow_redirects=True)
        assert resp.status_code == 200
        assert b"starting a 1-question quiz instead of 8" in resp.data

        import re
        question_ids = set(re.findall(rb'name="q(\d+)"', resp.data))
        assert len(question_ids) == 1

    def test_quiz_with_plenty_available_gets_full_count_no_warning(self, client):
        register(client, "liam", "correcthorsebattery")
        resp = client.post(
            "/quiz/start",
            data={"topic_slug": "sql-basics", "difficulty": "easy", "count": "5"},
        )
        assert resp.status_code == 302

        resp = client.get("/quiz", follow_redirects=True)
        assert b"starting a" not in resp.data

        import re
        question_ids = set(re.findall(rb'name="q(\d+)"', resp.data))
        assert len(question_ids) == 5
