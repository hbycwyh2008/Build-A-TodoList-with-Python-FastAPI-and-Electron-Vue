import os
from urllib.parse import quote_plus


def database_url() -> str:
    if os.environ.get("USE_SQLITE", "").lower() in ("1", "true", "yes"):
        return "sqlite://db.sqlite3"

    explicit = os.environ.get("DATABASE_URL")
    if explicit:
        return explicit

    user = os.environ.get("POSTGRES_USER", "postgres")
    password = os.environ.get("POSTGRES_PASSWORD", "250530")
    host = os.environ.get("POSTGRES_HOST", "localhost")
    port = os.environ.get("POSTGRES_PORT", "5433")
    db = os.environ.get("POSTGRES_DB", "fastTodo")
    safe = quote_plus(password)
    return f"postgres://{user}:{safe}@{host}:{port}/{db}"
