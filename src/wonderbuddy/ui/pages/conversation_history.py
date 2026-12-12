"""Conversation history page."""
import streamlit as st
from wonderbuddy.ui.components.common import OWNER_ID

def render(container):
    st.subheader("Conversation History")
    conversations = container.repositories.list_conversations(OWNER_ID)
    if not conversations:
        st.info("No conversations yet.")
        return
    for conv in conversations:
        with st.expander(f"{conv.title} · {conv.age_group} · {conv.updated_at:%d %b %Y %H:%M}"):
            st.write(f"Subject: {conv.subject_name} | Topic: {conv.topic_name}")
            for msg in container.repositories.list_messages(conv.id):
                with st.chat_message(msg.role): st.markdown(msg.content)
            if st.button("Delete conversation", key=f"delete_conv_{conv.id}"):
                container.repositories.delete_conversation(conv.id, OWNER_ID)
                if st.session_state.get("conversation_id") == conv.id:
                    st.session_state.conversation_id = None
                st.rerun()
