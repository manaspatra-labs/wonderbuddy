"""Subject-based conversation page."""
import streamlit as st
from wonderbuddy.config.catalogue import eligible_catalogue
from wonderbuddy.application.dto.chat import ChatRequest
from wonderbuddy.domain.exceptions import ProviderError, ProviderNotConfiguredError, SafetyBlockedError
from wonderbuddy.ui.components.common import OWNER_ID, current_preferences, require_age, require_llm

def render(container):
    if not require_age(): return
    catalogue = eligible_catalogue(st.session_state.age_id)
    subject_names = {s["name"]: s for s in catalogue}
    subject = subject_names[st.selectbox("Choose a subject", list(subject_names))]
    topic_names = {t["name"]: t for t in subject["topics"]}
    topic = topic_names[st.selectbox("Choose a topic", list(topic_names))]
    st.caption(topic["description"])
    with st.expander("Suggested questions"):
        for suggestion in topic.get("suggestions", []): st.write(f"• {suggestion}")
    prefs = current_preferences(container)
    if st.button("Start a new conversation", type="primary"):
        conversation = container.conversations.create(OWNER_ID, st.session_state.age_id, subject, topic, prefs)
        st.session_state.conversation_id = conversation.id
        st.session_state.latest_question = st.session_state.latest_answer = st.session_state.latest_meta = None
        st.rerun()
    cid = st.session_state.get("conversation_id")
    if cid:
        try:
            conversation = container.repositories.get_conversation(cid, OWNER_ID)
            if (conversation.subject_id != subject["id"] or conversation.topic_id != topic["id"]
                    or conversation.age_group != st.session_state.age_id):
                st.info("The active conversation belongs to a different topic or age profile. Start a new conversation to switch context.")
                cid = None
        except Exception:
            cid = None
    if not cid:
        st.info("Select your subject and topic, then click **Start a new conversation**.")
        return
    st.markdown(f"#### Conversation: {topic['name']}")
    for msg in container.repositories.list_messages(cid):
        with st.chat_message(msg.role): st.markdown(msg.content)
    is_early_learner = st.session_state.age_id == "4-5"
    if is_early_learner:
        st.info("A grown-up can read along and help you type your question.")
        st.caption("Try a little question about animals, colours, counting or a story.")
    prompt = st.chat_input("What would you like to discover?" if is_early_learner else "Ask WonderBuddy a question…")
    if prompt:
        if not require_llm(container): return
        try:
            with st.spinner("WonderBuddy is thinking…"):
                result = container.chat.reply(ChatRequest(OWNER_ID, cid, prompt, st.session_state.age_id, subject, topic, prefs))
            st.session_state.latest_question = prompt
            st.session_state.latest_answer = result.answer
            st.session_state.latest_meta = {"subject":subject,"topic":topic,"age_id":st.session_state.age_id,
                "provider":result.provider,"model":result.model,"prompt_version":result.prompt_version,"preferences":prefs}
            st.rerun()
        except SafetyBlockedError as exc: st.warning(str(exc))
        except ProviderNotConfiguredError as exc: st.error(str(exc))
        except ProviderError as exc: st.error(str(exc))
        except Exception as exc:
            st.error("Something went wrong while generating the answer. Please try again.")
            st.exception(exc)
    if st.session_state.get("latest_answer") and st.session_state.get("latest_meta"):
        meta = st.session_state.latest_meta
        if st.button("☆ Save latest answer to Knowledge History"):
            try:
                _, duplicate = container.knowledge.save(owner_id=OWNER_ID,
                    question=st.session_state.latest_question, answer=st.session_state.latest_answer,
                    subject_id=meta["subject"]["id"], subject_name=meta["subject"]["name"],
                    topic_id=meta["topic"]["id"], topic_name=meta["topic"]["name"],
                    age_group=meta["age_id"], explanation_style=meta["preferences"].explanation_style,
                    provider=meta["provider"], model=meta["model"], prompt_version=meta["prompt_version"])
                if duplicate: st.info("A matching saved record already exists. The existing answer was not overwritten.")
                else: st.success("Saved to Knowledge History.")
            except Exception as exc: st.error(f"Could not save this answer: {exc}")
