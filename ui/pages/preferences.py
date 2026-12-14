"""Learning preferences page."""
import streamlit as st
from wonderbuddy.ui.components.common import OWNER_ID, current_preferences

def render(container):
    st.subheader("Learning Preferences")
    p = current_preferences(container)
    if st.session_state.get("age_id") == "4-5":
        st.info("For ages 4–5, WonderBuddy keeps explanations short and playful even when other preferences are selected. A parent or grown-up should manage these settings.")
    styles = ["Simple explanation","Storytelling","Step-by-step","Examples and analogies","Question and answer"]
    lengths = ["Short","Medium","Detailed"]
    personalities = ["Friendly and playful","Curious scientist","Patient teacher"]
    formats = ["Paragraphs","Bullet points","Numbered steps"]
    extras = ["Interesting facts","Real-world examples","Emojis","Follow-up questions"]
    languages = ["English", "Hindi", "Kannada"]
    with st.form("preferences"):
        style = st.selectbox("Explanation style", styles, index=styles.index(p.explanation_style) if p.explanation_style in styles else 0)
        length = st.selectbox("Answer length", lengths, index=lengths.index(p.answer_length) if p.answer_length in lengths else 1)
        personality = st.selectbox("Personality", personalities, index=personalities.index(p.personality) if p.personality in personalities else 2)
        fmt = st.selectbox("Response format", formats, index=formats.index(p.response_format) if p.response_format in formats else 0)
        additional = st.multiselect("Additional elements", extras, default=[x for x in p.additional_elements if x in extras])
        language = st.selectbox("Learning / response language", languages, index=languages.index(getattr(p, "response_language", "English")))
        if st.form_submit_button("Save preferences", type="primary"):
            container.repositories.save_preferences(OWNER_ID, explanation_style=style, answer_length=length,
                personality=personality, response_format=fmt, additional_elements=additional, response_language=language)
            st.success("Preferences saved. They will apply to new answers and quizzes.")
