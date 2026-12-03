import streamlit as st
import random
st.set_page_config(page_title="Campus Placement Prep")
st.title("Campus Placement Preparation Portal")
st.write("Daily practice for placements")

question_bank = {
    "Technical": [
        {"q": "How do you create a list in Python?", "opt": ["list()", "[]", "{}", "()"], "ans": 1},
        {"q": "Which is the heading tag in HTML?", "opt": ["<head>", "<h1>", "<heading>", "<title>"], "ans": 1},
        {"q": "Which SQL command is used to view data?", "opt": ["GET", "SELECT", "OPEN", "SHOW"], "ans": 1},
    ],
    "General Knowledge": [
        {"q": "Who was the first President of India?", "opt": ["APJ Abdul Kalam", "Rajendra Prasad", "Zakir Husain", "Radhakrishnan"], "ans": 1},
    ],
    "English Grammar": [
        {"q": "She ___ to school daily.", "opt": ["go", "goes", "going", "gone"], "ans": 1},
    ],
    "Aptitude": [
        {"q": "15 + 25 = ?", "opt": ["30", "35", "40", "45"], "ans": 2},
    ],
    "Logical Reasoning": [
        {"q": "Yesterday was Monday, today is?", "opt": ["Sunday", "Monday", "Tuesday", "Wednesday"], "ans": 2},
    ]
}

quiz_type = st.sidebar.selectbox("Choose Quiz Type", list(question_bank.keys()) + ["Mixed Quiz"])
name = st.sidebar.text_input("Enter your name")
if name:
    st.sidebar.write(f"Hi {name}!")

if 'start' not in st.session_state:
    st.session_state.start = False
    st.session_state.qno = 0
    st.session_state.score = 0
    st.session_state.qs = []

if not st.session_state.start:
    if st.button("Start Quiz"):
        if quiz_type == "Mixed Quiz":
            allq = []
            for k in question_bank: allq.extend(question_bank[k])
            random.shuffle(allq)
            st.session_state.qs = allq
        else:
            st.session_state.qs = question_bank[quiz_type][:]
        st.session_state.start = True
        st.session_state.qno = 0
        st.session_state.score = 0
        st.rerun()
else:
    if st.session_state.qno < len(st.session_state.qs):
        q = st.session_state.qs[st.session_state.qno]
        st.write(f"Question {st.session_state.qno+1}: {q['q']}")
        ans = st.radio("Choose answer:", q["opt"])
        if st.button("Next"):
            if q["opt"].index(ans) == q["ans"]:
                st.session_state.score += 1
            st.session_state.qno += 1
            st.rerun()
    else:
        st.success(f"Your Score: {st.session_state.score} / {len(st.session_state.qs)}")
        if st.button("Retake Quiz"):
            st.session_state.start = False
            st.rerun()
