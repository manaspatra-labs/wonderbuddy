from wonderbuddy.config.settings import get_settings
from wonderbuddy.adapters.persistence.database import build_engine, build_session_factory, initialize_database
from wonderbuddy.adapters.persistence.repositories import SQLAlchemyRepositories
from wonderbuddy.adapters.llm.groq_adapter import GroqAdapter
from wonderbuddy.application.services.chat_service import ChatService
from wonderbuddy.application.services.quiz_service import QuizService
from wonderbuddy.application.services.knowledge_service import KnowledgeService
from wonderbuddy.application.services.conversation_service import ConversationService
from wonderbuddy.application.services.learning_service import LearningService
from wonderbuddy.observability import Observability


class Container:
    def __init__(self, settings=None, engine=None, llm=None):
        self.settings = settings or get_settings()
        self.observability = Observability(self.settings)

        self.engine = initialize_database(
            engine or build_engine(self.settings.resolved_database_url)
        )
        self.session_factory = build_session_factory(self.engine)
        self.repositories = SQLAlchemyRepositories(self.session_factory)

        self.llm = llm
        if self.llm is None and self.settings.groq_api_key:
            self.llm = GroqAdapter(
                self.settings.groq_api_key,
                self.settings.groq_model,
                self.settings.groq_timeout_seconds,
                self.settings.groq_max_tokens,
                observability=self.observability,
                input_usd_per_1m_tokens=self.settings.groq_input_usd_per_1m_tokens,
                cached_input_usd_per_1m_tokens=self.settings.groq_cached_input_usd_per_1m_tokens,
                output_usd_per_1m_tokens=self.settings.groq_output_usd_per_1m_tokens,
            )

        self.chat = (
            ChatService(self.llm, self.repositories, self.observability)
            if self.llm else None
        )
        self.quiz = (
            QuizService(self.llm, self.observability)
            if self.llm else None
        )
        self.knowledge = KnowledgeService(self.repositories, self.observability)
        self.conversations = ConversationService(self.repositories, self.observability)
        self.learning = LearningService(self.llm, self.repositories, self.observability)
