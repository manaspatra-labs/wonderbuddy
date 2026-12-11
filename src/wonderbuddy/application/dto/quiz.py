"""Quiz use-case DTOs."""
from dataclasses import dataclass
from typing import Any
from wonderbuddy.domain.models.entities import LearningPreferences, Quiz

@dataclass(frozen=True)
class QuizRequest:
    age_id: str
    subject: dict[str, Any]
    topic: dict[str, Any]
    preferences: LearningPreferences
    question_count: int = 5

@dataclass(frozen=True)
class QuizResponse:
    quiz: Quiz
