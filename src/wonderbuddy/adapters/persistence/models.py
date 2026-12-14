from datetime import datetime, timezone
from uuid import uuid4
from sqlalchemy import String, Text, DateTime, ForeignKey, JSON, Index
from sqlalchemy.orm import Mapped, mapped_column, relationship
from wonderbuddy.adapters.persistence.database import Base

def now_utc():
    return datetime.now(timezone.utc)

class ConversationModel(Base):
    __tablename__ = "conversations"
    id: Mapped[str] = mapped_column(String(36), primary_key=True, default=lambda: str(uuid4()))
    owner_id: Mapped[str] = mapped_column(String(100), index=True)
    title: Mapped[str] = mapped_column(String(200), default="New conversation")
    age_group: Mapped[str] = mapped_column(String(10))
    subject_id: Mapped[str] = mapped_column(String(100))
    subject_name: Mapped[str] = mapped_column(String(150))
    topic_id: Mapped[str] = mapped_column(String(100))
    topic_name: Mapped[str] = mapped_column(String(150))
    preferences: Mapped[dict] = mapped_column(JSON, default=dict)
    provider: Mapped[str] = mapped_column(String(40), default="groq")
    model: Mapped[str] = mapped_column(String(120), default="")
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), default=now_utc)
    updated_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), default=now_utc, onupdate=now_utc)
    messages: Mapped[list["MessageModel"]] = relationship(back_populates="conversation", cascade="all, delete-orphan")

class MessageModel(Base):
    __tablename__ = "messages"
    id: Mapped[str] = mapped_column(String(36), primary_key=True, default=lambda: str(uuid4()))
    conversation_id: Mapped[str] = mapped_column(ForeignKey("conversations.id", ondelete="CASCADE"), index=True)
    role: Mapped[str] = mapped_column(String(20))
    content: Mapped[str] = mapped_column(Text)
    provider: Mapped[str] = mapped_column(String(40), default="")
    model: Mapped[str] = mapped_column(String(120), default="")
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), default=now_utc)
    conversation: Mapped[ConversationModel] = relationship(back_populates="messages")

class PreferenceModel(Base):
    __tablename__ = "user_preferences"
    owner_id: Mapped[str] = mapped_column(String(100), primary_key=True)
    explanation_style: Mapped[str] = mapped_column(String(50), default="Simple explanation")
    answer_length: Mapped[str] = mapped_column(String(20), default="Medium")
    personality: Mapped[str] = mapped_column(String(50), default="Patient teacher")
    response_format: Mapped[str] = mapped_column(String(30), default="Paragraphs")
    additional_elements: Mapped[list] = mapped_column(JSON, default=list)
    response_language: Mapped[str] = mapped_column(String(20), default="English")

class SavedKnowledgeModel(Base):
    __tablename__ = "saved_knowledge"
    id: Mapped[str] = mapped_column(String(36), primary_key=True, default=lambda: str(uuid4()))
    owner_id: Mapped[str] = mapped_column(String(100), index=True)
    question: Mapped[str] = mapped_column(Text)
    normalized_question: Mapped[str] = mapped_column(String(1000))
    answer: Mapped[str] = mapped_column(Text)
    subject_id: Mapped[str] = mapped_column(String(100))
    subject_name: Mapped[str] = mapped_column(String(150))
    topic_id: Mapped[str] = mapped_column(String(100))
    topic_name: Mapped[str] = mapped_column(String(150))
    age_group: Mapped[str] = mapped_column(String(10))
    explanation_style: Mapped[str] = mapped_column(String(50))
    response_language: Mapped[str] = mapped_column(String(20), default="English")
    provider: Mapped[str] = mapped_column(String(40))
    model: Mapped[str] = mapped_column(String(120))
    prompt_version: Mapped[str] = mapped_column(String(30), default="1.0")
    saved_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), default=now_utc)
    __table_args__ = (Index("ix_knowledge_duplicate", "owner_id", "normalized_question", "subject_id", "age_group"),)


class CustomSubjectModel(Base):
    __tablename__ = "custom_subjects"
    id: Mapped[str] = mapped_column(String(36), primary_key=True, default=lambda: str(uuid4()))
    owner_id: Mapped[str] = mapped_column(String(100), index=True)
    age_group: Mapped[str] = mapped_column(String(10))
    name: Mapped[str] = mapped_column(String(120))
    topic_name: Mapped[str] = mapped_column(String(120))
    description: Mapped[str] = mapped_column(Text, default="Learner-created topic")
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), default=now_utc)

class QuizAttemptModel(Base):
    __tablename__ = "quiz_attempts"
    id: Mapped[str] = mapped_column(String(36), primary_key=True, default=lambda: str(uuid4()))
    owner_id: Mapped[str] = mapped_column(String(100), index=True)
    age_group: Mapped[str] = mapped_column(String(10))
    response_language: Mapped[str] = mapped_column(String(20), default="English")
    subject_name: Mapped[str] = mapped_column(String(150))
    topic_name: Mapped[str] = mapped_column(String(150))
    score: Mapped[int] = mapped_column(default=0)
    total: Mapped[int] = mapped_column(default=0)
    details: Mapped[dict] = mapped_column(JSON, default=dict)
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), default=now_utc)

class MistakeItemModel(Base):
    __tablename__ = "mistake_items"
    id: Mapped[str] = mapped_column(String(36), primary_key=True, default=lambda: str(uuid4()))
    owner_id: Mapped[str] = mapped_column(String(100), index=True)
    age_group: Mapped[str] = mapped_column(String(10))
    response_language: Mapped[str] = mapped_column(String(20), default="English")
    subject_name: Mapped[str] = mapped_column(String(150))
    topic_name: Mapped[str] = mapped_column(String(150))
    question: Mapped[str] = mapped_column(Text)
    learner_answer: Mapped[str] = mapped_column(Text, default="")
    explanation: Mapped[str] = mapped_column(Text, default="")
    status: Mapped[str] = mapped_column(String(20), default="to_practise")
    next_practice_at: Mapped[datetime | None] = mapped_column(DateTime(timezone=True), nullable=True)
    last_practised_at: Mapped[datetime | None] = mapped_column(DateTime(timezone=True), nullable=True)
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), default=now_utc)
