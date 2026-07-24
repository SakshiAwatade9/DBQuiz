import multiprocessing
import os

bind = f"0.0.0.0:{os.environ.get('PORT', 8000)}"

# SQLite + WAL mode handles a modest number of concurrent processes fine,
# but this app was not built for high write concurrency. Keep worker count
# low and lean on threads within each worker instead of scaling workers up.
# If you outgrow this, migrate to Postgres (see README) before adding workers.
workers = int(os.environ.get("GUNICORN_WORKERS", min(2, multiprocessing.cpu_count())))
threads = int(os.environ.get("GUNICORN_THREADS", 4))
worker_class = "gthread"

timeout = 30
graceful_timeout = 30
keepalive = 5

accesslog = "-"   # stdout — let the platform's log collector handle it
errorlog = "-"
loglevel = os.environ.get("GUNICORN_LOG_LEVEL", "info")

# Restart workers periodically to guard against slow memory growth
max_requests = 1000
max_requests_jitter = 100
