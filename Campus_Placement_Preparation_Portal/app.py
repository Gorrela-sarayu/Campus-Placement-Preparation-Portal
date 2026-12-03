import streamlit as st
import random
import time

st.set_page_config(page_title="CampusPrep", page_icon="🎓", layout="wide")

if 'user' not in st.session_state: st.session_state.user = None
if 'users' not in st.session_state: st.session_state.users = {}
if 'page' not in st.session_state: st.session_state.page = "home"
if 'q_index' not in st.session_state: st.session_state.q_index = 0
if 'score' not in st.session_state: st.session_state.score = 0
if 'start_time' not in st.session_state: st.session_state.start_time = None
if 'time_limit' not in st.session_state: st.session_state.time_limit = 600
if 'selected_cat' not in st.session_state: st.session_state.selected_cat = "Technical"
if 'quiz_no' not in st.session_state: st.session_state.quiz_no = 1
if 'results' not in st.session_state: st.session_state.results = []
if 'result_saved' not in st.session_state: st.session_state.result_saved = False

st.markdown("""
<style>
[data-testid="stAppViewContainer"] { background-color: #FFFFFF !important; }
.stApp { background-color: #FFFFFF !important; }
h1, h2, h3 { color: #1A2A6B; }
.stButton>button { background-color: #1A2A6B; color: white; border-radius: 12px; height: 3em; width: 100%; font-weight: bold; }
.card { background: #FFD6E8; padding: 20px; border-radius: 16px; border: 2px solid #6C2A6D; text-align: center; margin: 10px; }
.header { background: #FFD6E8; padding: 15px; border-radius: 12px; text-align: center; color: #1A2A6B; }
.timer-box { background: #1A2A6B; color: white; padding: 12px; border-radius: 12px; text-align: center; font-size: 20px; font-weight: bold; margin-bottom: 10px; }
</style>
""", unsafe_allow_html=True)

TECH_QUESTIONS = [
    ("What is the output of print(2 ** 3)?", ["6", "8", "9", "12"], 1),
    ("Which keyword is used to create a function in Python?", ["fun", "def", "function", "create"], 1),
    ("What does SQL stand for?", ["Structured Query Language", "Simple Query Language", "System Query Language", "Structured Question Language"], 0),
    ("Which data structure uses LIFO?", ["Queue", "Stack", "Array", "Linked List"], 1),
    ("What is the time complexity of Binary Search?", ["O(n)", "O(log n)", "O(n log n)", "O(1)"], 1),
    ("In Java, which keyword is used to inherit a class?", ["extend", "extends", "inherit", "import"], 1),
    ("What is full form of CPU?", ["Central Processing Unit", "Computer Personal Unit", "Central Program Utility", "Central Processing Utility"], 0),
    ("Which protocol is used for secure web browsing?", ["HTTP", "FTP", "HTTPS", "SMTP"], 2),
    ("What is the default port of HTTP?", ["80", "443", "21", "25"], 0),
    ("Which of these is a Python mutable datatype?", ["Tuple", "String", "List", "Int"], 2),
    ("What is an Algorithm?", ["A programming language", "Step-by-step procedure to solve a problem", "A type of computer", "A software"], 1),
    ("Which symbol is used for comments in Python?", ["//", "#", "/*", "--"], 1),
    ("What is the output of len('CampusPrep')?", ["9", "10", "11", "8"], 1),
    ("Which SQL command is used to remove data?", ["GET", "DELETE", "REMOVE", "CLEAR"], 1),
    ("What is a Primary Key in DBMS?", ["Duplicate key", "Unique key that cannot be null", "Foreign key", "Index key"], 1),
    ("Which language is used to style web pages?", ["HTML", "CSS", "SQL", "Python"], 1),
    ("What does HTML stand for?", ["Hyper Text Markup Language", "High Text Machine Language", "Hyperlinks Text Mark Language", "None"], 0),
    ("Which data structure is best for BFS
