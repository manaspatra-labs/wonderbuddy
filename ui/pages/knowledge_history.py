"""Saved Q&A library page. Opening saved records uses database retrieval only."""
import streamlit as st
from wonderbuddy.ui.components.common import OWNER_ID

def render(container):
    st.subheader("📚 Knowledge History")
    query = st.text_input("Search saved questions and answers")
    all_records = container.knowledge.search(OWNER_ID, query)
    subjects = ["All"] + sorted({r.subject_name for r in all_records})
    selected_subject = st.selectbox("Browse by subject", subjects)
    saved = [r for r in all_records if selected_subject == "All" or r.subject_name == selected_subject]
    if not saved:
        st.info("No saved knowledge found. Save a useful answer from Learn & Chat.")
        return
    for record in saved:
        with st.expander(f"{record.question[:100]} · {record.subject_name}"):
            st.caption(f"{record.topic_name} · Age group {record.age_group} · Saved {record.saved_at:%d %b %Y}")
            st.markdown(record.answer)
            st.caption(f"Generated using {record.provider} / {record.model} · {record.explanation_style}")
            if st.button("Delete", key=f"del_{record.id}"):
                container.knowledge.delete(record.id, OWNER_ID)
                st.rerun()
