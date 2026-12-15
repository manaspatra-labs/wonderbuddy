# WonderBuddy Langfuse instrumentation patch

This overlay is based on the supplied WonderBuddy source tree. It changes only the
`src/wonderbuddy` implementation and dependency/configuration files. It does not
contain `.env`, database files, backups, `.git`, or `.venv`.

## Before applying

1. Stop Streamlit.
2. Make a Git commit or copy the project folder as a backup.
3. Rotate every credential that was included in the uploaded ZIP (Groq and Langfuse).
4. Extract this ZIP into the WonderBuddy project root and allow the listed files to be
   overwritten. Do not extract it into `src/` itself; the ZIP already contains paths
   relative to the project root.

## What changes

- Adds `src/wonderbuddy/observability.py`:
  - Optional Langfuse client initialized from Pydantic settings.
  - Operation spans and nested generation spans.
  - Fail-open behavior if Langfuse is not configured.
  - Does not capture learner prompts, model responses, owner IDs, or conversation IDs.
- Adds root operation traces for chat, quiz generation, Teach Me Back, knowledge
  save/search/open/delete, conversation creation, quiz attempt save, and mistake
  notebook operations.
- Adds a nested Groq generation observation for each Groq completion.
- Records Groq-reported prompt/completion/total tokens, cached-input token count,
  model ID, request duration (Langfuse generation duration), and an estimated USD cost.
- Leaves Streamlit UI behavior and the existing LLM port contract unchanged.
- Knowledge History search is traced as a database operation and does not create a
  Groq generation.
- Adds a small unit test for disabled/fail-open observability behavior.

## Configuration

Your existing `.env` already contains the Langfuse variable names. Do not paste its
contents into chat or commit it. After rotating keys, confirm it has:

    LANGFUSE_PUBLIC_KEY=...
    LANGFUSE_SECRET_KEY=...
    LANGFUSE_BASE_URL=https://jp.cloud.langfuse.com

For the currently configured `openai/gpt-oss-20b` Groq model, add/update these
configuration values in `.env`:

    GROQ_INPUT_USD_PER_1M_TOKENS=0.17
    GROQ_CACHED_INPUT_USD_PER_1M_TOKENS=0.09
    GROQ_OUTPUT_USD_PER_1M_TOKENS=0.36

These are USD per 1 million tokens, based on Groq's model-specific pricing page
checked 2026-12-14. They are configurable because model pricing can change. If you
change `GROQ_MODEL`, verify that model's current Groq pricing and update all three
values. Costs are estimates; Groq usage counts are provider-reported.

The same settings are documented in `.env.example`. The application reads `.env`
through Pydantic Settings. `Observability` bridges those loaded values into
`os.environ` because the Langfuse SDK reads environment variables.

## Install / test

Run these from the project root in the existing activated `.venv`:

    python -m pip install -r requirements.txt
    python -m pytest -q

Check settings without revealing credentials:

    python -c "import sys; sys.path.insert(0, 'src'); from wonderbuddy.config.settings import get_settings; s=get_settings(); print('Langfuse public key present:', bool(s.langfuse_public_key)); print('Langfuse secret key present:', bool(s.langfuse_secret_key)); print('Langfuse endpoint:', s.langfuse_base_url); print('Groq model:', s.groq_model)"

Start the app:

    streamlit run app.py

## Functional test sequence

1. In Explore & Learn, start a new conversation and send a short test question.
2. In Langfuse > Tracing > Traces, find `wonderbuddy.chat.reply`.
   It should contain a child generation named `groq.chat.completions.create`.
3. Generate a quiz. Find `wonderbuddy.quiz.create` with a child Groq generation.
4. Use Teach Me Back. Find `wonderbuddy.learning.teach_back` with a child Groq generation.
5. Open Knowledge History and search saved records. Find `wonderbuddy.knowledge.search`.
   It should have no Groq generation child (database retrieval only).
6. Save an answer or quiz attempt and inspect the corresponding operation trace.

The trace names and metadata are operational only. No learner text or generated answer is
sent to Langfuse by this patch. Local radio-button selections, hint display, and quiz
scoring are Streamlit-local interactions; they do not invoke an application service or
Groq API, so they are not represented as separate backend traces.

## Current scope / next phase

This patch captures application operation duration and Groq generation duration, tokens,
and estimated cost. It does not yet collect Windows CPU/RAM/disk, SQLite file size,
resource saturation, or Streamlit process uptime. Those should be added as a separate
local resource-monitoring layer after validating these first traces.
