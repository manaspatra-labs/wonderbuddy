"""WonderBuddy Streamlit application shell and student navigation."""
from __future__ import annotations

from pathlib import Path

import streamlit as st

from wonderbuddy.bootstrap.container import Container
from wonderbuddy.config.catalogue import eligible_catalogue
from wonderbuddy.config.ui_config import age_group_image_path, load_ui_config, logo_image_path
from wonderbuddy.domain.rules.age_rules import AGE_PROFILES
from wonderbuddy.ui.components.header import render_header
from wonderbuddy.ui.pages import (
    conversation_history,
    home,
    knowledge_history,
    learn_chat,
    my_learning,
    preferences,
    quizzes,
)

@st.cache_resource
def get_container() -> Container:
    """Create the shared application services once per Streamlit process."""
    return Container()


def _initialize_state() -> None:
    """Initialize application state without taking ownership of widget keys."""
    defaults = {
        "age_id": None,
        "conversation_id": None,
        "latest_question": None,
        "latest_answer": None,
        "latest_meta": None,
        "quiz": None,
        "quiz_answers": {},
        "quiz_checked": False,
        "quiz_attempt_saved": False,
        "active_page": "Home",
        "navigation_selection": "Home",
        "explore_section": "Subjects",
        "explore_selection": "Subjects",
        "pending_navigation_page": None,
        "pending_explore_section": None,
    }
    for key, value in defaults.items():
        if key not in st.session_state:
            st.session_state[key] = value


def _apply_pending_navigation() -> None:
    """Apply programmatic navigation before the corresponding widgets are created.

    Streamlit forbids changing a widget-owned session-state key after that
    widget has been instantiated in the current run. Home cards and other
    controls therefore queue destinations; this function applies them at the
    start of the next run, before either navigation radio is rendered.
    """
    page = st.session_state.get("pending_navigation_page")
    if page:
        st.session_state.active_page = page
        st.session_state.navigation_selection = page
        st.session_state.pending_navigation_page = None

    section = st.session_state.get("pending_explore_section")
    if section:
        st.session_state.explore_section = section
        st.session_state.explore_selection = section
        st.session_state.pending_explore_section = None


def _on_main_navigation_change() -> None:
    """Commit a user-selected main destination before Streamlit reruns."""
    st.session_state.active_page = st.session_state.navigation_selection


def _on_explore_navigation_change() -> None:
    """Commit a user-selected Explore section before Streamlit reruns."""
    st.session_state.explore_section = st.session_state.explore_selection


def _reset_learning_context() -> None:
    """Clear age-dependent in-progress work when a learner changes age band."""
    for key, value in {
        "conversation_id": None,
        "latest_question": None,
        "latest_answer": None,
        "latest_meta": None,
        "quiz": None,
        "quiz_answers": {},
        "quiz_checked": False,
        "quiz_attempt_saved": False,
        "teach_back_feedback": None,
    }.items():
        st.session_state[key] = value


def _render_age_picker() -> bool:
    """Show the welcome/age selection screen until an age profile is chosen."""
    branding = load_ui_config()["branding"]
    st.markdown(
        f'<div class="wb-welcome"><div class="wb-eyebrow">{branding["welcome_eyebrow"]}</div>'
        f'<h1>{branding["welcome_title"]}</h1><p>{branding["welcome_subtitle"]}</p></div>',
        unsafe_allow_html=True,
    )
    st.subheader("Choose your age group")
    st.caption("We adapt explanations, activities and quizzes to the learner's age.")
    age_ids = list(AGE_PROFILES)
    for start in range(0, len(age_ids), 2):
        cols = st.columns(2)
        for col, age_id in zip(cols, age_ids[start : start + 2]):
            profile = AGE_PROFILES[age_id]
            with col:
                with st.container(border=True):
                    st.image(age_group_image_path(age_id), use_container_width=True)
                    st.markdown(f"### Ages {profile.min_age}–{profile.max_age}")
                    st.markdown(f"**{profile.label}**")
                    if st.button(
                        "Continue",
                        key=f"choose_age_{age_id}",
                        type="primary",
                        use_container_width=True,
                    ):
                        if st.session_state.age_id != age_id:
                            _reset_learning_context()
                        st.session_state.age_id = age_id
                        st.session_state.active_page = "Home"
                        st.session_state.navigation_selection = "Home"
                        st.rerun()
    st.caption("A parent or grown-up can help younger learners choose and explore.")
    return False


