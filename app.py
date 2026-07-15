import streamlit as st
from questions import QUESTIONS
from scoring import calculate_survival_probability

st.set_page_config(
    page_title="Would You Survive?",
    page_icon="🧟",
    layout="centered"
)

# ----------------------------
# Session State
# ----------------------------

if "started" not in st.session_state:
    st.session_state.started = False

if "question_index" not in st.session_state:
    st.session_state.question_index = 0

if "scores" not in st.session_state:
    st.session_state.scores = []

# ----------------------------
# Landing Page
# ----------------------------

if not st.session_state.started:

    st.title("🧟 Would You Survive?")

    st.write(
        "Can you survive a zombie apocalypse?\n\n"
        "Answer 8 questions to discover your survival probability."
    )

    if st.button("Start Game"):
        st.session_state.started = True
        st.rerun()

# ----------------------------
# Quiz
# ----------------------------

else:

    index = st.session_state.question_index

    if index < len(QUESTIONS):

        question = QUESTIONS[index]

        st.progress((index + 1) / len(QUESTIONS))

        st.subheader(f"Question {index + 1} of {len(QUESTIONS)}")

        st.write(question["question"])

        selected = st.radio(
            "Choose one:",
            [option["text"] for option in question["options"]],
            key=index
        )

        if st.button("Next"):

            selected_option = next(
                option
                for option in question["options"]
                if option["text"] == selected
            )

            st.session_state.scores.append(
                selected_option["score"]
            )

            st.session_state.question_index += 1

            st.rerun()

    else:

        probability = calculate_survival_probability(
            st.session_state.scores
        )

        st.title("🧟 Results")

        st.metric(
            "Survival Probability",
            f"{probability}%"
        )

        if probability >= 90:
            verdict = "🏆 You're built for the apocalypse."
        elif probability >= 75:
            verdict = "😎 You've got a solid chance of making it."
        elif probability >= 60:
            verdict = "⚠️ You'll survive... if you're lucky."
        elif probability >= 40:
            verdict = "😬 You might become zombie food."
        else:
            verdict = "☠️ Let's hope this never happens in real life."

        st.success(verdict)

        if st.button("Play Again"):

            st.session_state.started = False
            st.session_state.question_index = 0
            st.session_state.scores = []

            st.rerun()