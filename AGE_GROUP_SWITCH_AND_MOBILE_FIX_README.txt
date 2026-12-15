WonderBuddy - Age Group Switching & Mobile Selection Fix

What this patch changes
- Adds a "Change age group" control beside the active learning profile.
- Returns the learner to the age-selection screen and clears age-specific in-progress chat/quiz context.
- Resets the Explore destination and clears temporary subject-selection state so the next age starts cleanly.
- Improves phone tap targets with touch-action, larger minimum button heights, and full-width age-card buttons.
- Keeps src/wonderbuddy/ui and root ui mirrors synchronized.
- Includes the current age-group image assets already present in the preceding photo replacement patch.

Files are supplied as overlay paths. Extract this ZIP into the WonderBuddy project root and allow overwrite.
Do not replace .env or your data/database files.

After extraction, run from the project root:
  python -m pip install -r requirements.txt
  python -m pytest -q
  streamlit run app.py

Manual checks
1. Select each age group and verify the Home screen opens.
2. Use "Change age group" from Home, Explore & Learn, My Learning, and Parent & Settings.
3. Select a different age group and verify the profile chip updates.
4. Repeat on a phone: tap each age card's Continue button, then change age group.
5. Test both portrait and landscape orientations and a narrow phone viewport.

Automated tests: 38 passed in the patch build environment.
Browser/device testing was not available in the build environment; complete the manual phone checks above on the target device.
