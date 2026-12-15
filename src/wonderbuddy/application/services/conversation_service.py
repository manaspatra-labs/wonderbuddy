from wonderbuddy.observability import observe_operation

class ConversationService:
    def __init__(self, repositories, observability=None):
        self.repositories = repositories
        self.observability = observability

    @observe_operation("wonderbuddy.conversation.create")
    def create(self, owner_id, age_id, subject, topic, preferences):
        title = f"{topic['name']} — {subject['name']}"
        return self.repositories.create_conversation(
            owner_id=owner_id, title=title, age_group=age_id,
            subject_id=subject["id"], subject_name=subject["name"],
            topic_id=topic["id"], topic_name=topic["name"],
            preferences={
                "explanation_style": preferences.explanation_style,
                "answer_length": preferences.answer_length,
                "personality": preferences.personality,
                "response_format": preferences.response_format,
                "additional_elements": list(preferences.additional_elements),
                "response_language": preferences.response_language
            }, provider="groq", model="")
