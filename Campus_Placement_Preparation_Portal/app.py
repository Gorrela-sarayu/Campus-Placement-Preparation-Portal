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

# Unique backgrounds for each category
bg_images = {
    "Technical": "https://images.unsplash.com/photo-1518770660439-4636190af475?w=1600&auto=format&fit=crop",
    "Aptitude": "https://images.unsplash.com/photo-1635372722656-389f87a941b7?w=1600&auto=format&fit=crop",
    "Logical Reasoning": "https://images.unsplash.com/photo-1606092195730-5d7b9af1efc5?w=1600&auto=format&fit=crop",
    "English Grammar": "https://images.unsplash.com/photo-1457369804613-52c61a468e7d?w=1600&auto=format&fit=crop",
    "General Knowledge": "https://images.unsplash.com/photo-1526778548025-fa2f459cd5c1?w=1600&auto=format&fit=crop",
    "SSC Full Mock": "https://images.unsplash.com/photo-1434030216411-0b793f4b4173?w=1600&auto=format&fit=crop",
    "home": ""
}

cat = st.session_state.selected_cat
if st.session_state.page == "home" or cat == "home":
    bg_css = "background-color: #FFFFFF;"
    overlay_color = "#FFFFFF"
else:
    img = bg_images.get(cat, "")
    bg_css = f"background-image: url('{img}'); background-size: cover; background-attachment: fixed; background-position: center;"
    overlay_color = "rgba(255,255,255,0.90)"

st.markdown(f"""
<style>
[data-testid="stAppViewContainer"] {{ {bg_css} }}
[data-testid="stAppViewContainer"]::before {{
    content: "";
    position: fixed;
    top: 0; left: 0; right: 0; bottom: 0;
    background: {overlay_color};
    z-index: -1;
}}
.stApp {{ background: transparent !important; }}
h1, h2, h3 {{ color: #1A2A6B; }}
.stButton>button {{ background-color: #1A2A6B; color: white; border-radius: 12px; height: 3em; width: 100%; font-weight: bold; }}
.card {{ background: rgba(255,255,255,0.94); padding: 20px; border-radius: 16px; border: 2px solid #6C2A6D; text-align: center; margin: 10px; }}
.header {{ background: #FFD6E8; padding: 15px; border-radius: 12px; text-align: center; color: #1A2A6B; }}
.timer-box {{ background: #1A2A6B; color: white; padding: 12px; border-radius: 12px; text-align: center; font-size: 20px; font-weight: bold; margin-bottom: 10px; }}
</style>
""", unsafe_allow_html=True)

def get_one_question(cat, quiz_no, i):
    random.seed(quiz_no * 10000 + i * 137 + len(cat) * 999)
    if cat == "Aptitude":
        total = random.choice([200, 500, 800, 1000])
        perc = random.choice([10, 20, 25, 40])
        ans = total * perc // 100
        q = f"What is {perc}% of {total}? (SSC)"
        opts = [str(ans), str(ans+5), str(ans-3), str(ans+10)]
        random.shuffle(opts)
        return (q, opts, opts.index(str(ans)))
    elif cat == "Logical Reasoning":
        return ("Doctor : Hospital :: Teacher : ?", ["School", "Book", "Pen", "Table"], 0)
    elif cat == "English Grammar":
        return ("Choose synonym of 'Abandon'?", ["Leave", "Hold", "Keep", "Stay"], 0)
    elif cat == "Technical":
        n = random.randint(2, 100)
        b = bin(n)[2:]
        opts = [b, bin(n+1)[2:], bin(n-1)[2:], bin(n+2)[2:]]
        random.shuffle(opts)
        return (f"What is decimal {n} in binary?", opts, opts.index(b))
    elif cat == "General Knowledge":
        try:
            data = requests.get("https://opentdb.com/api.php?amount=1&type=multiple", timeout=3).json()
            item = data['results'][0]
            opts = item['incorrect_answers'] + [item['correct_answer']]
            random.shuffle(opts)
            return (item['question'], opts, opts.index(item['correct_answer']))
        except:
            return ("What is the capital of India?", ["Mumbai", "New Delhi", "Chennai", "Kolkata"], 1)

def get_unique_questions(cat, quiz_no):
    if cat == "SSC Full Mock":
        cats = ["Aptitude", "Logical Reasoning", "English Grammar", "General Knowledge"]
        return [get_one_question(cats[i % 4], quiz_no, i) for i in range(30)]
    else:
        return [get_one_question(cat, quiz_no, i) for i in range(30)]

