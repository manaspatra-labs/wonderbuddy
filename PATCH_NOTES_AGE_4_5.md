# WonderBuddy age group 4–5 patch

This ZIP contains only files added or modified to introduce the 4–5 age group into the reviewed v0.2 project layout.

## Apply the patch
1. Make a backup or Git commit of your current WonderBuddy project.
2. Extract this ZIP directly into the WonderBuddy project root (the folder containing `app.py`).
3. Allow the extractor to overwrite files when prompted.
4. In the activated project virtual environment, run:

   ```powershell
   python -m pip install -r requirements.txt
   $env:PYTHONPATH = "$PWD\src"
   python -m pytest -q
   streamlit run app.py
   ```

   If your project is installed in editable mode, the `PYTHONPATH` line may not be necessary.

## Included changes
- Adds age profile `4-5` (`Little Discoverers`).
- Adds a dedicated early-learning catalogue: letters/sounds, rhymes/stories, counting, shapes/colours, sorting/patterns, animals, plants/weather, body/feelings, music/rhythm and imagination.
- Adds an age-specific prompt template and includes it in prompt composition.
- Passes the age band into input/output safety checks; adds a trusted-adult response for a small set of sensitive disclosure phrases and a shorter generated-answer limit for ages 4–5.
- Adapts the chat and quiz UI for adult-supported, shorter early-learning interactions.
- Limits 4–5 quizzes to 1–5 questions and at most 3 answer options per question.
- Adds focused unit tests for age profile/catalogue, prompt, safety and quiz behavior.

## Validation performed
- `PYTHONPATH=src pytest -q`: 14 tests passed.
- `python -m compileall -q src ui`: passed.

## Important limitations
This is an MVP feature patch, not a child-safety or privacy certification. The existing application still has the demo shared-profile behavior and does not implement verified guardian identity, child accounts, parental consent or robust authorization. The keyword-based safety checks are limited and cannot reliably detect every sensitive disclosure. Do not use this patch with real children until the guardian, privacy, security and safeguarding requirements have been independently reviewed and implemented.
