"""Shared Streamlit presentation helpers."""
import streamlit as st
from wonderbuddy.domain.models.entities import LearningPreferences

OWNER_ID = "local-demo"  # Development-only identity; replace with authenticated ownership before pilot.

def current_preferences(container):
    p = container.repositories.get_preferences(OWNER_ID)
    return LearningPreferences(p.explanation_style, p.answer_length, p.personality,
                               p.response_format, tuple(p.additional_elements or []), getattr(p, "response_language", "English"))

def require_age():
    if not st.session_state.get("age_id"):
        st.info("Select your age group in the sidebar first.")
        return False
    return True

def require_llm(container):
    if container.llm is None:
        st.warning("AI is not configured yet. Add GROQ_API_KEY to your local .env file, then restart the app. You can still explore the catalogue and saved local records.")
        return False
    return True
