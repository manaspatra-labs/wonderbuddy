"""Home page."""
import streamlit as st
from wonderbuddy.config.catalogue import eligible_catalogue
from wonderbuddy.domain.rules.age_rules import AGE_PROFILES

def render():
    st.subheader("Welcome, curious learner!")
    age_id = st.session_state.get("age_id")
    if not age_id:
        st.info("Choose an age group in the sidebar to begin. WonderBuddy uses it to personalize the learning experience.")
    else:
        st.success(f"Learning profile: {AGE_PROFILES[age_id].label}")
        st.write("Choose a subject to start exploring.")
        for subject in eligible_catalogue(age_id):
            with st.expander(f"{subject['emoji']} {subject['name']}"):
                st.write(subject["description"])
                st.write(" · ".join(t["name"] for t in subject["topics"]))
    st.markdown("### What you can do")
    c1,c2,c3 = st.columns(3)
    c1.metric("Age groups", "3"); c2.metric("Learning areas", "6"); c3.metric("Core modes", "Chat + Quiz")
