import json
from pathlib import Path
from wonderbuddy.config.settings import ROOT_DIR
from wonderbuddy.domain.rules.age_rules import is_topic_eligible

def load_catalogue(path: str | Path | None = None) -> list[dict]:
    source = Path(path) if path else ROOT_DIR / "data/catalogues/subjects.json"
    with source.open(encoding="utf-8") as f:
        return json.load(f)["subjects"]

def eligible_catalogue(age_id: str, catalogue: list[dict] | None = None) -> list[dict]:
    result = []
    for subject in catalogue if catalogue is not None else load_catalogue():
        topics = [t for t in subject["topics"] if is_topic_eligible(t, age_id)]
        if topics:
            result.append({**subject, "topics": topics})
    return result
