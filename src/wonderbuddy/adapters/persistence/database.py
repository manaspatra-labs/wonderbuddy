from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, DeclarativeBase
from wonderbuddy.config.settings import get_settings

class Base(DeclarativeBase):
    pass

def build_engine(database_url: str | None = None):
    url = database_url or get_settings().resolved_database_url
    kwargs = {"pool_pre_ping": True}
    if url.startswith("sqlite"):
        kwargs["connect_args"] = {"check_same_thread": False}
    return create_engine(url, **kwargs)

def build_session_factory(engine=None):
    return sessionmaker(bind=engine or build_engine(), autoflush=False, expire_on_commit=False)

def initialize_database(engine=None):
    from wonderbuddy.adapters.persistence import models  # noqa: F401
    engine = engine or build_engine()
    Base.metadata.create_all(engine)
    return engine
