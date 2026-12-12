import pytest
from wonderbuddy.application.dto.quiz import QuizRequest
from wonderbuddy.application.services.quiz_service import QuizService
from wonderbuddy.domain.models.entities import LearningPreferences


class NeverCalledLLM:
    def generate_quiz(self, *args, **kwargs):
        raise AssertionError("LLM should not be called for invalid quiz length")


def test_early_learner_quiz_allows_short_activity():
    class FakeLLM:
        model = "test-model"
        provider_name = "test"
        def generate_quiz(self, *args, **kwargs):
            return '{"title":"Counting","questions":[{"question":"How many?","options":["One","Two"],"correct_index":1}]}'
    request = QuizRequest("4-5", {"name":"Numbers"}, {"name":"Counting","description":"Count things."}, LearningPreferences(), 1)
    result = QuizService(FakeLLM()).create_quiz(request)
    assert len(result.quiz.questions) == 1
    assert len(result.quiz.questions[0].options) == 2


def test_early_learner_quiz_rejects_long_activity_before_llm():
    request = QuizRequest("4-5", {"name":"Numbers"}, {"name":"Counting","description":"Count things."}, LearningPreferences(), 6)
    with pytest.raises(ValueError, match="between 1 and 5"):
        QuizService(NeverCalledLLM()).create_quiz(request)


def test_early_learner_requests_three_choices_from_llm():
    class ChoiceAwareLLM:
        model = "test-model"
        provider_name = "test"
        def generate_quiz(self, system_prompt, topic, question_count, max_options=4):
            assert max_options == 3
            return '{"title":"Counting","questions":[{"question":"How many?","options":["One","Two","Three"],"correct_index":2}]}'
    request = QuizRequest("4-5", {"name":"Numbers"}, {"name":"Counting","description":"Count things."}, LearningPreferences(), 1)
    result = QuizService(ChoiceAwareLLM()).create_quiz(request)
    assert len(result.quiz.questions[0].options) == 3
