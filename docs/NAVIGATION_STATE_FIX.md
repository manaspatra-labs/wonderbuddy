# WonderBuddy Navigation State Fix

## What this fixes
Streamlit widgets own their `key` values. Previously, the main navigation radio used
`active_page`, while Home page buttons also assigned to `st.session_state.active_page`.
That caused `StreamlitWidgetAlreadyInstantiatedError` when navigating from Home.

The fix separates the two responsibilities:
- `navigation_selection` is the key owned by the Streamlit radio widget.
- `active_page` remains application state and can be updated by page actions.
- Before the radio is created, the widget key is synchronized from `active_page`.
- After rendering, the selected radio value is copied back to `active_page`.

Both the active `src/wonderbuddy/ui/` package and its mirrored `ui/` files are kept
identical, matching the repository's current structure.

## Install
1. Stop Streamlit.
2. Extract this patch ZIP into your WonderBuddy project root and allow overwrite.
3. Run from PowerShell:

```powershell
$env:PYTHONPATH = "$PWD\src"
python -m pytest -q
streamlit run app.py
```

No database migration or `.env` change is required.

## Files
- `src/wonderbuddy/ui/app.py`
- `src/wonderbuddy/ui/pages/home.py` (included unchanged; documents the caller path)
- `ui/app.py` (kept in sync with active package)
- `tests/unit/test_mobile_ui.py`
