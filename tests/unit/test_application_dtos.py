import json
from types import SimpleNamespace

from wonderbuddy.application.dto.chat import ChatRequest, ChatResponse
from wonderbuddy.application.dto.quiz import QuizRequest, QuizResponse
from wonderbuddy.application.services.chat_service import ChatService
from wonderbuddy.application.services.quiz_service import QuizService
from wonderbuddy.domain.models.entities import LearningPreferences


class FakeRepositories:
    def __init__(self):
        self.messages = []

    def get_conversation(self, conversation_id, owner_id):
        return SimpleNamespace(id=conversation_id, owner_id=owner_id)

    def list_messages(self, conversation_id):
        return list(self.messages)

    def add_message(self, conversation_id, role, content, **metadata):
        self.messages.append(SimpleNamespace(role=role, content=content, created_at=None, **metadata))


class FakeChatLLM:
    model = "fake-chat-model"
    provider_name = "fake"

    def generate(self, system_prompt, history, user_message):
        assert "Young Explorers" in system_prompt
        return "A star is a giant ball of hot gas."


class FakeQuizLLM:
    model = "fake-quiz-model"
    provider_name = "fake"

    def generate_quiz(self, system_prompt, topic, question_count, max_options=4):
        return json.dumps({"title": "Space Quiz", "questions": [
            {"question": "Which is a star?", "options": ["Sun", "Moon", "Earth"],
             "correct_index": 0, "hint": "It gives us light.", "explanation": "The Sun is a star."}
        ]})


def test_chat_service_uses_request_and_response_dtos():
    repositories = FakeRepositories()
    service = ChatService(FakeChatLLM(), repositories)
    request = ChatRequest("demo", "conversation-1", "What is a star?", "6-8",
        {"name": "Space and Astronomy"}, {"name": "Stars", "description": "Learn about stars."},
        LearningPreferences())

    response = service.reply(request)

    assert isinstance(response, ChatResponse)
    assert response.provider == "fake"
    assert response.answer.startswith("A star")
    assert [message.role for message in repositories.messages] == ["user", "assistant"]


def test_quiz_service_uses_request_and_response_dtos():
    service = QuizService(FakeQuizLLM())
    request = QuizRequest("6-8", {"name": "Space"}, {"name": "Stars", "description": "Learn about stars."},
                          LearningPreferences(), 3)

    response = service.create_quiz(request)

    assert isinstance(response, QuizResponse)
    assert response.quiz.title == "Space Quiz"
    assert response.quiz.questions[0].correct_index == 0
