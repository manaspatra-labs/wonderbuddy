from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from wonderbuddy.adapters.persistence.database import Base
from wonderbuddy.adapters.persistence import models  # noqa
from wonderbuddy.adapters.persistence.repositories import SQLAlchemyRepositories

def repo():
    engine = create_engine("sqlite://")
    Base.metadata.create_all(engine)
    return SQLAlchemyRepositories(sessionmaker(bind=engine, expire_on_commit=False))

def test_custom_subjects_are_owner_and_age_scoped():
    r = repo()
    row, created = r.add_custom_subject("learner-a", "9-12", "My Science", "Volcanoes")
    assert created and row.name == "My Science"
    _, created_again = r.add_custom_subject("learner-a", "9-12", "My Science", "Volcanoes")
    assert not created_again
    assert len(r.list_custom_subjects("learner-a", "9-12")) == 1
    assert r.list_custom_subjects("learner-b", "9-12") == []
    assert r.list_custom_subjects("learner-a", "6-8") == []

def test_quiz_attempt_and_mistake_records_are_owner_scoped():
    r = repo()
    attempt = r.save_quiz_attempt(owner_id="a", age_group="9-12", response_language="Hindi",
        subject_name="Science", topic_name="Volcanoes", score=2, total=3, details={"wrong": 1})
    assert r.list_quiz_attempts("a")[0].id == attempt.id
    assert r.list_quiz_attempts("b") == []
    mistake = r.save_mistake(owner_id="a", age_group="9-12", response_language="Hindi",
        subject_name="Science", topic_name="Volcanoes", question="Why do volcanoes erupt?",
        learner_answer="Because of rain", explanation="Pressure pushes magma upward.")
    assert r.list_mistakes("a")[0].id == mistake.id
    assert r.list_mistakes("b") == []
    r.update_mistake(mistake.id, "a", status="practised")
    assert r.list_mistakes("a")[0].status == "practised"


def test_my_learning_activity_queries_are_age_scoped_for_all_age_bands():
    r = repo()
    age_bands = ("4-5", "6-8", "9-12", "13-16")
    created = {}
    for age in age_bands:
        conversation = r.create_conversation(
            owner_id="same-learner", title=f"{age} topic", age_group=age,
            subject_id="science", subject_name="Science", topic_id="topic",
            topic_name=f"Topic {age}", preferences={}, provider="groq", model="test")
        quiz = r.save_quiz_attempt(
            owner_id="same-learner", age_group=age, response_language="English",
            subject_name="Science", topic_name=f"Topic {age}", score=1, total=2,
            details={})
        mistake = r.save_mistake(
            owner_id="same-learner", age_group=age, response_language="English",
            subject_name="Science", topic_name=f"Topic {age}", question=f"Question {age}")
        created[age] = (conversation.id, quiz.id, mistake.id)

    for selected_age in age_bands:
        conversations = r.list_conversations("same-learner", age_group=selected_age)
        quizzes = r.list_quiz_attempts("same-learner", age_group=selected_age)
        mistakes = r.list_mistakes("same-learner", age_group=selected_age)
        assert [row.id for row in conversations] == [created[selected_age][0]]
        assert [row.id for row in quizzes] == [created[selected_age][1]]
        assert [row.id for row in mistakes] == [created[selected_age][2]]


def test_age_scoped_activity_queries_also_preserve_owner_isolation():
    r = repo()
    r.create_conversation(owner_id="learner-a", title="A", age_group="9-12",
        subject_id="s", subject_name="Science", topic_id="t", topic_name="A topic",
        preferences={}, provider="groq", model="test")
    r.save_quiz_attempt(owner_id="learner-a", age_group="9-12", response_language="English",
        subject_name="Science", topic_name="A topic", score=1, total=1, details={})
    r.save_mistake(owner_id="learner-a", age_group="9-12", response_language="English",
        subject_name="Science", topic_name="A topic", question="A question")
    assert r.list_conversations("learner-b", age_group="9-12") == []
    assert r.list_quiz_attempts("learner-b", age_group="9-12") == []
    assert r.list_mistakes("learner-b", age_group="9-12") == []
