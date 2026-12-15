"""Personalized student dashboard with direct access to learning activities."""
from __future__ import annotations

import streamlit as st

from wonderbuddy.domain.rules.age_rules import AGE_PROFILES


def _navigate(page: str, section: str | None = None) -> None:
    """Request a page change; the app shell synchronizes the navigation widget."""
    st.session_state.active_page = page
    # Queue widget-key updates for the next run, before navigation widgets exist.
    st.session_state.pending_navigation_page = page
    if section:
        st.session_state.pending_explore_section = section
        st.session_state.explore_section = section
    st.rerun()


def _feature_card(icon: str, title: str, description: str, page: str, key: str, section: str | None = None) -> None:
    """Render a consistent, touch-friendly dashboard action card."""
    with st.container(border=True):
        st.markdown(f"## {icon}")
        st.markdown(f"### {title}")
        st.caption(description)
        if st.button("Open", key=key, use_container_width=True):
            _navigate(page, section)


def render() -> None:
    """Render the learner's personalized home screen."""
    age_id = st.session_state.get("age_id")
    if not age_id:
        st.info("Choose your age group to personalize your learning experience.")
        return

    profile = AGE_PROFILES[age_id]
    st.markdown(
        f'<div class="wb-dashboard-hero"><div><div class="wb-eyebrow">READY TO DISCOVER?</div>'
        f'<h1>Hello, Learner! 👋</h1><p>{profile.label} · Ages {profile.min_age}–{profile.max_age}</p>'
        '<p>What would you like to learn today?</p></div></div>',
        unsafe_allow_html=True,
    )

    st.markdown("### Your learning space")
    first_row = st.columns(3)
    with first_row[0]:
        _feature_card("📚", "Subjects", "Learn by topic and explore new ideas.", "Explore & Learn", "home_subjects", "Subjects")
    with first_row[1]:
        _feature_card("✏️", "Quick Quiz", "Practise what you have learned.", "Explore & Learn", "home_quiz", "Quick Quiz")
    with first_row[2]:
        _feature_card("🧭", "My Learning", "Revisit saved learning and mistakes.", "My Learning", "home_my_learning")

    second_row = st.columns(3)
    with second_row[0]:
        _feature_card("💬", "Ask WonderBuddy", "Start a guided learning conversation.", "Explore & Learn", "home_chat", "Learn & Chat")
    with second_row[1]:
        _feature_card("📖", "Knowledge History", "Find explanations you have saved.", "My Learning", "home_knowledge")
    with second_row[2]:
        _feature_card("⚙️", "Preferences", "Choose language and learning style.", "Parent & Settings", "home_settings")

    st.markdown("### Keep exploring")
    st.caption(
        "Choose Subjects to browse age-appropriate topics, create your own topic, "
        "ask questions, practise with quizzes and revisit your learning."
    )