def _render_subject_cards() -> None:
    """Offer direct subject entry while preserving the existing chat service flow."""
    age_id = st.session_state.age_id
    subjects = eligible_catalogue(age_id)
    st.markdown("### Choose a subject")
    st.caption("Pick a subject to see its topics and start learning with WonderBuddy.")
    if not subjects:
        st.info("There are no subjects available for this age group yet.")
        return
    for start in range(0, len(subjects), 2):
        cols = st.columns(2)
        for col, subject in zip(cols, subjects[start : start + 2]):
            with col:
                with st.container(border=True):
                    st.markdown(f"## {subject.get('emoji', '📘')} {subject['name']}")
                    st.caption(subject.get("description", "Explore this subject."))
                    st.caption(f"{len(subject.get('topics', []))} topics")
                    if st.button(
                        f"Explore {subject['name']}",
                        key=f"subject_card_{subject['id']}",
                        use_container_width=True,
                    ):
                        st.session_state.learn_subject_name = subject["name"]
                        topics = subject.get("topics", [])
                        st.session_state.learn_topic_name = topics[0]["name"] if topics else None
                        st.session_state.pending_explore_section = "Learn & Chat"
                        st.session_state.explore_section = "Learn & Chat"
                        st.rerun()


def _render_explore(container: Container) -> None:
    """Compose subject discovery, chat and quiz using the existing page modules."""
    sections = ["Subjects", "Learn & Chat", "Quick Quiz"]
    # The widget callback commits user changes. Do not overwrite its value on
    # every rerun: doing so would restore the previous section after a click.
    st.radio(
        "Explore options",
        sections,
        horizontal=True,
        label_visibility="collapsed",
        key="explore_selection",
        on_change=_on_explore_navigation_change,
    )
    section = st.session_state.explore_section

    if section == "Subjects":
        _render_subject_cards()
    elif section == "Learn & Chat":
        learn_chat.render(container)
    else:
        quizzes.render(container)


def _render_my_learning(container: Container) -> None:
    """Keep the learner's saved knowledge and activity in one destination."""
    learning_tab, history_tab, conversations_tab = st.tabs(
        ["📘 My Learning", "📚 Knowledge History", "🕘 Conversations"]
    )
    with learning_tab:
        my_learning.render(container)
    with history_tab:
        knowledge_history.render(container)
    with conversations_tab:
        conversation_history.render(container)


def run() -> None:
    """Run the WonderBuddy UI; page modules delegate product logic to services."""
    ui_config = load_ui_config()
    configured_logo = logo_image_path(ui_config)
    st.set_page_config(
        page_title=ui_config.get("branding", {}).get("app_name", "WonderBuddy"),
        page_icon=str(configured_logo) if configured_logo else ui_config.get("branding", {}).get("logo_emoji", "🌟"),
        layout="wide",
        initial_sidebar_state="collapsed",
    )
    _initialize_state()
    _apply_pending_navigation()
    try:
        container = get_container()
    except Exception as exc:
        st.error(
            "WonderBuddy could not initialize its database. "
            "Check DATABASE_URL and database availability."
        )
        st.exception(exc)
        st.stop()

    render_header(ui_config)
    if not st.session_state.age_id:
        _render_age_picker()
        return

    profile = AGE_PROFILES[st.session_state.age_id]
    profile_col, change_col = st.columns([3, 1], vertical_alignment="center")
    with profile_col:
        st.markdown(
            f'<div class="wb-profile-chip">Learning profile · {profile.label} '
            f'· Ages {profile.min_age}–{profile.max_age}</div>',
            unsafe_allow_html=True,
        )
    with change_col:
        if st.button("↩ Change age group", key="change_age_group", use_container_width=True):
            _reset_learning_context()
            st.session_state.age_id = None
            st.session_state.active_page = "Home"
            st.session_state.explore_section = "Subjects"
            st.session_state.pending_navigation_page = None
            st.session_state.pending_explore_section = None
            for key in ("explore_once_subject", "temporary_subject", "learn_subject_name", "learn_topic_name"):
                st.session_state.pop(key, None)
            st.rerun()

    pages = ["Home", "Explore & Learn", "My Learning", "Parent & Settings"]
    # User clicks are committed by the callback. Programmatic navigation actions
    # update both state values before rerunning; never reset the widget on each run.
    st.radio(
        "Main navigation",
        pages,
        horizontal=True,
        label_visibility="collapsed",
        key="navigation_selection",
        on_change=_on_main_navigation_change,
    )
    page = st.session_state.active_page
    st.divider()

    if page == "Home":
        home.render()
    elif page == "Explore & Learn":
        _render_explore(container)
    elif page == "My Learning":
        _render_my_learning(container)
    else:
        preferences.render(container)

    st.caption(ui_config["branding"]["footer_text"])
