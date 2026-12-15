"""Subject-based conversation page."""
import streamlit as st
from wonderbuddy.config.catalogue import eligible_catalogue
from wonderbuddy.application.dto.chat import ChatRequest
from wonderbuddy.domain.exceptions import ProviderError, ProviderNotConfiguredError, SafetyBlockedError
from wonderbuddy.ui.components.common import OWNER_ID, current_preferences, require_age, require_llm
from wonderbuddy.ui.pages.subject_selection import build_subject_options, valid_topic_name

def render(container):
    if not require_age(): return
    catalogue = eligible_catalogue(st.session_state.age_id)
    custom_rows = container.repositories.list_custom_subjects(OWNER_ID, st.session_state.age_id)
    temporary = st.session_state.get("explore_once_subject")
    subject_names = build_subject_options(catalogue, custom_rows, temporary, st.session_state.age_id)
    with st.expander("＋ Create your own subject or topic"):
        with st.form("custom_subject_form"):
            custom_name = st.text_input("Subject name", max_chars=80)
            custom_topic = st.text_input("Topic name", max_chars=100)
            custom_description = st.text_input("What would you like to explore?", max_chars=240)
            action = st.radio("How would you like to use it?", ["Add to My Subjects", "Explore once"], horizontal=True)
            add_custom = st.form_submit_button("Continue")
        if add_custom:
            if not custom_name.strip() or not custom_topic.strip(): st.warning("Please enter both a subject and topic.")
            else:
                description = custom_description.strip() or "Learner-created topic"
                if action == "Explore once":
                    st.session_state.explore_once_subject = {"age_id": st.session_state.age_id, "name": custom_name.strip(), "topic": custom_topic.strip(), "description": description}
                    st.success("Ready to explore once. This entry is not saved to your subject list.")
                else:
                    _, created = container.repositories.add_custom_subject(OWNER_ID, st.session_state.age_id,
                        custom_name.strip(), custom_topic.strip(), description)
                    st.success("Added to My Subjects." if created else "That subject and topic are already saved.")
                # Select the just-created topic before rerunning, so Start a new conversation
                # uses the learner's new topic instead of the first/default catalogue topic.
                st.session_state["learn_subject_name"] = custom_name.strip()
                st.session_state["learn_topic_name"] = custom_topic.strip()
                st.rerun()
    subject_options = list(subject_names)
    if st.session_state.get("learn_subject_name") not in subject_options:
        st.session_state["learn_subject_name"] = subject_options[0]
    selected_subject_name = st.selectbox("Choose a subject", subject_options, key="learn_subject_name")
    subject = subject_names[selected_subject_name]
    topic_names = {t["name"]: t for t in subject["topics"]}
    selected_topic = valid_topic_name(subject, st.session_state.get("learn_topic_name"))
    if st.session_state.get("learn_topic_name") != selected_topic:
        st.session_state["learn_topic_name"] = selected_topic
    topic = topic_names[st.selectbox("Choose a topic", list(topic_names), key="learn_topic_name")]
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
                "provider":result.provider,"model":result.model,"prompt_version":result.prompt_version,"preferences":prefs,"language":getattr(prefs, "response_language", "English")}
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
                    response_language=meta.get("language", "English"),
                    provider=meta["provider"], model=meta["model"], prompt_version=meta["prompt_version"])
                if duplicate: st.info("A matching saved record already exists. The existing answer was not overwritten.")
                else: st.success("Saved to Knowledge History.")
            except Exception as exc: st.error(f"Could not save this answer: {exc}")

    if st.session_state.get("latest_answer") and st.session_state.get("latest_meta"):
        st.markdown("### Teach Me Back")
        st.caption("Explain the idea in your own words. WonderBuddy will help you check your understanding.")
        teach_text = st.text_area("What did you learn?", key="teach_back_text", max_chars=1200)
        if st.button("Check my explanation"):
            try:
                with st.spinner("Thinking about your explanation…"):
                    feedback = container.learning.teach_back(OWNER_ID, st.session_state.age_id,
                        st.session_state.latest_meta["subject"]["name"], st.session_state.latest_meta["topic"]["name"],
                        teach_text, st.session_state.latest_meta.get("language", "English"))
                st.session_state.teach_back_feedback = feedback
            except Exception as exc: st.warning(str(exc))
        if st.session_state.get("teach_back_feedback"):
            st.info(st.session_state.teach_back_feedback)
