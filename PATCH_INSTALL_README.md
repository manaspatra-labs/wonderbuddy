# WonderBuddy Mobile UI Update — Installation

## Before you start
1. Stop the running Streamlit app.
2. Make a backup of your current WonderBuddy project folder.
3. Keep your existing `.env` file and local database file safe. They are deliberately not included in this ZIP.

## Install
1. Extract this ZIP.
2. Copy/merge the extracted `wonderbuddy` folder contents into your existing WonderBuddy project folder.
3. Allow the updated source files to overwrite existing files.
4. Do not overwrite your `.env` or database. This update does not require a database migration.

The archive contains the full project source and tests, not a database snapshot. If you prefer a clean install, extract into a new folder and copy your own `.env` and database from your backup.

## Run tests (PowerShell, from project root)
```powershell
$env:PYTHONPATH = "$PWD\src"
python -m pytest -q
```

## Start WonderBuddy
```powershell
streamlit run app.py
```

## Verify on a phone
Open the Streamlit URL from the phone browser. Ensure the phone and development computer are on the same Wi-Fi network, and start Streamlit with a LAN-accessible address if required:
```powershell
streamlit run app.py --server.address 0.0.0.0
```
Then browse to `http://<your-computer-LAN-IP>:8501`.

Check:
- Age selector is visible without opening the sidebar.
- Four main destinations are easy to tap.
- Home, Explore & Learn, chat, quiz, My Learning, Knowledge History, and Settings fit the screen.
- Forms and action buttons are easy to tap.
- No important content is clipped at 360px, 390px, or 430px widths.

No database migration is needed.
