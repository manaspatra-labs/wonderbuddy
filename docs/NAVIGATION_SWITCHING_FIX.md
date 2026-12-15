# WonderBuddy navigation switching fix

## Root cause
The main navigation and Explore sub-navigation used Streamlit widget keys separate from the app's destination state. On every rerun, the app copied the old destination state back into the widget key before rendering the widget. A click changed the widget value, but the next rerun immediately restored the previous value. The visible controls therefore appeared not to switch destinations.

## Changes
- Added `on_change` callbacks that commit user selections from `navigation_selection` to `active_page` and from `explore_selection` to `explore_section`.
- Removed unconditional widget-state synchronization at the start of each rerun.
- Kept programmatic navigation safe by updating both the application destination and its widget key before calling `st.rerun()`.
- Fixed Home shortcut cards to pass their intended Explore section (Subjects, Learn & Chat, or Quick Quiz) into navigation.
- Kept `src/wonderbuddy/ui/` and the root `ui/` compatibility copy synchronized.
- Corrected the literal escaped newline at the end of `requirements.txt`.

## Destinations checked
Main navigation: Home, Explore & Learn, My Learning, Parent & Settings.

Explore navigation: Subjects, Learn & Chat, Quick Quiz.

My Learning contains My Learning, Knowledge History, and Conversations tabs.

## Verification
- `python -m pytest -q`: **36 passed**.
- UI source mirror consistency: checked by the test suite.
- `requirements.txt`: 10 valid requirement lines; no literal `\\n` suffix.
- Streamlit browser/AppTest interaction tests were not run in this build environment because Streamlit is not installed here. Run the manual smoke test below in the user's environment after installing requirements.

## Manual smoke test
1. Start with `python -m pip install -r requirements.txt` and `streamlit run app.py`.
2. Choose an age group.
3. Click each main navigation item in turn and confirm its page content changes.
4. Open Explore & Learn and click Subjects, Learn & Chat, and Quick Quiz in turn.
5. Return Home and test each shortcut card; confirm it opens the intended page and, for Explore shortcuts, the intended sub-section.
6. Open each My Learning tab and confirm its corresponding content appears.
