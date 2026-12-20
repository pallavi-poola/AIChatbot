
import streamlit as st
import re

st.set_page_config(
    page_title="Smart Learning Chatbot",
    page_icon="🤖",
    layout="wide"
)

st.title("🤖 Smart Learning Chatbot")
st.write("Your personal programming learning assistant.")

# Session state
defaults = {
    "messages": [],
    "total_questions": 0,
    "quiz_attempts": 0,
    "correct_answers": 0,
    "score": 0,
    "question_number": 0,
    "quiz_started": False,
    "quiz_completed": False
}

for key, value in defaults.items():
    if key not in st.session_state:
        st.session_state[key] = value

# Knowledge database
knowledge = {
    "python": {
        "keywords": ["python", "python language", "python programming"],
        "response": """
### Python Programming

Python is a high-level, interpreted programming language.

**Features:**
- Easy-to-read syntax
- Dynamically typed
- Object-oriented
- Large standard library
- Supports automation, AI and data science

**Example:**

```python
print("Hello, World!")
```

**Applications:**
1. Web development
2. Artificial Intelligence
3. Machine Learning
4. Data Science
5. Automation
"""
    },

    "variables": {
        "keywords": ["variable", "variables"],
        "response": """
### Variables in Python

A variable is a named location used to store data.

**Example:**

```python
name = "Pallavi"
age = 20
marks = 85.5

print(name)
print(age)
print(marks)
```

Python automatically identifies the data type.
"""
    },

    "data types": {
        "keywords": ["data type", "data types", "datatype"],
        "response": """
### Python Data Types

Python has several built-in data types.

1. int - Integer numbers
2. float - Decimal numbers
3. str - Text
4. bool - True or False
5. list - Ordered, changeable collection
6. tuple - Ordered, unchangeable collection
7. dict - Key-value pairs
8. set - Collection of unique values

**Example:**

```python
age = 20
price = 99.5
name = "Pallavi"
is_student = True
```
"""
    },

    "loops": {
        "keywords": ["loop", "loops", "for loop", "while loop"],
        "response": """
### Loops in Python

Loops execute a block of code repeatedly.

**Types of loops:**

1. For loop
2. While loop

**For loop example:**

```python
for i in range(1, 6):
    print(i)
```

**While loop example:**

```python
i = 1

while i <= 5:
    print(i)
    i += 1
```
"""
    },

    "functions": {
        "keywords": ["function", "functions", "def keyword"],
        "response": """
### Functions in Python

A function is a reusable block of code.

We define functions using the `def` keyword.

**Example:**

```python
def greet():
    print("Hello Pallavi!")

greet()
```

**Advantages:**
- Code reusability
- Better organisation
- Easy debugging
- Less repetition
"""
    },

    "java": {
        "keywords": ["java", "java programming"],
        "response": """
### Java Programming

Java is a high-level, object-oriented programming language.

**Features:**
- Platform independent
- Object-oriented
- Secure
- Robust
- Supports multithreading

**Example:**

```java
class Main {
    public static void main(String[] args) {
        System.out.println("Hello World");
    }
}
```
"""
    },

    "artificial intelligence": {
        "keywords": ["artificial intelligence", "what is ai", " ai "],
        "response": """
### Artificial Intelligence

Artificial Intelligence (AI) is a field of computer science that develops systems capable of performing tasks that normally require human intelligence.

**Applications:**
1. Virtual assistants
2. Recommendation systems
3. Image recognition
4. Language processing
5. Robotics

AI is used in many modern industries.
"""
    },

    "machine learning": {
        "keywords": ["machine learning", "ml"],
        "response": """
### Machine Learning

Machine Learning is a branch of Artificial Intelligence.

It allows computers to learn patterns from data and make predictions.

**Types:**

1. Supervised Learning
2. Unsupervised Learning
3. Reinforcement Learning

**Applications:**
- Email spam detection
- Recommendation systems
- Weather prediction
- Image classification
"""
    },

    "data science": {
        "keywords": ["data science", "data scientist"],
        "response": """
### Data Science

Data Science is the process of collecting, analysing and interpreting data.

**Main steps:**

1. Data collection
2. Data cleaning
3. Data analysis
4. Data visualisation
5. Decision making

**Popular tools:**
- Python
- SQL
- Excel
- Power BI
- Pandas
"""
    },

    "oops": {
        "keywords": ["oops", "object oriented programming", "oop"],
        "response": """
### Object-Oriented Programming

OOP is a programming approach based on objects and classes.

**Four main principles:**

1. Encapsulation
2. Inheritance
3. Polymorphism
4. Abstraction

OOP helps organise and reuse code.
"""
    }
}

