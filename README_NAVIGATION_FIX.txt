WONDERBUDDY - NAVIGATION SWITCHING FIX

This is a complete project ZIP based on the supplied WonderBuddy student UI code, with the navigation switching issue fixed.

INSTALL
1. Back up your current WonderBuddy project folder and database.
2. Extract this ZIP into a new folder (recommended) or replace the project files.
3. Restore your existing .env file and local database if needed. They are intentionally not included.
4. Open PowerShell in the extracted project root.
5. Activate your existing virtual environment, if you use one.
6. Run:

   python -m pip install -r requirements.txt
   python -m pytest -q
   streamlit run app.py

WHAT WAS FIXED
- Main navigation now switches between Home, Explore & Learn, My Learning, and Parent & Settings.
- Explore sub-navigation now switches between Subjects, Learn & Chat, and Quick Quiz.
- Navigation callbacks prevent old state from overwriting a newly clicked selection.
- Home shortcut cards now open the correct Explore subsection.
- Root ui/ and active src/wonderbuddy/ui/ copies are synchronized.
- requirements.txt has a valid final line.

TEST STATUS
36 automated tests passed in the build environment. Browser-based interaction testing was not available because Streamlit is not installed in that environment; follow docs/NAVIGATION_SWITCHING_FIX.md for the short manual smoke test.

The UI fix does not add authentication, guardian consent, or production-grade child data isolation. Do not treat this as public-pilot deployment approval.
