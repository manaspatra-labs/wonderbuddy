"""Quiz generation and answer review page."""
import streamlit as st
from wonderbuddy.config.catalogue import eligible_catalogue
from wonderbuddy.application.dto.quiz import QuizRequest
from wonderbuddy.domain.exceptions import ProviderError
from wonderbuddy.ui.components.common import current_preferences, require_age, require_llm

def render(container):
    if not require_age(): return
    catalogue = eligible_catalogue(st.session_state.age_id)
    subjects = {s["name"]: s for s in catalogue}
    subject = subjects[st.selectbox("Subject", list(subjects), key="quiz_subject")]
    topics = {t["name"]: t for t in subject["topics"]}
    topic = topics[st.selectbox("Topic", list(topics), key="quiz_topic")]
    is_early_learner = st.session_state.age_id == "4-5"
    if is_early_learner:
        st.caption("A short, playful practice activity. A grown-up can read the questions aloud.")
        count = st.slider("Number of little questions", 1, 5, 3)
    else:
        count = st.slider("Number of questions", 3, 8, 5)
    if st.button("Generate quiz", type="primary"):
        if not require_llm(container): return
        try:
            with st.spinner("Preparing your quiz…"):
                response = container.quiz.create_quiz(QuizRequest(st.session_state.age_id, subject, topic, current_preferences(container), count))
            st.session_state.quiz = response.quiz
            st.session_state.quiz_answers = {}
            st.session_state.quiz_checked = False
            st.rerun()
        except (ProviderError, ValueError) as exc: st.error(str(exc))
        except Exception as exc:
            st.error("Could not generate the quiz. Please try again.")
            st.exception(exc)
    quiz = st.session_state.get("quiz")
    if not quiz: return
    st.markdown(f"### {quiz.title}")
    for i, question in enumerate(quiz.questions):
        st.markdown(f"**{i+1}. {question.question}**")
        choice = st.radio("Choose an answer", question.options, key=f"quiz_{i}", index=None, label_visibility="collapsed")
        if choice: st.session_state.quiz_answers[i] = choice
        if st.button(f"Show hint for question {i+1}", key=f"hint_{i}"):
            st.info(question.hint)
    if st.button("Check my answers"):
        st.session_state.quiz_checked = True
    if st.session_state.get("quiz_checked"):
        score = 0
        for i, question in enumerate(quiz.questions):
            chosen = st.session_state.quiz_answers.get(i)
            correct = chosen == question.options[question.correct_index]
            score += int(correct)
            st.write(f"**Question {i+1}:** {'Correct!' if correct else 'Not quite.'} {question.explanation}")
        if st.session_state.age_id == "4-5":
            st.success("Lovely effort! Learning is all about trying and discovering.")
        else:
            st.success(f"You scored {score} out of {len(quiz.questions)}. Great effort!")
