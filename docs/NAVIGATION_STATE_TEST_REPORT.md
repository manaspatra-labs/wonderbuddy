# Navigation State Fix — Validation Report

## Root cause
The Streamlit main-navigation radio used `key="active_page"`. Home page buttons
also wrote to `st.session_state.active_page`. Once the radio was instantiated,
Streamlit prohibited subsequent writes to that widget-owned key.

## Resolution
The radio now owns `navigation_selection`. `active_page` is independent application
state. The two values are synchronized before widget creation and after selection.
Programmatic navigation from Home can therefore update `active_page`; the next rerun
applies it to `navigation_selection` before the radio is instantiated.

## Scope checked
- Searched all first-party Python files for `active_page`.
- Updated both the active `src/wonderbuddy/ui/app.py` and the mirrored `ui/app.py`.
- Updated mobile UI regression tests to assert the separate widget key.
- Confirmed no main-navigation radio still uses `active_page`.

## Automated tests
Command: `python -m pytest -q`
Result: **all tests passed** (the complete repository suite).

The Streamlit browser UI was not launched in this environment. Please smoke-test:
1. Select an age group.
2. From Home, click Explore & Learn.
3. Return Home and click an individual subject's Explore action.
4. Use the main navigation radio to visit My Learning and Parent & Settings.
5. Return Home and repeat navigation several times.

No database migration is required.
