"""Streamlit application composition root; business logic remains in services."""
import streamlit as st
from wonderbuddy.bootstrap.container import Container
from wonderbuddy.domain.rules.age_rules import AGE_PROFILES
from wonderbuddy.ui.components.header import render_header
from wonderbuddy.ui.pages import home, learn_chat, quizzes, knowledge_history, preferences, conversation_history

@st.cache_resource
def get_container():
    return Container()

def run():
    st.set_page_config(page_title="WonderBuddy", page_icon="🌟", layout="wide")
    try:
        container = get_container()
    except Exception as exc:
        st.error("WonderBuddy could not initialize its database. Check DATABASE_URL and database availability.")
        st.exception(exc)
        st.stop()
    defaults = {"age_id":None,"conversation_id":None,"latest_question":None,"latest_answer":None,
                "latest_meta":None,"quiz":None,"quiz_answers":{},"quiz_checked":False}
    for key, value in defaults.items():
        if key not in st.session_state: st.session_state[key] = value
    st.sidebar.title("🌟 WonderBuddy")
    st.sidebar.caption("Your age-adaptive learning companion")
    age_options = list(AGE_PROFILES.keys())
    labels = {k:f"{AGE_PROFILES[k].label} ({AGE_PROFILES[k].min_age}–{AGE_PROFILES[k].max_age})" for k in age_options}
    selected_age = st.sidebar.selectbox("Choose your age group", age_options,
        format_func=lambda k: labels[k], index=age_options.index(st.session_state.age_id) if st.session_state.age_id in age_options else None,
        placeholder="Select an age group")
    if selected_age != st.session_state.age_id:
        st.session_state.age_id = selected_age
        st.session_state.conversation_id = None
        st.session_state.latest_question = st.session_state.latest_answer = st.session_state.latest_meta = None
        st.session_state.quiz = None
        st.session_state.quiz_answers = {}
        st.session_state.quiz_checked = False
    page = st.sidebar.radio("Explore", ["Home","Learn & Chat","Quizzes","Knowledge History","Preferences","Conversation History"])
    st.sidebar.divider()
    st.sidebar.caption("MVP demo mode by Manas Patra· Local shared profile")
    st.sidebar.caption("This App is in testing stage and works only via Network 'VIRUS', in Flat-B406, Mahaveer Amaze")
    st.sidebar.caption("Not approved for real-child pilot; parent identity and access controls are not yet implemented.")
    render_header()
    renderers = {"Home":lambda:home.render(), "Learn & Chat":lambda:learn_chat.render(container),
        "Quizzes":lambda:quizzes.render(container), "Knowledge History":lambda:knowledge_history.render(container),
        "Preferences":lambda:preferences.render(container), "Conversation History":lambda:conversation_history.render(container)}
    renderers[page]()
