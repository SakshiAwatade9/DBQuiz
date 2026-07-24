import logging
import os
import sys

from flask import Flask, jsonify
from flask_limiter import Limiter
from flask_limiter.util import get_remote_address
from flask_wtf import CSRFProtect

from config import Config, get_config
from database import close_connection, init_db

csrf = CSRFProtect()
limiter = Limiter(key_func=get_remote_address, default_limits=["200 per minute"])


def create_app(config_class=None):
    config_class = config_class or get_config()

    app = Flask(__name__)
    app.config.from_object(config_class)

    _validate_config(app)
    _configure_logging(app)

    if os.environ.get("BEHIND_PROXY", "false").lower() == "true":
        # Trust one hop of X-Forwarded-* headers from a reverse proxy
        # (nginx, Vercel, Render, Railway, etc.) so request.is_secure,
        # request.remote_addr, and generated URLs are correct.
        from werkzeug.middleware.proxy_fix import ProxyFix
        app.wsgi_app = ProxyFix(app.wsgi_app, x_for=1, x_proto=1, x_host=1)

    csrf.init_app(app)
    limiter.init_app(app)

    with app.app_context():
        init_db(app)

    app.teardown_appcontext(close_connection)

    from blueprints.auth import bp as auth_bp
    from blueprints.catalog import bp as catalog_bp
    from blueprints.quiz import bp as quiz_bp
    from blueprints.dashboard import bp as dashboard_bp
    from blueprints.api import bp as api_bp

    app.register_blueprint(auth_bp)
    app.register_blueprint(catalog_bp)
    app.register_blueprint(quiz_bp)
    app.register_blueprint(dashboard_bp)
    app.register_blueprint(api_bp)

    # Tighter rate limits on the auth endpoints specifically — these are
    # the ones worth throttling hardest against brute-force/credential
    # stuffing attempts.
    limiter.limit("10 per minute")(auth_bp)

    @app.route("/healthz")
    def healthz():
        """Liveness/readiness check for load balancers and uptime monitors.
        Deliberately excluded from rate limiting and CSRF."""
        return jsonify({"status": "ok"})
    limiter.exempt(healthz)

    @app.errorhandler(404)
    def not_found(e):
        from flask import render_template
        return render_template("404.html"), 404

    @app.errorhandler(429)
    def rate_limited(e):
        from flask import render_template
        return render_template("429.html"), 429

    @app.errorhandler(500)
    def server_error(e):
        from flask import render_template
        app.logger.exception("Unhandled server error")
        return render_template("500.html"), 500

    @app.after_request
    def set_security_headers(response):
        response.headers["X-Content-Type-Options"] = "nosniff"
        response.headers["X-Frame-Options"] = "DENY"
        response.headers["Referrer-Policy"] = "same-origin"
        response.headers["Content-Security-Policy"] = (
            "default-src 'self'; "
            "style-src 'self' https://fonts.googleapis.com 'unsafe-inline'; "
            "font-src 'self' https://fonts.gstatic.com; "
            "img-src 'self' data:; "
            "script-src 'self'; "
            "frame-ancestors 'none'"
        )
        if app.config.get("SESSION_COOKIE_SECURE"):
            response.headers["Strict-Transport-Security"] = "max-age=31536000; includeSubDomains"
        return response

    return app


_INSECURE_DEFAULT_SECRET = "dbquiz-dev-secret-key-change-in-production"


def _validate_config(app):
    """Fail fast at startup instead of silently running insecurely in production."""
    if os.environ.get("APP_ENV", "development").lower() == "production":
        if not os.environ.get("SECRET_KEY") or app.config["SECRET_KEY"] == _INSECURE_DEFAULT_SECRET:
            print(
                "FATAL: SECRET_KEY is not set. Export a real SECRET_KEY before "
                "running with APP_ENV=production.",
                file=sys.stderr,
            )
            sys.exit(1)


def _configure_logging(app):
    level = logging.DEBUG if app.config.get("DEBUG") else logging.INFO
    handler = logging.StreamHandler(sys.stdout)
    handler.setFormatter(logging.Formatter(
        "[%(asctime)s] %(levelname)s in %(module)s: %(message)s"
    ))
    app.logger.handlers = [handler]
    app.logger.setLevel(level)


app = create_app()

if __name__ == "__main__":
    app.run(debug=app.config.get("DEBUG", False), host="0.0.0.0", port=int(os.environ.get("PORT", 5000)))
