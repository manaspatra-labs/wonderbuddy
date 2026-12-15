from types import SimpleNamespace

from wonderbuddy.ui.pages.subject_selection import build_subject_options, valid_topic_name


def test_explore_once_topic_is_merged_into_existing_catalogue_subject():
    catalogue = [{
        "id": "science", "name": "Science", "description": "Learn science",
        "emoji": "🔬", "topics": [{"id": "plants", "name": "Plants", "description": "Plant life"}],
    }]
    temporary = {"age_id": "9-12", "name": "Science", "topic": "Volcanoes", "description": "How volcanoes work"}

    result = build_subject_options(catalogue, temporary=temporary, age_id="9-12")

    assert result["Science"]["id"] == "science"
    assert [topic["name"] for topic in result["Science"]["topics"]] == ["Plants", "Volcanoes"]
    assert result["Science"]["topics"][1]["id"] == "temporary-topic"


def test_explore_once_topic_creates_temporary_subject_when_not_in_catalogue():
    temporary = {"age_id": "6-8", "name": "My Space", "topic": "Black Holes", "description": "Space topic"}
    result = build_subject_options([], temporary=temporary, age_id="6-8")
    assert result["My Space"]["topics"][0]["name"] == "Black Holes"


def test_temporary_topic_is_not_shown_for_a_different_age():
    temporary = {"age_id": "6-8", "name": "My Space", "topic": "Black Holes", "description": "Space topic"}
    assert "My Space" not in build_subject_options([], temporary=temporary, age_id="9-12")


def test_saved_custom_topics_merge_with_catalogue_topics():
    catalogue = [{"id": "science", "name": "Science", "topics": [{"id": "plants", "name": "Plants"}]}]
    saved = [SimpleNamespace(name="Science", id="saved-1", topic_name="Solar System", description="Planets")]
    result = build_subject_options(catalogue, custom_rows=saved, age_id="13-16")
    assert [topic["name"] for topic in result["Science"]["topics"]] == ["Plants", "Solar System"]


def test_selected_new_topic_is_preserved_and_invalid_topic_falls_back():
    subject = {"topics": [{"name": "Plants"}, {"name": "Volcanoes"}]}
    assert valid_topic_name(subject, "Volcanoes") == "Volcanoes"
    assert valid_topic_name(subject, "Not in this subject") == "Plants"
