
import os
from urllib.parse import urlparse, parse_qs, unquote

DATABASE_URL = os.environ.get("DATABASE_URL")

if DATABASE_URL:
    parsed = urlparse(DATABASE_URL)
    DB_CONFIG = {
        "host": parsed.hostname,
        "port": parsed.port or 5432,
        "dbname": unquote(parsed.path.lstrip("/")),
        "user": unquote(parsed.username or ""),
        "password": unquote(parsed.password or ""),
    }

    if parsed.query:
        DB_CONFIG["sslmode"] = parse_qs(parsed.query).get(
            "sslmode", ["require"]
        )[0]
else:
    # Local development only
    DB_CONFIG = {
        "host": "localhost",
        "port": 5432,
        "dbname": "health_coverage",
        "user": "postgres",
        "password": os.environ.get("LOCAL_DB_PASSWORD", ""),
    }