if st.session_state.user is None:
    st.markdown('<div class="header"><h1>🎓 CampusPrep</h1><p>Placement + SSC Preparation Portal</p></div>', unsafe_allow_html=True)
    tab1, tab2 = st.tabs(["Login", "Register"])
    with tab1:
        email = st.text_input("Email", key="l_email")
        pwd = st.text_input("Password", type="password", key="l_pwd")
        if st.button("Login"):
            if email in st.session_state.users and st.session_state.users[email] == pwd:
                st.session_state.user = email; st.rerun()
            else: st.error("Wrong email or password")
        g = st.text_input("Google Email")
        if st.button("Continue with Google"):
            if g and "@gmail.com" in g:
                st.session_state.user = g; st.rerun()
    with tab2:
        email = st.text_input("Email", key="r_email")
        pwd = st.text_input("Password", type="password", key="r_pwd")
        if st.button("Register"):
            if email and pwd:
                st.session_state.users[email] = pwd
                st.session_state.user = email; st.rerun()
else:
    st.markdown(f'<div class="header"><h2>🎓 CampusPrep</h2><p>{st.session_state.user}</p></div>', unsafe_allow_html=True)
    if st.button("Logout"):
        st.session_state.user = None; st.rerun()

    if st.session_state.page == "home":
        st.session_state.selected_cat = "home"
        st.write("### Campus Placement Preparation")
        categories = ["Technical", "Aptitude", "Logical Reasoning", "English Grammar", "General Knowledge"]
        cols = st.columns(3)
        for i, cat in enumerate(categories):
            with cols[i % 3]:
                st.markdown(f'<div class="card"><h2>{cat}</h2><p>100+ Quizzes</p></div>', unsafe_allow_html=True)
                if st.button(f"Start {cat}", key=cat):
                    st.session_state.selected_cat = cat
                    st.session_state.page = "quiz_list"; st.rerun()
        st.write("### SSC / Govt Exams Preparation")
        st.markdown('<div class="card"><h2>SSC Full Mock</h2><p>Aptitude + Reasoning + English + GK</p></div>', unsafe_allow_html=True)
        if st.button("Start SSC Full Mock", key="ssc"):
            st.session_state.selected_cat = "SSC Full Mock"
            st.session_state.page = "quiz_list"; st.rerun()

    elif st.session_state.page == "quiz_list":
        cat = st.session_state.selected_cat
        # Back arrow on quiz list page
        if st.button("⬅ Back to Home"):
            st.session_state.page = "home"; st.rerun()
        st.write(f"## {cat} - Choose Quiz (100+)")
        for q in range(1, 101):
            col1, col2 = st.columns(2)
            with col1:
                if st.button(f"Quiz {q} - 10 Mins Mode", key=f"{cat}_{q}_10"):
                    st.session_state.quiz_no = q
                    st.session_state.q_index = 0
                    st.session_state.score = 0
                    st.session_state.time_limit = 600
                    st.session_state.start_time = time.time()
                    st.session_state.page = "quiz"; st.rerun()
            with col2:
                if st.button(f"Quiz {q} - 5 Mins Speed", key=f"{cat}_{q}_5"):
                    st.session_state.quiz_no = q
                    st.session_state.q_index = 0
                    st.session_state.score = 0
                    st.session_state.time_limit = 300
                    st.session_state.start_time = time.time()
                    st.session_state.page = "quiz"; st.rerun()

    elif st.session_state.page == "quiz":
        cat = st.session_state.selected_cat
        qs = get_unique_questions(cat, st.session_state.quiz_no)
        idx = st.session_state.q_index
        elapsed = time.time() - st.session_state.start_time
        remaining = st.session_state.time_limit - elapsed

        # Top bar: Back arrow + Timer always visible
        top_col1, top_col2 = st.columns([1, 4])
        with top_col1:
            if st.button("⬅ Back"):
                st.session_state.page = "quiz_list"; st.rerun()
        with top_col2:
            if remaining <= 0:
                st.markdown('<div class="timer-box">⏰ Time Up!</div>', unsafe_allow_html=True)
                st.session_state.q_index = 30
                st.rerun()
            else:
                mins = int(remaining // 60)
                secs = int(remaining % 60)
                st.markdown(f'<div class="timer-box">⏰ Time Left: {mins:02d}:{secs:02d} | {cat} | Score: {st.session_state.score}</div>', unsafe_allow_html=True)
                st.progress(remaining / st.session_state.time_limit)

        if idx < len(qs):
            st.write(f"Question {idx+1} / 30")
            q, opts, ans = qs[idx]
            st.write(f"### {q}")
            choice = st.radio("Choose answer:", opts, key=f"q{idx}")
            if st.button("Next ➡"):
                if opts.index(choice) == ans:
                    st.session_state.score += 1
                st.session_state.q_index += 1
                st.rerun()
            time.sleep(1)
            st.rerun()
        else:
            st.success(f"Quiz Complete! Score: {st.session_state.score} / 30")
            st.balloons()
            if st.button("⬅ Back to Home"): st.session_state.page = "home"; st.rerun()
