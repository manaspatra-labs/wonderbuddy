from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from wonderbuddy.adapters.persistence.database import Base
from wonderbuddy.adapters.persistence import models  # noqa
from wonderbuddy.adapters.persistence.repositories import SQLAlchemyRepositories

def setup_repo():
    engine = create_engine("sqlite://")
    Base.metadata.create_all(engine)
    return SQLAlchemyRepositories(sessionmaker(bind=engine, expire_on_commit=False))

def test_knowledge_duplicate_and_owner_boundary():
    repo = setup_repo()
    record = dict(owner_id="a", question="What is a star?", answer="A ball of hot gas.",
        subject_id="space", subject_name="Space", topic_id="stars", topic_name="Stars",
        age_group="9-12", explanation_style="Simple", provider="groq", model="test")
    saved, duplicate = repo.save_knowledge(**record)
    assert not duplicate
    saved2, duplicate = repo.save_knowledge(**{**record, "answer":"Changed answer"})
    assert duplicate
    assert saved2.answer == "A ball of hot gas."
    assert repo.get_knowledge(saved.id, "a").question == "What is a star?"
    try:
        repo.get_knowledge(saved.id, "b")
        assert False, "owner boundary should reject access"
    except Exception:
        pass

def test_deleting_conversation_does_not_touch_saved_knowledge():
    repo = setup_repo()
    conv = repo.create_conversation(owner_id="a", title="T", age_group="9-12",
        subject_id="space", subject_name="Space", topic_id="stars", topic_name="Stars",
        preferences={}, provider="groq", model="")
    saved, _ = repo.save_knowledge(owner_id="a", question="Q", answer="A",
        subject_id="space", subject_name="Space", topic_id="stars", topic_name="Stars",
        age_group="9-12", explanation_style="Simple", provider="groq", model="test")
    repo.delete_conversation(conv.id, "a")
    assert repo.get_knowledge(saved.id, "a").answer == "A"
