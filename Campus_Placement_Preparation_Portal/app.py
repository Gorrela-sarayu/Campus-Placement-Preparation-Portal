import streamlit as st
import random
import requests
import time

st.set_page_config(page_title="CampusPrep", page_icon="🎓", layout="wide")

if 'user' not in st.session_state: st.session_state.user = None
if 'users' not in st.session_state: st.session_state.users = {}
if 'page' not in st.session_state: st.session_state.page = "home"
if 'q_index' not in st.session_state: st.session_state.q_index = 0
if 'score' not in st.session_state: st.session_state.score = 0
if 'start_time' not in st.session_state: st.session_state.start_time = None
if 'time_limit' not in st.session_state: st.session_state.time_limit = 600
if 'selected_cat' not in st.session_state: st.session_state.selected_cat = "home"
if 'quiz_no' not in st.session_state: st.session_state.quiz_no = 1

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

def get_one_question(cat, quiz_no, i):
    random.seed(quiz_no * 10000 + i * 137 + len(cat) * 999)
    if cat == "Maths":
        total = random.choice([200, 500, 800, 1000])
        perc = random.choice([10, 20, 25, 40])
        ans = total * perc // 100
        q = f"What is {perc}% of {total}?"
        opts = [str(ans), str(ans+5), str(ans-3), str(ans+10)]
        random.shuffle(opts)
        return (q, opts, opts.index(str(ans)))
    elif cat == "Puzzle":
        return ("Doctor : Hospital :: Teacher : ?", ["School", "Book", "Pen", "Table"], 0)
    elif cat == "Grammar":
        return ("Choose synonym of 'Abandon'?", ["Leave", "Hold", "Keep", "Stay"], 0)
    elif cat == "Technical":
        n = random.randint(2, 100)
        b = bin(n)[2:]
        opts = [b, bin(n+1)[2:], bin(n-1)[2:], bin(n+2)[2:]]
        random.shuffle(opts)
        return (f"What is decimal {n} in binary?", opts, opts.index(b))
    elif cat == "SSC Govt Exam":
        return ("What is the capital of India?", ["Mumbai", "New Delhi", "Chennai", "Kolkata"], 1)
    elif cat == "India GK":
        try:
            data = requests.get("https://opentdb.com/api.php?amount=1&type=multiple", timeout=3).json()
            item = data['results'][0]
            opts = item['incorrect_answers'] + [item['correct_answer']]
            random.shuffle(opts)
            return (item['question'], opts, opts.index(item['correct_answer']))
        except:
            return ("What is the capital of India?", ["Mumbai", "New Delhi", "Chennai", "Kolkata"], 1)

def get_unique_questions(cat, quiz_no):
    return [get_one_question(cat, quiz_no, i) for i in range(30)]

if st.session_state.user is None:
    st.markdown('<div class="header"><h1>🎓 CampusPrep</h1><p>Placement + SSC Preparation Portal</p></div>', unsafe_allow_html=True)
    tab1, tab2 = st.tabs(["Login", "Register"])
    with tab1:
        email = st.text_input("Email", key="l_email")
        pwd = st.text_input("Password", type="password", key="l_pwd
