from wonderbuddy.application.prompts.composer import compose_prompt
from wonderbuddy.domain.models.entities import LearningPreferences
from wonderbuddy.domain.rules.age_rules import get_age_profile


def test_early_learner_prompt_includes_short_playful_guidance():
    subject = {"name": "Numbers"}
    topic = {"name": "Counting", "description": "Count everyday objects."}
    prompt = compose_prompt(get_age_profile("4-5"), subject, topic, LearningPreferences())
    assert "Do not assume the learner can read independently" in prompt
    assert "Ask one simple question at a time" in prompt
    assert "ages 4-5" in prompt
