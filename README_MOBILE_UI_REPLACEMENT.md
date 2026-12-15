# WonderBuddy — Student UI Replacement

This is a **complete replacement project ZIP**, not a small patch. It includes the
student welcome/age-selection screen, dashboard, subject discovery and safe navigation
state changes, plus the bundled student portrait assets.

## Install
1. Stop Streamlit.
2. Back up your current project folder.
3. Extract this ZIP. The project root is the `wonderbuddy/` folder inside the ZIP.
4. Open the extracted `wonderbuddy/` folder in VS Code.
5. Restore your own `.env` file and existing SQLite database from your backup.
6. In PowerShell from the project root:

```powershell
$env:PYTHONPATH = "$PWD\src"
python -m pip install -r requirements.txt
python -m pytest -q
streamlit run app.py
```

To access from a phone on the same Wi-Fi:

```powershell
streamlit run app.py --server.address 0.0.0.0
```

Then open `http://YOUR-COMPUTER-IP:8501` on the phone.

No database migration is required. `.env`, database files, `.venv`, `.git` and caches
are intentionally excluded.
