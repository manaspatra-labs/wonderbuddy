# WonderBuddy Navigation State Fix

## Fix
The mobile navigation `st.radio` uses `key="active_page"`, which means Streamlit
updates `st.session_state.active_page` automatically. The previous implementation
then assigned the selected value to the same key after the widget was instantiated,
triggering `StreamlitWidgetAlreadyInstantiatedError`. The redundant assignment has
been removed from both the active `src/wonderbuddy/ui/app.py` file and its mirrored
`ui/app.py` copy. The selected page is still returned directly from `st.radio`.

## Install
1. Stop Streamlit.
2. Extract the ZIP into the WonderBuddy project root and merge/overwrite the files.
3. Run: `python -m pytest -q`
4. Restart: `streamlit run app.py`

No database migration or `.env` change is required.
