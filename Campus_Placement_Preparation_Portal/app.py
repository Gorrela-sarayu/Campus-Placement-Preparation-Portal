import streamlit as st

st.set_page_config(page_title="CampusPrep", page_icon="🎓", layout="wide")

st.markdown("""
<style>
.stApp { background-color: #FFFFFF; }
h1, h2, h3 { color: #1A2A6B; }
.stButton>button {
    background-color: #1A2A6B; color: white;
    border-radius: 12px; height: 3em; width: 100%; font-weight: bold;
}
.stButton>button:hover { background-color: #6C2A6D; }
.card {
    background: linear-gradient(135deg, #FFD6E8, #E8F4FF);
    padding: 20px; border-radius: 16px;
    border: 2px solid #6C2A6D; text-align: center; margin: 10px;
}
.header {
    background: #FFD6E8; padding: 15px;
    border-radius: 12px; text-align: center; color: #1A2A6B;
}
</style>
""", unsafe_allow_html=True)

questions_bank = {
    "Technical": [
        ("Python lo list ni ela create chestaru?", ["list()", "[]", "list{}", "new list"], 1),
        ("AI full form enti?", ["Artificial Intelligence", "Auto Internet", "Advanced Item", "Automatic Image"], 0),
        ("DSA full form enti?", ["Data Structures and Algorithms", "Digital System App", "Data Science Algo", "Device Storage Area"], 0),
        ("SQL lo data chudataniki use chese command?", ["GET", "SELECT", "OPEN", "SHOW"], 1),
        ("Binary 1010 decimal lo enti?", ["8", "10", "12", "5"], 1),
    ] * 6,
    "Logical Reasoning": [
        ("2, 4, 8, 16, next enti?", ["20", "32", "24", "18"], 1),
        ("Blood relation: Mother ki brother evaru?", ["Uncle", "Father", "Son", "Husband"], 0),
        ("Odd one out: Apple, Banana, Potato, Mango", ["Potato", "Apple", "Banana", "Mango"], 0),
        ("If CAT = 24, DOG = ?", ["26", "24", "28", "22"], 0),
        ("Series: 5, 10, 20, 40, next?", ["60", "80", "50", "70"], 1),
    ] * 6,
    "Aptitude": [
        ("10% of 200 enti?", ["10", "20", "30", "40"], 1),
        ("2+2*2 enti?", ["8", "6", "4", "10"], 1),
        ("Train 60 kmph ante 1 hour lo?", ["60 km", "30 km", "120 km", "15 km"], 0),
        ("Square root of 144?", ["14", "12", "16", "11"], 1),
        ("Simple interest formula?", ["PRT/100", "P+R+T", "PR+T", "P*T"], 0),
    ] * 6,
    "English Grammar": [
        ("She ___ to school daily.", ["go", "goes", "going", "gone"], 1),
        ("Synonym of Happy?", ["Sad", "Joyful", "Angry", "Tired"], 1),
        ("He is ___ honest boy.", ["a", "an", "the", "no"], 1),
        ("Past tense of Go?", ["Goed", "Went", "Goes", "Going"], 1),
        ("Antonym of Hot?", ["Warm", "Cold", "Heat", "Sun"], 1),
    ] * 6,
    "General Knowledge": [
        ("India capital enti?", ["Mumbai", "New Delhi", "Chennai", "Kolkata"], 1),
        ("First President of India?", ["Dr. APJ Abdul Kalam", "Dr. Rajendra Prasad", "Dr. Radhakrishnan", "VV Giri"], 1),
        ("World largest river?", ["Ganga", "Nile", "Amazon", "Yamuna"], 1),
        ("How many states in India?", ["28", "29", "27", "30"], 0),
        ("Who wrote Ramayana?", ["Vyasa", "Valmiki", "Tulsidas", "Kabir"], 1),
    ] * 6
}

if 'user' not in st.session_state: st.session_state.user = None
if 'users' not in st.session_state: st.session_state.users = {}
if 'page' not in st.session_state: st.session_state.page = "home"
if 'q_index' not in st.session_state: st.session_state.q_index = 0
if 'score' not in st.session_state: st.session_state.score = 0

if st.session_state.user is None:
    st.markdown('<div class="header"><h1>🎓 CampusPrep</h1><p>Placement Preparation Portal</p></div>', unsafe_allow_html=True)
    tab1, tab2 = st.tabs(["Login", "Register"])
    with tab1:
        email = st.text_input("Email", key="l_email")
        pwd = st.text_input("Password", type="password", key="l_pwd")
        if st.button("Login"):
            if email in st.session_state.users and st.session_state.users[email] == pwd:
                st.session_state.user = email; st.rerun()
            else: st.error("Wrong email or password")
        st.write("--- OR ---")
        g = st.text_input("Google Email")
        if st.button("Continue with Google"):
            if g and "@gmail.com" in g:
                st.session_state.user = g; st.rerun()
    with tab2:
        name = st.text_input("Full Name")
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
        st.write("### Choose Category")
        categories = {
            "Technical": "💻 Python, AI, DSA",
            "General Knowledge": "🌍 India GK",
            "English Grammar": "📚 Grammar",
            "Aptitude": "🔢 Maths",
            "Logical Reasoning": "🧩 Puzzle"
        }
        cols = st.columns(3)
        for i, (cat, desc) in enumerate(categories.items()):
            with cols[i % 3]:
                st.markdown(f'<div class="card"><h2>{desc}</h2><p>{cat}</p></div>', unsafe_allow_html=True)
                if st.button(f"Start {cat}", key=cat):
                    st.session_state.selected_cat = cat
                    st.session_state.page = "quiz_list"; st.rerun()

    elif st.session_state.page == "quiz_list":
        cat = st.session_state.selected_cat
        st.write(f"## {cat} - Choose Quiz")
        for q in range(1, 11):
            if st.button(f"Quiz {q} - 30 Questions", key=f"{cat}_{q}"):
                st.session_state.quiz_no = q
                st.session_state.q_index = 0
                st.session_state.score = 0
                st.session_state.page = "quiz"; st.rerun()
        if st.button("Back"): st.session_state.page = "home"; st.rerun()

    elif st.session_state.page == "quiz":
        cat = st.session_state.selected_cat
        qs = questions_bank[cat][:30]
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
            if st.button("Back to Categories"):
                st.session_state.page = "home"; st.rerun()