def normalize(text):
    text = text.lower()
    text = re.sub(r"[^a-z0-9\s]", " ", text)
    return " " + " ".join(text.split()) + " "

def get_response(user_message):
    message = normalize(user_message)

    if any(word in message for word in [
        " hello ", " hi ", " hey ", " good morning ",
        " good afternoon "
    ]):
        return "Hello! 👋 Welcome to Smart Learning Chatbot. Ask me about Python, Java, AI or programming!"

    if " thank " in message or "thanks" in message:
        return "You're welcome! Keep learning and practising. 😊"

    if " who are you " in message or " your name " in message:
        return "I am Smart Learning Chatbot, a rule-based educational assistant built using Python and Streamlit."

    for topic, details in knowledge.items():
        for keyword in details["keywords"]:
            if normalize(keyword) in message:
                return details["response"]

    return """
I couldn't identify that topic yet.

Try asking me:

- What is Python?
- Explain variables.
- What are data types?
- Explain loops.
- What are functions?
- What is Java?
- Explain Artificial Intelligence.
- What is Machine Learning?
- What is Data Science?
- Explain OOP.
"""

# Sidebar
with st.sidebar:
    st.header("📚 Learning Topics")

    for topic in knowledge:
        st.write("• " + topic.title())

    st.divider()

    if st.button("🗑️ Clear Chat"):
        st.session_state.messages = []
        st.session_state.total_questions = 0
        st.rerun()

    if st.button("🔄 Restart Quiz"):
        st.session_state.score = 0
        st.session_state.question_number = 0
        st.session_state.quiz_started = True
        st.session_state.quiz_completed = False
        st.rerun()

# Quiz questions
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

# Tabs
chat_tab, quiz_tab, dashboard_tab = st.tabs(
    ["💬 Chatbot", "🧠 Quiz Mode", "📊 Dashboard"]
)

with chat_tab:
    st.subheader("Ask Your Question")

    for message in st.session_state.messages:
        with st.chat_message(message["role"]):
            st.markdown(message["content"])

    user_input = st.chat_input(
        "Ask about Python, Java, AI or programming..."
    )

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
    st.subheader("🧠 Test Your Knowledge")

    if not st.session_state.quiz_started:
        st.write("Take a quiz to test your programming knowledge.")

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
                st.success("Correct answer! 🎉")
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
    st.subheader("📊 Learning Dashboard")

    col1, col2, col3 = st.columns(3)

    col1.metric("Questions Asked", st.session_state.total_questions)
    col2.metric("Quiz Attempts", st.session_state.quiz_attempts)
    col3.metric("Correct Answers", st.session_state.correct_answers)

    st.divider()

    if st.session_state.quiz_attempts > 0:
        accuracy = (
            st.session_state.correct_answers
            / (
                st.session_state.quiz_attempts
                * len(quiz_questions)
            )
        ) * 100

        st.write(f"Overall quiz accuracy: {accuracy:.1f}%")
        st.progress(min(accuracy / 100, 1.0))
    else:
        st.info("Complete your first quiz to see your performance.")

    st.write("Keep learning and improving every day!")

st.divider()

st.caption(
    "Smart Learning Chatbot | Python | Streamlit"
)
