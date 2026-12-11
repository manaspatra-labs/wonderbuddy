# Database migrations

WonderBuddy uses Alembic with SQLAlchemy metadata. The initial schema revision is `versions/0001_initial_schema.py`.

From the project root, after installing `requirements.txt`:

```powershell
alembic upgrade head
alembic current
```

Set `DATABASE_URL` in `.env` before running migrations. Leave it blank to use the local SQLite database in `data/wonderbuddy.db`. For Supabase use a SQLAlchemy URL such as `postgresql+psycopg://USER:PASSWORD@HOST:5432/postgres`.

For a future schema change, create a revision with `alembic revision --autogenerate -m "describe change"`, inspect the generated file, then apply it with `alembic upgrade head`. Review generated SQL and test upgrades/downgrades before production use.
