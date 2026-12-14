from types import SimpleNamespace
from wonderbuddy.application.services.learning_service import LearningService
from wonderbuddy.domain.models.entities import LearningPreferences
from wonderbuddy.application.prompts.composer import compose_prompt
from wonderbuddy.domain.rules.age_rules import get_age_profile

class FakeLLM:
    def generate(self, prompt, history, text):
        assert "Kannada" in prompt
        return "You explained the main idea clearly."

class FakeRepo:
    def save_quiz_attempt(self, **kwargs): return kwargs
    def save_mistake(self, **kwargs): return kwargs
    def update_mistake(self, record_id, owner_id, **kwargs): return {"id": record_id, **kwargs}

def test_prompt_contains_selected_response_language():
    prefs = LearningPreferences(response_language="Hindi")
    prompt = compose_prompt(get_age_profile("9-12"), {"name":"Science"}, {"name":"Plants", "description":"Plant life"}, prefs)
    assert "RESPONSE LANGUAGE: Hindi" in prompt

def test_teach_back_uses_existing_llm_and_selected_language():
    service = LearningService(FakeLLM(), FakeRepo())
    result = service.teach_back("learner", "9-12", "Science", "Plants", "Plants need sunlight.", "Kannada")
    assert "clearly" in result
