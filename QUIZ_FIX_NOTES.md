# WonderBuddy 4-5 quiz format fix

This patch fixes a mismatch between the Groq quiz-generation instructions and the 4-5 quiz validator. The provider adapter now receives an age-specific maximum choice count: 3 for ages 4-5 and 4 for older groups. The generated JSON instruction and correct_index range match that count.

## Apply
1. Back up or commit your current project.
2. Extract this ZIP into the project root (the folder containing app.py), allowing files to be overwritten.
3. In the activated virtual environment run:

```powershell
$env:PYTHONPATH = "$PWD\src"
python -m pytest -q
streamlit run app.py
```

The patch changes only the quiz-generation adapter, quiz service, LLM port signature and tests.
