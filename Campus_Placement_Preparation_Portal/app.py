import streamlit as st
import random
import requests

st.set_page_config(page_title="CampusPrep", page_icon="🎓", layout="wide")

st.markdown("""
<style>
.stApp { background-color: #FFFFFF; }
h1, h2, h3 { color: #1A2A6B; }
.stButton>button { background-color: #1A2A6B; color: white; border-radius: 12px; height: 3em; width: 100%; font-weight: bold; }
.card { background: linear-gradient(135deg, #FFD6E8, #E8F4FF); padding: 20px; border-radius: 16px; border: 2px solid #6C2A6D; text-align: center; margin: 10px; }
.header { background: #FFD6E8; padding: 15px; border-radius: 12px; text-align: center; color: #1A2A6B; }
</style>
""", unsafe_allow_html=True)

def get_one_question(cat, quiz_no, i):
    random.seed(quiz_no * 10000 + i * 137 + len(cat) * 999)
    if cat == "Aptitude":
        topic = random.choice(["percentage", "profit", "si", "train", "average"])
        if topic == "percentage":
            total = random.choice([200, 500, 800, 1000, 1500])
            perc = random.choice([10, 20, 25, 40, 60])
            ans = total * perc // 100
            q = f"What is {perc}% of {total}? (SSC)"
        elif topic == "profit":
            cp = random.randint(200, 2000)
            profit_perc = random.choice([10, 20, 25])
            ans = cp + cp * profit_perc // 100
            q = f"CP is Rs.{cp}, Profit is {profit_perc}%. What is SP?"
        elif topic == "si":
            p = random.randint(1000, 10000)
            r = random.choice([5, 8, 10])
            t = random.randint(2, 5)
            ans = p * r * t // 100
            q = f"Find SI: P={p}, R={r}%, T={t} years"
        elif topic == "train":
            speed = random.choice([40, 60, 72, 90])
            time = random.randint(2, 6)
            ans = speed * time
            q = f"A train runs at {speed} kmph for {time} hours. Find distance?"
        else:
            a = random.randint(10, 50)
            b = random.randint(10, 50)
            ans = (a + b) // 2
            q = f"What is the average of {a} and {b}?"
        opts = [str(ans), str(ans+5), str(ans-3), str(ans+10)]
        random.shuffle(opts)
        return (q, opts, opts.index(str(ans)))

    elif cat == "Logical Reasoning":
        topic = random.choice(["series", "coding", "analogy", "blood"])
        if topic == "series":
            s = random.randint(5, 50)
            d = random.randint(3, 15)
            ser = [s+d*x for x in range(5)]
            ans = s+d*5
            q = f"Find next: {ser} ? (SSC Series)"
            opts = [str(ans), str(ans+5), str(ans-2), str(ans+10)]
            random.shuffle(opts)
            return (q, opts, opts.index(str(ans)))
        elif topic == "coding":
            word = random.choice(["CAT", "DOG", "BAT", "HEN"])
            code = ''.join([chr(ord(c)+1) for c in word])
            q = f"If CAT = DBU, then {word} = ? (Coding)"
            opts = [code, word, code+"A", "XYZ"]
            random.shuffle(opts)
            return (q, opts, opts.index(code))
        elif topic == "analogy":
            return ("Doctor : Hospital :: Teacher : ?", ["School", "Book", "Pen", "Table"], 0)
        else:
            return ("Mother's brother is known as?", ["Uncle", "Father", "Son", "Brother"], 0)

    elif cat == "English Grammar":
        topic = random.choice(["idiom", "synonym", "antonym", "error"])
        if topic == "idiom":
            idioms = [("Piece of cake", "Very easy"), ("Once in a blue moon", "Rarely")]
            idm, mean = random.choice(idioms)
            q = f"What is the meaning of idiom '{idm}'? (SSC)"
            opts = [mean, "Very hard", "Always", "Never"]
            random.shuffle(opts)
            return (q, opts, opts.index(mean))
        elif topic == "synonym":
            return ("Choose synonym of 'Abandon'?", ["Leave", "Hold", "Keep", "Stay"], 0)
        elif topic == "antonym":
            return ("Choose antonym of 'Victory'?", ["Defeat", "Win", "Success", "Prize"], 0)
        else:
            return ("Spot the error: She don't like tea.", ["She", "don't", "like", "tea"], 1)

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
        qs = []
        for i in range(30):
            c = cats[i % 4]
            qs.append(get_one_question(c, quiz_no, i))
        return qs
    else:
        return [get_one_question(cat, quiz_no, i) for i in range(30)]

if 'user' not in st.session_state: st.session_state.user = None
if 'users' not in st.session_state: st.session_state.users = {}
if 'page' not in st.session_state: st.session_state.page = "home"
if 'q_index' not in st.session_state: st.session_state.q_index = 0
if 'score' not in st.session_state: st.session_state.score = 0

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
        st.write(f"## {cat} - Choose Quiz (100+)")
        for q in range(1, 101):
            if st.button(f"Quiz {q} - 30 Unique Questions", key=f"{cat}_{q}"):
                st.session_state.quiz_no = q
                st.session_state.q_index = 0
                st.session_state.score = 0
                st.session_state.page = "quiz"; st.rerun()
        if st.button("Back"): st.session_state.page = "home"; st.rerun()

    elif st.session_state.page == "quiz":
        cat = st.session_state.selected_cat
        qs = get_unique_questions(cat, st.session_state.quiz_no)
        idx = st.session_state.q_index
        if idx < len(qs):
            st.progress((idx+1)/len(qs))
            st.write(f"Question {idx+1} / 30 | Score: {st.session_state.score}")
            q, opts, ans = qs[idx]
            st.write(f"### {q}")
            choice = st.radio("Choose answer:", opts, key=f"q{idx}")
            if st.button("Next"):
                if opts.index(choice) == ans:
                    st.session_state.score += 1
                st.session_state.q_index += 1
                st.rerun()
        else:
            st.success(f"Quiz Complete! Score: {st.session_state.score} / 30")
            st.balloons()
            if st.button(f"Start Next Quiz {st.session_state.quiz_no+1}"):
                st.session_state.quiz_no += 1
                st.session_state.q_index = 0
                st.session_state.score = 0
                st.rerun()
            if st.button("Back"): st.session_state.page = "home"; st.rerun()
