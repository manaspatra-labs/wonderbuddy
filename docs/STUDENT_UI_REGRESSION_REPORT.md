# WonderBuddy Student UI Regression Report

## Automated validation
- Full pytest suite: **33 tests passed**.
- Python syntax compilation: **81 first-party Python files passed**.
- Duplicate UI mirror check: passed; root `ui/` and active `src/wonderbuddy/ui/`
  Python implementations are synchronized.
- ZIP integrity: verified after packaging.

## Covered existing behavior
The full existing test suite covers repository operations, learning loop, quiz,
age-specific prompts, safety, subject selection, learning service and UI structure.

## Manual browser smoke test still required
The Streamlit browser app was not launched in this packaging environment. After
installation, verify these paths locally:
1. Welcome screen -> choose each of the four age groups.
2. Dashboard -> Subjects -> choose a subject -> Learn & Chat.
3. Create custom subject -> Explore once -> Start a new conversation.
4. Create custom subject -> Add to My Subjects -> reopen it.
5. Dashboard -> Quick Quiz -> generate -> answer -> save a mistake.
6. Dashboard -> My Learning -> review mistakes, knowledge history and conversations.
7. Dashboard -> Parent & Settings -> change preferences.
8. Repeat navigation between all destinations several times and verify no
   `StreamlitWidgetAlreadyInstantiatedError` occurs.
9. Check on phone widths around 360px, 390px and 430px.

No DB migration is required. Restore your own `.env` and local database after extraction.
