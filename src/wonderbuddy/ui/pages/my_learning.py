"""Compact My Learning view: saved mistakes, revision and recent quiz activity."""
import streamlit as st
from datetime import datetime, timezone
from wonderbuddy.ui.components.common import OWNER_ID, require_age

def render(container):
    st.subheader("My Learning")
    if not require_age(): return
    age_id = st.session_state["age_id"]
    # Every section and metric is scoped to the currently selected age group.
    mistakes = container.repositories.list_mistakes(OWNER_ID, age_group=age_id)
    attempts = container.repositories.list_quiz_attempts(OWNER_ID, age_group=age_id)
    recent_conversations = container.repositories.list_conversations(OWNER_ID, age_group=age_id)
    st.caption(f"Showing learning activity for age group {age_id}. Opening records does not call the AI.")
    c1,c2,c3 = st.columns(3)
    c1.metric("Recent topics", len(recent_conversations)); c2.metric("Quiz attempts", len(attempts)); c3.metric("Mistakes practised", sum(m.status == "practised" for m in mistakes))
    st.markdown("### Recently explored topics")
    if recent_conversations:
        for conversation in recent_conversations[:5]:
            st.write(f"**{conversation.topic_name}** · {conversation.subject_name}")
    else: st.caption("Your explored topics will appear here.")
    st.markdown("### Mistake Notebook")
    if not mistakes: st.info("No saved practice items yet. Save a tricky question from a quiz or add one below.")
    for item in mistakes:
        with st.container(border=True):
            st.markdown(f"**{item.question}**")
            st.caption(f"{item.subject_name} · {item.topic_name} · {item.status.replace('_',' ')} · {item.response_language}")
            if item.learner_answer: st.write(f"Your answer: {item.learner_answer}")
            if item.explanation: st.write(item.explanation)
            if item.status != "practised":
                if st.button("Practise again", key=f"practice_{item.id}"):
                    st.session_state[f"practice_open_{item.id}"] = True
                if st.session_state.get(f"practice_open_{item.id}"):
                    response = st.text_input("Try explaining your answer", key=f"practice_answer_{item.id}")
                    if st.button("Finish practice", key=f"finish_{item.id}"):
                        if not response.strip(): st.info("Add a short answer before finishing practice.")
                        else:
                            container.learning.mark_practised(item.id, OWNER_ID)
                            st.session_state[f"practice_open_{item.id}"] = False
                            st.success("Practice saved. You can revisit this item again later.")
                            st.rerun()
    st.markdown("### Recent quiz activity")
    if attempts:
        for attempt in attempts[:10]:
            st.write(f"**{attempt.topic_name}** — {attempt.score}/{attempt.total} · {attempt.subject_name} · {attempt.response_language}")
    else: st.info("Complete a quiz to start building your learning history.")
