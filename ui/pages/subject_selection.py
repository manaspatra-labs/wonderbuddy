"""Pure helpers for building and selecting catalogue/custom learning topics."""
from __future__ import annotations


def build_subject_options(catalogue, custom_rows=(), temporary=None, age_id=None):
    """Merge saved and one-time topics into catalogue subjects without losing either."""
    subjects = {}
    for item in catalogue:
        subject = dict(item)
        subject["topics"] = [dict(topic) for topic in item.get("topics", [])]
        subjects[subject["name"]] = subject

    def add_topic(subject_name, topic):
        subject = subjects.get(subject_name)
        if subject is None:
            subject = {
                "id": f"custom-{subject_name.lower().replace(' ', '-')}",
                "name": subject_name,
                "description": "Your saved subject",
                "emoji": "✨",
                "topics": [],
            }
            subjects[subject_name] = subject
        # Replace a matching topic by ID/name rather than creating duplicate options.
        existing = next((i for i, value in enumerate(subject["topics"])
                         if value.get("id") == topic.get("id") or value.get("name") == topic.get("name")), None)
        if existing is None:
            subject["topics"].append(dict(topic))
        else:
            subject["topics"][existing] = dict(topic)

    for row in custom_rows:
        add_topic(row.name, {
            "id": row.id,
            "name": row.topic_name,
            "description": row.description,
            "age_groups": [age_id] if age_id else [],
        })

    if temporary and temporary.get("age_id") == age_id:
        add_topic(temporary["name"], {
            "id": "temporary-topic",
            "name": temporary["topic"],
            "description": temporary["description"],
            "age_groups": [age_id] if age_id else [],
        })
    return subjects


def valid_topic_name(subject, selected_topic_name=None):
    """Keep the selected topic if it belongs to the selected subject; else choose first."""
    names = [topic["name"] for topic in subject.get("topics", [])]
    if selected_topic_name in names:
        return selected_topic_name
    return names[0] if names else None
