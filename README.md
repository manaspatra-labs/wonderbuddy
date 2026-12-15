# WonderBuddy MVP

Age-adaptive learning companion for ages 6–16, implemented as a modular monolith aligned to **WonderBuddy PRD v2.0** and the updated AISEF architecture baseline.

## Included MVP scope

- Mandatory age-group selection: 4–5, 6–8, 9–12 and 13–16 (4–5 is adult-assisted).
- Configuration-driven subject/topic catalogue with age eligibility.
- Learning preferences and layered, versioned prompt composition.
- Subject/topic conversations with persisted messages and context.
- Typed application DTOs for chat and quiz use cases.
- Knowledge History: save, duplicate detection, browse/search, open and delete. Opening a record reads the database; it does not call the LLM.
- Age-adaptive multiple-choice quizzes, hints, explanations and persisted quiz attempts.
- English, Hindi and Kannada response-language preference, independent of subject.
- Learner-private custom subjects/topics with both Explore once (temporary) and Add to My Subjects (saved).
- Teach Me Back feedback within the existing learning session.
- Mistake Notebook with manual Practise again / mark-practised flow and simple next-practice dates.
- My Learning summary derived from recent quiz and mistake records; no analytics service or scheduler.
- Provider-neutral LLM port and Groq adapter.
- SQLAlchemy persistence; SQLite for local run and PostgreSQL/Supabase via `DATABASE_URL`.
- Lightweight safety checks and safe provider error handling.
- Unit tests for catalogue, safety and repository behaviours.

## Requirements

- Python 3.11 or newer
- A Groq API key for live AI chat and quiz generation. Catalogue, preferences, conversation browsing and saved local records can be tested without a key.

## Run on Windows (PowerShell)

```powershell
# 1. Extract ZIP and open the wonderbuddy folder in VS Code
cd wonderbuddy

# 2. Create and activate virtual environment
py -3.11 -m venv .venv
.\.venv\Scripts\Activate.ps1

# If PowerShell blocks activation, run this once for the current terminal:
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
.\.venv\Scripts\Activate.ps1

# 3. Install dependencies
python -m pip install --upgrade pip
pip install -r requirements.txt

# 4. Create local configuration
Copy-Item .env.example .env
# Edit .env and add your GROQ_API_KEY. Leave DATABASE_URL blank for local SQLite.

# 5. Start the app
streamlit run app.py
```

Open the local URL Streamlit prints (normally http://localhost:8501).

## Run on macOS / Linux

```bash
cd wonderbuddy
python3.11 -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
pip install -r requirements.txt
cp .env.example .env
# Edit .env and set GROQ_API_KEY
streamlit run app.py
```

## Update an existing local SQLite database

Back up your current `data/wonderbuddy.db` first. Activate the project virtual environment, then run:

```powershell
$env:PYTHONPATH = "$PWD\src"
python scripts/upgrade_local_sqlite.py
```

For a database already managed by Alembic at revision `0001_initial`, run `python -m alembic upgrade head`. If an older database was created only by SQLAlchemy `create_all` and has no Alembic revision history, use the SQLite helper above rather than blindly running the initial Alembic migration. For PostgreSQL, confirm the database revision state before applying migrations.

## Run tests

```bash
pytest
```

## Supabase PostgreSQL (optional hosted persistence)

1. Create a Supabase project and obtain its PostgreSQL connection string.
2. Use SQLAlchemy's psycopg URL form:
   `postgresql+psycopg://USER:PASSWORD@HOST:5432/postgres`
3. Set `DATABASE_URL` in `.env` locally or Streamlit Secrets when hosted.
4. Ensure the database network settings allow the app host to connect.
5. Restart the app. Apply the checked-in initial schema with `alembic upgrade head`. The app also calls SQLAlchemy `create_all` as a local first-run convenience; for a managed deployment, run migrations explicitly and keep schema changes under Alembic control.

For Streamlit Community Cloud, configure `GROQ_API_KEY`, `GROQ_MODEL` and `DATABASE_URL` under App → Settings → Secrets. Never commit `.env` or `.streamlit/secrets.toml`.

## Important implementation boundaries / known limitations

- This is a development MVP, not a production or real-child pilot release.
- Authentication, verified guardian authority, per-child identity, tenant isolation, parent/admin authorization and audited privileged actions are not implemented. The UI uses a fixed local demo owner (`local-demo`); do not expose this deployment to multiple families or store real children's records.
- The safety module is a small deterministic first-pass guardrail plus prompt instructions. It is not a complete child-safety moderation system or substitute for human review.
- Review Groq's current data handling, retention, training terms and processing region before sending any real child content.
- Review hosting/data residency, consent, retention, deletion, backup/restore and incident response before pilot.
- Age/topic eligibility and sample catalogue content are initial configuration examples. Have subject-matter reviewers approve actual age appropriateness.
- Quiz response parsing expects the JSON contract described in the adapter; malformed model output produces a retry message.
- Knowledge History is direct SQL retrieval, not RAG. No embeddings or vector database are present.
- `Base.metadata.create_all` supports quick local startup; Alembic is configured as a dependency but migration scripts need to be authored and reviewed before production schema evolution.

## Project layout

```text
wonderbuddy/
├── app.py
├── src/wonderbuddy/
│   ├── domain/                 # Models, age rules, exceptions
│   ├── application/            # Use cases, DTOs and prompt composition
│   │   └── dto/                # Typed chat/quiz request and response contracts
│   ├── ports/                  # Provider/repository contracts
│   ├── adapters/               # Groq and SQLAlchemy implementations
│   ├── safety/                 # Input/output checks
│   ├── config/                 # Settings and catalogue loader
│   └── bootstrap/              # Dependency wiring
├── ui/                         # Streamlit presentation layer
│   ├── app.py                  # UI composition root
│   ├── pages/                  # Home, chat, quiz, history and preferences pages
│   └── components/             # Shared header and UI helpers
├── data/catalogues/            # Editable subject/topic eligibility
├── migrations/                 # Alembic environment and initial schema revision
├── alembic.ini
├── tests/
├── .streamlit/secrets.toml.example
├── .env.example
├── requirements.txt
└── README.md
```


## UI configuration

See [CONFIGURATION_GUIDE.md](CONFIGURATION_GUIDE.md) to change age-group images, branding text, and theme colours through `config/wonderbuddy_ui.json` without editing Python.
