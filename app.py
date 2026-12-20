
import streamlit as st

st.set_page_config(
    page_title="Smart Learning Chatbot",
    page_icon="🤖",
    layout="wide"
)

st.title("🤖 Smart Learning Chatbot")
st.write("Your personal programming learning assistant.")

if "messages" not in st.session_state:
    st.session_state.messages = []

if "total_questions" not in st.session_state:
    st.session_state.total_questions = 0

if "quiz_attempts" not in st.session_state:
    st.session_state.quiz_attempts = 0

if "correct_answers" not in st.session_state:
    st.session_state.correct_answers = 0

if "score" not in st.session_state:
    st.session_state.score = 0

if "question_number" not in st.session_state:
    st.session_state.question_number = 0

if "quiz_started" not in st.session_state:
    st.session_state.quiz_started = False

if "quiz_completed" not in st.session_state:
    st.session_state.quiz_completed = False

knowledge = {
    "python": "Python is a high-level programming language used in web development, automation, AI and data science.",
    "variable": "A variable stores data. Example: name = 'Pallavi'.",
    "loop": "Loops execute a block of code repeatedly. Python supports for and while loops.",
    "function": "A function is a reusable block of code created using the def keyword.",
    "java": "Java is an object-oriented programming language.",
    "artificial intelligence": "AI enables computers to perform tasks that normally require human intelligence.",
    "machine learning": "Machine Learning allows computers to learn patterns from data.",
    "data science": "Data Science involves collecting, analysing and interpreting data."
}

quiz_questions = [
    {
        "question": "Which keyword defines a function in Python?",
        "options": ["function", "def", "define", "fun"],
        "answer": "def"
    },
    {
        "question": "Which symbol is used for comments in Python?",
        "options": ["//", "#", "/*", "--"],
        "answer": "#"
    },
    {
        "question": "Which data type stores True or False?",
        "options": ["int", "str", "bool", "float"],
        "answer": "bool"
    },
    {
        "question": "Which loop iterates over a sequence?",
        "options": ["for", "repeat", "switch", "case"],
        "answer": "for"
    },
    {
        "question": "What does AI stand for?",
        "options": [
            "Automatic Internet",
            "Artificial Intelligence",
            "Advanced Information",
            "Applied Integration"
        ],
        "answer": "Artificial Intelligence"
    }
]

def get_response(user_message):
    message = user_message.lower()

    for keyword, response in knowledge.items():
        if keyword in message:
            return response

    if "hello" in message or "hi" in message:
        return "Hello! Welcome to Smart Learning Chatbot."

    if "thank" in message:
        return "You're welcome! Keep learning."

    return (
        "I don't know that topic yet. "
        "Try Python, Java, variables, loops, functions, AI or Data Science."
    )

with st.sidebar:
    st.header("📚 Learning Topics")

    for topic in knowledge:
        st.write("- " + topic.title())

    st.divider()

    if st.button("🗑️ Clear Chat"):
        st.session_state.messages = []
        st.rerun()

    if st.button("🔄 Restart Quiz"):
        st.session_state.score = 0
        st.session_state.question_number = 0
        st.session_state.quiz_started = True
        st.session_state.quiz_completed = False
        st.rerun()

chat_tab, quiz_tab, dashboard_tab = st.tabs(
    ["💬 Chatbot", "🧠 Quiz Mode", "📊 Dashboard"]
)

with chat_tab:
    st.subheader("Ask Your Question")

    for message in st.session_state.messages:
        with st.chat_message(message["role"]):
            st.write(message["content"])

    user_input = st.chat_input("Ask something about programming...")

    if user_input:
        st.session_state.total_questions += 1

        st.session_state.messages.append({
            "role": "user",
            "content": user_input
        })

        response = get_response(user_input)

        st.session_state.messages.append({
            "role": "assistant",
            "content": response
        })

        st.rerun()

    if st.session_state.messages:
        chat_text = ""

        for message in st.session_state.messages:
            chat_text += (
                message["role"].upper()
                + ": "
                + message["content"]
                + "\n\n"
            )

        st.download_button(
            "📥 Download Chat History",
            chat_text,
            file_name="chat_history.txt",
            mime="text/plain"
        )

with quiz_tab:
    st.subheader("Test Your Knowledge")

    if not st.session_state.quiz_started:
        st.write("Take a quiz to test your Python and AI knowledge.")

        if st.button("🚀 Start Quiz"):
            st.session_state.quiz_started = True
            st.session_state.quiz_completed = False
            st.session_state.score = 0
            st.session_state.question_number = 0
            st.rerun()

    elif st.session_state.question_number < len(quiz_questions):
        question = quiz_questions[
            st.session_state.question_number
        ]

        st.write(
            f"Question {st.session_state.question_number + 1} "
            f"of {len(quiz_questions)}"
        )

        st.progress(
            st.session_state.question_number / len(quiz_questions)
        )

        st.markdown(f"**{question['question']}**")

        answer = st.radio(
            "Select your answer:",
            question["options"],
            key=f"answer_{st.session_state.question_number}"
        )

        if st.button("Submit Answer"):
            if answer == question["answer"]:
                st.session_state.score += 1
                st.session_state.correct_answers += 1
                st.success("Correct answer!")

            else:
                st.error(
                    "Correct answer: " + question["answer"]
                )

            st.session_state.question_number += 1

            if st.session_state.question_number == len(quiz_questions):
                st.session_state.quiz_completed = True
                st.session_state.quiz_attempts += 1

            st.rerun()

    else:
        st.success("Quiz Completed!")

        st.metric(
            "Your Score",
            f"{st.session_state.score}/{len(quiz_questions)}"
        )

        percentage = (
            st.session_state.score / len(quiz_questions)
        ) * 100

        st.write(f"Percentage: {percentage:.0f}%")

        if percentage >= 80:
            st.balloons()
            st.write("Excellent performance!")

        elif percentage >= 50:
            st.write("Good work! Keep practising.")

        else:
            st.write("Keep learning. You can improve!")

        if st.button("Take Quiz Again"):
            st.session_state.score = 0
            st.session_state.question_number = 0
            st.session_state.quiz_started = True
            st.session_state.quiz_completed = False
            st.rerun()

with dashboard_tab:
    st.subheader("📊 Your Learning Dashboard")

    col1, col2, col3 = st.columns(3)

    with col1:
        st.metric(
            "Questions Asked",
            st.session_state.total_questions
        )

    with col2:
        st.metric(
            "Quiz Attempts",
            st.session_state.quiz_attempts
        )

    with col3:
        st.metric(
            "Correct Answers",
            st.session_state.correct_answers
        )

    st.divider()

    st.subheader("Learning Summary")

    if st.session_state.quiz_attempts > 0:
        accuracy = (
            st.session_state.correct_answers
            / (st.session_state.quiz_attempts * len(quiz_questions))
        ) * 100

        st.write(f"Overall quiz accuracy: {accuracy:.1f}%")
        st.progress(min(accuracy / 100, 1.0))

    else:
        st.info("Complete your first quiz to see your performance.")

    st.write("Keep asking questions and practising to improve!")

st.divider()

st.caption(
    "Smart Learning Chatbot | Python | Streamlit"
)
