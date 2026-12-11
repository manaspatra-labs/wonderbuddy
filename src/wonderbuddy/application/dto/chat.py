"""Chat use-case DTOs; these contracts keep UI details out of services."""
from dataclasses import dataclass
from typing import Any
from wonderbuddy.domain.models.entities import LearningPreferences

@dataclass(frozen=True)
class ChatRequest:
    owner_id: str
    conversation_id: str
    question: str
    age_id: str
    subject: dict[str, Any]
    topic: dict[str, Any]
    preferences: LearningPreferences

@dataclass(frozen=True)
class ChatResponse:
    answer: str
    provider: str
    model: str
    prompt_version: str
