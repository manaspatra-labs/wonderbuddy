# WonderBuddy Student UI Redesign and Navigation Flow

## Why the previous UI remained visible
The earlier navigation test patch changed tests only; it did not contain the redesigned
student screens. Applying that small patch could not replace the older dashboard.
This release is a complete replacement project based on the latest uploaded ZIP.

## New screen flow
1. Welcome / age selection: four illustrated age cards for 4–5, 6–8, 9–12 and 13–16.
2. Student dashboard: clear feature cards for Subjects, Quick Quiz, My Learning,
   Ask WonderBuddy, Knowledge History and Preferences.
3. Explore & Learn: a section selector for Subjects, Learn & Chat and Quick Quiz.
4. Subject selection: age-filtered catalogue cards. Selecting a subject preselects its
   first eligible topic and routes directly to Learn & Chat.
5. Learn & Chat: delegates to the existing conversation service/page, preserving
   custom subject, Explore once, Add to My Subjects, conversation and Teach Me Back.
6. Quick Quiz: delegates to the existing quiz service/page.
7. My Learning: existing mistake notebook, knowledge history and conversation history.
8. Parent & Settings: existing preferences page.

## Navigation state safety
- `active_page` is application-owned state and may be changed by dashboard actions.
- `navigation_selection` is exclusively owned by the main Streamlit radio widget.
- The application synchronizes the radio key before the widget is created.
- `explore_section` is application-owned section intent.
- `explore_selection` is exclusively owned by the Explore section radio.
- This avoids writing to a Streamlit widget key after the widget is instantiated.

## Student portraits
Four local WebP crops were created from the supplied WonderBuddy screen reference and
bundled under `src/wonderbuddy/ui/assets/`. They are illustrative assets, not actual
WonderBuddy users. The app resolves them relative to the Python module path, not the
current working directory.

## Updated files
- `src/wonderbuddy/ui/app.py`: age cards, dashboard routing shell, subject cards,
  separate widget/application state keys and Explore sub-navigation.
- `src/wonderbuddy/ui/pages/home.py`: professional feature-card dashboard and
  centralized navigation helper.
- `src/wonderbuddy/ui/components/header.py`: styling for welcome, profile, dashboard,
  card surfaces and mobile breakpoints.
- `src/wonderbuddy/ui/assets/student_age_1.webp` through `student_age_4.webp`:
  local age-selection portrait assets.
- Root `ui/` mirror: synchronized to the active `src/wonderbuddy/ui/` implementation.
- `tests/unit/test_mobile_ui.py`: updated assertions for the actual UI/state contract.

Existing chat, quiz, learning-history, preferences, repository and service modules are
retained. No database schema or migrations were changed.
