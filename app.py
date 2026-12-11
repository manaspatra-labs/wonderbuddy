"""WonderBuddy Streamlit entry point. Run with: streamlit run app.py"""
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parent
SRC = ROOT / "src"
if str(SRC) not in sys.path:
    sys.path.insert(0, str(SRC))

from wonderbuddy.ui.app import run

if __name__ == "__main__":
    run()
