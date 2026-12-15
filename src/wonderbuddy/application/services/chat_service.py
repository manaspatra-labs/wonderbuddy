"""Application use case for age-adaptive chat."""
from wonderbuddy.application.prompts.composer import compose_prompt, PROMPT_VERSION
from wonderbuddy.application.dto.chat import ChatRequest, ChatResponse
from wonderbuddy.domain.models.entities import ChatTurn
from wonderbuddy.domain.rules.age_rules import get_age_profile
from wonderbuddy.safety.guards import validate_input, validate_output
from wonderbuddy.observability import observe_operation

class ChatService:
    def __init__(self, llm, repositories, observability=None):
        self.llm, self.repositories = llm, repositories
        self.observability = observability

    @observe_operation("wonderbuddy.chat.reply")
    def reply(self, request: ChatRequest) -> ChatResponse:
        validate_input(request.question, request.age_id)
        self.repositories.get_conversation(request.conversation_id, request.owner_id)
        rows = self.repositories.list_messages(request.conversation_id)
        history = [ChatTurn(role=m.role, content=m.content, created_at=m.created_at) for m in rows]
        prompt = compose_prompt(get_age_profile(request.age_id), request.subject, request.topic, request.preferences)
        answer = validate_output(self.llm.generate(prompt, history, request.question), request.age_id)
        self.repositories.add_message(request.conversation_id, "user", request.question)
        self.repositories.add_message(request.conversation_id, "assistant", answer,
                                      provider=getattr(self.llm, "provider_name", "groq"),
                                      model=getattr(self.llm, "model", ""))
        return ChatResponse(answer, getattr(self.llm, "provider_name", "groq"),
                            getattr(self.llm, "model", "configured model"), PROMPT_VERSION)
