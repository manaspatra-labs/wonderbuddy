from dataclasses import dataclass, field
from datetime import datetime, timezone
from typing import Any

@dataclass(frozen=True)
class AgeProfile:
    id: str
    label: str
    min_age: int
    max_age: int
    reading_level: str
    response_guidance: str
    quiz_guidance: str

@dataclass(frozen=True)
class LearningPreferences:
    explanation_style: str = "Simple explanation"
    answer_length: str = "Medium"
    personality: str = "Patient teacher"
    response_format: str = "Paragraphs"
    additional_elements: tuple[str, ...] = ()
    response_language: str = "English"

@dataclass
class ChatTurn:
    role: str
    content: str
    created_at: datetime = field(default_factory=lambda: datetime.now(timezone.utc))

@dataclass
class ChatResult:
    answer: str
    provider: str
    model: str
    prompt_version: str

@dataclass
class QuizQuestion:
    question: str
    options: list[str]
    correct_index: int
    hint: str
    explanation: str

@dataclass
class Quiz:
    title: str
    questions: list[QuizQuestion]
    provider: str
    model: str
