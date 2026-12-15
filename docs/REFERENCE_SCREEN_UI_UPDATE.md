# WonderBuddy student UI refresh

## Design direction

The supplied mobile-screen reference is used as the visual and navigation guide: a clear brand header, age-aware welcome, prominent learning entry points, subject discovery cards, and simple top-level destinations. The implementation deliberately maps those patterns to features that exist in the current WonderBuddy backend; it does not add non-functional video, achievement, or learning-path placeholders.

## Files changed

- `src/wonderbuddy/ui/app.py`: reorganized the Streamlit composition root, added first-run age selection flow, consolidated session initialization, retained all existing destinations, and made age changes clear age-specific in-progress state.
- `src/wonderbuddy/ui/pages/home.py`: replaced the plain landing page with an age-aware dashboard, age-selection cards, student portraits, direct access to existing features, and catalogue subject cards.
- `src/wonderbuddy/ui/components/header.py`: refined the brand header, card surfaces, typography, touch targets, and responsive layout styling.
- `src/wonderbuddy/ui/assets/age_4_5.jpg`: portrait crop from the user-provided reference image for the 4–5 age option.
- `src/wonderbuddy/ui/assets/age_6_8.jpg`: portrait crop from the user-provided reference image for the 6–8 age option.
- `src/wonderbuddy/ui/assets/age_9_12.jpg`: portrait crop from the user-provided reference image for the 9–12 age option.
- `src/wonderbuddy/ui/assets/age_13_16.jpg`: portrait crop from the user-provided reference image for the 13–16 age option.
- `ui/`: synchronized legacy UI mirror retained because the uploaded repository and its regression tests include this tree. The app entry point continues to import `src/wonderbuddy/ui` through the `src` package.
- `tests/unit/test_mobile_ui.py`: updated structural checks for the new navigation, age-picker, student portrait assets, and dashboard flow.

## Navigation and feature mapping

- Home: age-aware welcome, quick entry points, and catalogue subject discovery.
- Explore & Learn: existing Learn & Chat and Quick Quiz tabs.
- My Learning: existing My Learning, Knowledge History, and Conversations tabs.
- Parent & Settings: existing preferences and language controls.

The reference image shows some features (learning videos, achievements, skill builder, and a personalized learning path) that are not implemented in the uploaded application. They are intentionally not shown as active controls, to avoid misleading students with non-working features.

## Student portraits

Portraits are local image assets cropped from the reference image provided in this conversation. They are bundled with the application and do not require a network connection or external image service. They are illustrative design assets, not verified photographs of real WonderBuddy learners.

## Installation

1. Back up the current project folder.
2. Extract this ZIP and replace/merge the project files.
3. Restore the existing `.env` file and local database from your backup; neither is included in this release.
4. Activate the project's virtual environment and run `python -m pytest -q`.
5. Start with `streamlit run app.py`.

No schema or database migration is introduced by this UI update.

## Validation

- Automated tests: 33 passed.
- Python source syntax: compile check passed.
- Streamlit browser rendering: not executed in this build environment. Please test on Android Chrome and iOS Safari at 360px, 390px, and 430px widths.
