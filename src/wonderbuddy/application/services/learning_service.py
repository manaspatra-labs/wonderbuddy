"""Small P0 learning-loop use cases; no scheduler or analytics engine."""
from datetime import datetime, timedelta, timezone
from wonderbuddy.domain.rules.age_rules import get_age_profile
from wonderbuddy.safety.guards import validate_input, validate_output
from wonderbuddy.observability import observe_operation

class LearningService:
    def __init__(self, llm, repositories, observability=None):
        self.llm, self.repositories = llm, repositories
        self.observability = observability

    @observe_operation("wonderbuddy.learning.teach_back")
    def teach_back(self, owner_id, age_id, subject_name, topic_name, learner_text, language="English"):
        validate_input(learner_text, age_id)
        if not learner_text.strip():
            raise ValueError("Write or say a little about what you learned first.")
        if self.llm is None:
            raise ValueError("AI is not configured. Add GROQ_API_KEY to enable Teach Me Back feedback.")
        profile = get_age_profile(age_id)
        prompt = ("You are WonderBuddy, a kind age-adaptive learning companion. "
                  f"Learner age profile: {profile.label}. {profile.response_guidance} "
                  f"Respond in {language}. The learner is explaining {topic_name} in {subject_name}. "
                  "Give brief, encouraging feedback: identify one thing they understood, gently correct one misconception if present, "
                  "and ask at most one helpful follow-up question. Do not grade harshly or ask for personal information.")
        return validate_output(self.llm.generate(prompt, [], learner_text), age_id)

    @observe_operation("wonderbuddy.learning.save_quiz_attempt")
    def save_quiz_attempt(self, owner_id, age_id, language, subject_name, topic_name, score, total, details):
        return self.repositories.save_quiz_attempt(owner_id=owner_id, age_group=age_id,
            response_language=language, subject_name=subject_name, topic_name=topic_name,
            score=score, total=total, details=details)

    @observe_operation("wonderbuddy.learning.save_mistake")
    def save_mistake(self, owner_id, age_id, language, subject_name, topic_name, question,
                     learner_answer="", explanation=""):
        return self.repositories.save_mistake(owner_id=owner_id, age_group=age_id,
            response_language=language, subject_name=subject_name, topic_name=topic_name,
            question=question, learner_answer=learner_answer, explanation=explanation,
            status="to_practise", next_practice_at=datetime.now(timezone.utc)+timedelta(days=1))

    @observe_operation("wonderbuddy.learning.mark_practised")
    def mark_practised(self, record_id, owner_id):
        now = datetime.now(timezone.utc)
        return self.repositories.update_mistake(record_id, owner_id, status="practised",
            last_practised_at=now, next_practice_at=now+timedelta(days=3))
