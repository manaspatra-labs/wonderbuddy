"""Idempotently add PRD v2.0 tables/column to an existing local SQLite MVP DB.
Run with: python scripts/upgrade_local_sqlite.py
Back up data/wonderbuddy.db before running. This helper is for local SQLite only.
"""
from pathlib import Path
from sqlalchemy import inspect, text
from wonderbuddy.adapters.persistence.database import build_engine, Base
from wonderbuddy.adapters.persistence import models  # noqa: F401
from wonderbuddy.config.settings import get_settings

settings = get_settings()
engine = build_engine(settings.resolved_database_url)
if not settings.resolved_database_url.startswith("sqlite"):
    raise SystemExit("This helper is for SQLite only. Use Alembic for PostgreSQL.")
with engine.begin() as conn:
    inspector = inspect(conn)
    tables = set(inspector.get_table_names())
    if "user_preferences" in tables:
        columns = {c["name"] for c in inspector.get_columns("user_preferences")}
        if "response_language" not in columns:
            conn.execute(text("ALTER TABLE user_preferences ADD COLUMN response_language VARCHAR(20) NOT NULL DEFAULT 'English'"))
    if "saved_knowledge" in tables:
        columns = {c["name"] for c in inspector.get_columns("saved_knowledge")}
        if "response_language" not in columns:
            conn.execute(text("ALTER TABLE saved_knowledge ADD COLUMN response_language VARCHAR(20) NOT NULL DEFAULT 'English'"))
Base.metadata.create_all(engine)
print("Local SQLite schema updated. Existing records were preserved.")
