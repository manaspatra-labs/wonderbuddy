import re
from uuid import uuid4
from sqlalchemy import select, delete, or_
from wonderbuddy.adapters.persistence.models import (ConversationModel, MessageModel, PreferenceModel, SavedKnowledgeModel, CustomSubjectModel, QuizAttemptModel, MistakeItemModel)
from wonderbuddy.domain.exceptions import NotFoundError

def normalize_question(value: str) -> str:
    return re.sub(r"\s+", " ", re.sub(r"[^a-z0-9 ]", " ", value.lower())).strip()

class SQLAlchemyRepositories:
    def __init__(self, session_factory):
        self.session_factory = session_factory

    def create_conversation(self, **kwargs):
        with self.session_factory() as s:
            obj = ConversationModel(id=str(uuid4()), **kwargs)
            s.add(obj); s.commit(); s.refresh(obj)
            return obj

    def get_conversation(self, conversation_id, owner_id):
        with self.session_factory() as s:
            obj = s.scalar(select(ConversationModel).where(
                ConversationModel.id == conversation_id, ConversationModel.owner_id == owner_id))
            if not obj: raise NotFoundError("Conversation not found.")
            return obj

    def list_conversations(self, owner_id, age_group=None):
        """List conversations for an owner, optionally restricted to one age band.

        Passing age_group is the age-safe path used by My Learning. Rows with
        missing/different age metadata are deliberately excluded by exact match.
        """
        with self.session_factory() as s:
            stmt = select(ConversationModel).where(ConversationModel.owner_id == owner_id)
            if age_group is not None:
                stmt = stmt.where(ConversationModel.age_group == age_group)
            return list(s.scalars(stmt.order_by(ConversationModel.updated_at.desc())).all())

    def add_message(self, conversation_id, role, content, provider="", model=""):
        with self.session_factory() as s:
            obj = s.get(ConversationModel, conversation_id)
            if not obj: raise NotFoundError("Conversation not found.")
            msg = MessageModel(conversation_id=conversation_id, role=role, content=content, provider=provider, model=model)
            s.add(msg); obj.updated_at = __import__("datetime").datetime.now(__import__("datetime").timezone.utc)
            s.commit(); s.refresh(msg)
            return msg

    def list_messages(self, conversation_id):
        with self.session_factory() as s:
            return list(s.scalars(select(MessageModel).where(
                MessageModel.conversation_id == conversation_id).order_by(MessageModel.created_at)).all())

    def delete_conversation(self, conversation_id, owner_id):
        with self.session_factory() as s:
            obj = s.scalar(select(ConversationModel).where(
                ConversationModel.id == conversation_id, ConversationModel.owner_id == owner_id))
            if not obj: raise NotFoundError("Conversation not found.")
            s.delete(obj); s.commit()

    def get_preferences(self, owner_id):
        with self.session_factory() as s:
            obj = s.get(PreferenceModel, owner_id)
            if not obj:
                obj = PreferenceModel(owner_id=owner_id); s.add(obj); s.commit(); s.refresh(obj)
            return obj

    def save_preferences(self, owner_id, **values):
        with self.session_factory() as s:
            obj = s.get(PreferenceModel, owner_id)
            if not obj: obj = PreferenceModel(owner_id=owner_id); s.add(obj)
            for key, value in values.items(): setattr(obj, key, value)
            s.commit(); s.refresh(obj); return obj

    def add_custom_subject(self, owner_id, age_group, name, topic_name, description="Learner-created topic"):
        with self.session_factory() as s:
            existing = s.scalar(select(CustomSubjectModel).where(CustomSubjectModel.owner_id == owner_id, CustomSubjectModel.age_group == age_group, CustomSubjectModel.name == name, CustomSubjectModel.topic_name == topic_name))
            if existing: return existing, False
            obj = CustomSubjectModel(owner_id=owner_id, age_group=age_group, name=name, topic_name=topic_name, description=description)
            s.add(obj); s.commit(); s.refresh(obj); return obj, True

    def list_custom_subjects(self, owner_id, age_group):
        with self.session_factory() as s:
            return list(s.scalars(select(CustomSubjectModel).where(CustomSubjectModel.owner_id == owner_id, CustomSubjectModel.age_group == age_group).order_by(CustomSubjectModel.name)).all())

    def delete_custom_subject(self, record_id, owner_id):
        with self.session_factory() as s:
            obj = s.scalar(select(CustomSubjectModel).where(CustomSubjectModel.id == record_id, CustomSubjectModel.owner_id == owner_id))
            if obj: s.delete(obj); s.commit()

    def save_quiz_attempt(self, **kwargs):
        with self.session_factory() as s:
            obj = QuizAttemptModel(**kwargs); s.add(obj); s.commit(); s.refresh(obj); return obj

    def list_quiz_attempts(self, owner_id, limit=20, age_group=None):
        with self.session_factory() as s:
            stmt = select(QuizAttemptModel).where(QuizAttemptModel.owner_id == owner_id)
            if age_group is not None:
                stmt = stmt.where(QuizAttemptModel.age_group == age_group)
            return list(s.scalars(stmt.order_by(QuizAttemptModel.created_at.desc()).limit(limit)).all())

    def save_mistake(self, **kwargs):
        with self.session_factory() as s:
            obj = MistakeItemModel(**kwargs); s.add(obj); s.commit(); s.refresh(obj); return obj

    def list_mistakes(self, owner_id, age_group=None):
        with self.session_factory() as s:
            stmt = select(MistakeItemModel).where(MistakeItemModel.owner_id == owner_id)
            if age_group is not None:
                stmt = stmt.where(MistakeItemModel.age_group == age_group)
            return list(s.scalars(stmt.order_by(MistakeItemModel.created_at.desc())).all())

    def update_mistake(self, record_id, owner_id, **values):
        with self.session_factory() as s:
            obj = s.scalar(select(MistakeItemModel).where(MistakeItemModel.id == record_id, MistakeItemModel.owner_id == owner_id))
            if not obj: raise NotFoundError("Mistake item not found.")
            for key, value in values.items(): setattr(obj, key, value)
            s.commit(); s.refresh(obj); return obj

    def save_knowledge(self, **kwargs):
        normalized = normalize_question(kwargs["question"])
        with self.session_factory() as s:
            duplicate = s.scalar(select(SavedKnowledgeModel).where(
                SavedKnowledgeModel.owner_id == kwargs["owner_id"],
                SavedKnowledgeModel.normalized_question == normalized,
                SavedKnowledgeModel.subject_id == kwargs["subject_id"],
                SavedKnowledgeModel.age_group == kwargs["age_group"]))
            if duplicate: return duplicate, True
            obj = SavedKnowledgeModel(id=str(uuid4()), normalized_question=normalized, **kwargs)
            s.add(obj); s.commit(); s.refresh(obj); return obj, False

    def search_knowledge(self, owner_id, query="", subject=""):
        with self.session_factory() as s:
            stmt = select(SavedKnowledgeModel).where(SavedKnowledgeModel.owner_id == owner_id)
            if query:
                pattern = f"%{query}%"
                stmt = stmt.where(or_(SavedKnowledgeModel.question.ilike(pattern),
                                      SavedKnowledgeModel.answer.ilike(pattern),
                                      SavedKnowledgeModel.topic_name.ilike(pattern)))
            if subject and subject != "All":
                stmt = stmt.where(SavedKnowledgeModel.subject_name == subject)
            return list(s.scalars(stmt.order_by(SavedKnowledgeModel.saved_at.desc())).all())

    def get_knowledge(self, record_id, owner_id):
        with self.session_factory() as s:
            obj = s.scalar(select(SavedKnowledgeModel).where(
                SavedKnowledgeModel.id == record_id, SavedKnowledgeModel.owner_id == owner_id))
            if not obj: raise NotFoundError("Saved knowledge record not found.")
            return obj

    def delete_knowledge(self, record_id, owner_id):
        with self.session_factory() as s:
            obj = s.scalar(select(SavedKnowledgeModel).where(
                SavedKnowledgeModel.id == record_id, SavedKnowledgeModel.owner_id == owner_id))
            if not obj: raise NotFoundError("Saved knowledge record not found.")
            s.delete(obj); s.commit()
