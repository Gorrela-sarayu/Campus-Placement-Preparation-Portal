import streamlit as st
st.set_page_config(page_title="CampusPrep", page_icon="🎓", layout="wide")
st.markdown("""
<style>
    #MainMenu {visibility: hidden;}
    header {visibility: hidden;}
    footer {visibility: hidden;}
    #stDecoration {display: none;}
    .stDeployButton {display: none;}
    [data-testid="stAppDeployButton"] {display: none;}
    [data-testid="stToolbar"] {display: none;}
    [data-testid="stDecoration"] {display: none;}
    [data-testid="stStatusWidget"] {display: none;}
    [data-testid="stAppManageButton"] {display: none;}
</style>
""", unsafe_allow_html=True)
import random
import time
if 'user' not in st.session_state:
    st.session_state.user = None
if 'users' not in st.session_state:
    st.session_state.users = {}
if 'page' not in st.session_state:
    st.session_state.page = "home"
if 'q_index' not in st.session_state:
    st.session_state.q_index = 0
if 'score' not in st.session_state:
    st.session_state.score = 0
if 'start_time' not in st.session_state:
    st.session_state.start_time = None
if 'time_limit' not in st.session_state:
    st.session_state.time_limit = 600
if 'selected_cat' not in st.session_state:
    st.session_state.selected_cat = "Technical"
if 'quiz_no' not in st.session_state:
    st.session_state.quiz_no = 1
if 'results' not in st.session_state:
    st.session_state.results = []
if 'result_saved' not in st.session_state:
    st.session_state.result_saved = False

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

def get_technical_question(quiz_no, i):
    seed = quiz_no * 10000 + i * 137
    random.seed(seed)
    templates = []
    a = random.randint(2, 9)
    b = random.randint(2, 5)
    templates.append((f"What is the output of print({a} ** {b})?", [str(a+b), str(a*b), str(a**b), str(a**b+1)], str(a**b)))
    words = ["CampusPrep", "Python", "Placement", "Success", "Student", "Coding", "Quiz", "India", "Future", "Dream"]
    w = random.choice(words)
    templates.append((f"What is the output of len('{w}')?", [str(len(w)-1), str(len(w)), str(len(w)+1), str(len(w)+2)], str(len(w))))
    n = random.randint(2, 200)
    b_bin = bin(n)[2:]
    templates.append((f"What is decimal {n} in binary?", [b_bin, bin(n+1)[2:], bin(n-1)[2:], bin(n+2)[2:]], b_bin))
    x = random.randint(10, 99)
    y = random.randint(2, 9)
    templates.append((f"What is the output of print({x} % {y})?", [str(x%y), str(x//y), str(x+y), str(x-y)], str(x%y)))
    sql_topics = [
        ("Which SQL command is used to remove data?", ["GET", "DELETE", "REMOVE", "CLEAR"], "DELETE"),
        ("Which SQL command creates a table?", ["CREATE TABLE", "MAKE TABLE", "NEW TABLE", "ADD TABLE"], "CREATE TABLE"),
        ("Which SQL command is used to select data?", ["SELECT", "GET", "OPEN", "SHOW"], "SELECT"),
        ("Which SQL command is used to update data?", ["UPDATE", "CHANGE", "EDIT", "SET"], "UPDATE"),
        ("Which SQL command is used to insert data?", ["INSERT INTO", "ADD", "PUT", "ENTER"], "INSERT INTO"),
    ]
    templates.append(random.choice(sql_topics))
    dsa_topics = [
        ("What is the time complexity of Binary Search?", ["O(n)", "O(log n)", "O(n log n)", "O(1)"], "O(log n)"),
        ("What is the time complexity of Linear Search?", ["O(log n)", "O(n)", "O(1)", "O(n^2)"], "O(n)"),
        ("Which data structure uses LIFO?", ["Queue", "Stack", "Array", "Linked List"], "Stack"),
        ("Which data structure uses FIFO?", ["Stack", "Queue", "Tree", "Graph"], "Queue"),
        ("Which sorting algorithm is fastest on average?", ["Bubble Sort", "Quick Sort", "Selection Sort", "Insertion Sort"], "Quick Sort"),
    ]
    templates.append(random.choice(dsa_topics))
    py_topics = [
        ("Which keyword is used to create a function in Python?", ["fun", "def", "function", "create"], "def"),
        ("Which keyword is used to create a class in Python?", ["class", "struct", "object", "def"], "class"),
        ("Which keyword is used to stop a loop in Python?", ["stop", "break", "exit", "end"], "break"),
        ("Which symbol is used for comments in Python?", ["//", "#", "/*", "--"], "#"),
        ("Which function converts string to integer in Python?", ["int()", "str()", "num()", "chr()"], "int()"),
    ]
    templates.append(random.choice(py_topics))
    cs_topics = [
        ("What is full form of CPU?", ["Central Processing Unit", "Computer Personal Unit", "Central Program Utility", "Central Processing Utility"], "Central Processing Unit"),
        ("Full form of LAN?", ["Local Area Network", "Large Area Network", "Local Access Network", "Long Area Network"], "Local Area Network"),
        ("What is full form of API?", ["Application Programming Interface", "Application Process Interface", "Advanced Programming Interface", "Application Program Internet"], "Application Programming Interface"),
        ("What is full form of DSA?", ["Data Structures and Algorithms", "Digital System Architecture", "Data System Application", "Direct System Algorithm"], "Data Structures and Algorithms"),
        ("What is OOP full form?", ["Object Oriented Programming", "Object Only Program", "Online Object Program", "Object Oriented Process"], "Object Oriented Programming"),
    ]
    templates.append(random.choice(cs_topics))
    web_topics = [
        ("Which language is used to style web pages?", ["HTML", "CSS", "SQL", "Python"], "CSS"),
        ("Which tag creates a link in HTML?", ["<link>", "<a>", "<href>", "<url>"], "<a>"),
        ("Which tag is used for heading in HTML?", ["<head>", "<h1>", "<heading>", "<title>"], "<h1>"),
        ("What does HTML stand for?", ["Hyper Text Markup Language", "High Text Machine Language", "Hyperlinks Text Mark Language", "None"], "Hyper Text Markup Language"),
        ("Which protocol is used for secure web browsing?", ["HTTP", "FTP", "HTTPS", "SMTP"], "HTTPS"),
    ]
    templates.append(random.choice(web_topics))
    misc_topics = [
        ("In Java, which keyword is used to inherit a class?", ["extend", "extends", "inherit", "import"], "extends"),
        ("Which is not an Operating System?", ["Windows", "Linux", "Android", "Photoshop"], "Photoshop"),
        ("Which protocol is used to send emails?", ["HTTP", "FTP", "SMTP", "TCP"], "SMTP"),
        ("What is Git used for?", ["Designing", "Version Control", "Coding", "Testing"], "Version Control"),
        ("Which is a NoSQL database?", ["MySQL", "MongoDB", "Oracle", "PostgreSQL"], "MongoDB"),
    ]
    templates.append(random.choice(misc_topics))
    chosen = templates[i % len(templates)]
    q_text, opts, correct = chosen
    opts_copy = opts.copy()
    random.shuffle(opts_copy)
    return (q_text, opts_copy, opts_copy.index(str(correct)))

def get_q(cat, quiz_no, i):
    if cat == "Technical":
        return get_technical_question(quiz_no, i)
    elif cat == "Maths":
        random.seed(quiz_no * 20000 + i * 251)
        total = random.choice([100, 200, 300, 400, 500, 600, 800, 1000, 1200, 1500])
        perc = random.choice([5, 10, 15, 20, 25, 30, 40, 50, 60, 75])
        ans = total * perc // 100
        opts = [str(ans), str(ans+5), str(ans-3), str(ans+10)]
        random.shuffle(opts)
        return (f"What is {perc}% of {total}?", opts, opts.index(str(ans)))
    elif cat == "Puzzle":
        random.seed(quiz_no * 30000 + i * 311)
        puzzles = [
            ("Doctor : Hospital :: Teacher : ?", ["School", "Book", "Pen", "Table"], 0),
            ("Book : Pages :: Wall : ?", ["Bricks", "Paint", "Cement", "Door"], 0),
            ("What comes next: 2, 4, 8, 16, ?", ["20", "24", "32", "18"], 2),
            ("Odd one out: Apple, Banana, Potato, Mango", ["Apple", "Banana", "Potato", "Mango"], 2),
            ("Bird : Nest :: Spider : ?", ["Web", "Tree", "Egg", "Fly"], 0),
            ("What comes next: 5, 10, 20, 40, ?", ["50", "60", "80", "45"], 2),
        ]
        q, opts, ans = random.choice(puzzles)
        opts_copy = opts.copy()
        correct = opts_copy[ans]
        random.shuffle(opts_copy)
        return (q, opts_copy, opts_copy.index(correct))
    elif cat == "Grammar":
        random.seed(quiz_no * 40000 + i * 401)
        grammars = [
            ("Choose synonym of 'Abandon'?", ["Leave", "Hold", "Keep", "Stay"], 0),
            ("Choose antonym of 'Brave'?", ["Coward", "Strong", "Bold", "Hero"], 0),
            ("He ___ to school daily.", ["go", "goes", "going", "gone"], 1),
            ("She ___ a teacher.", ["is", "are", "am", "be"], 0),
            ("Choose synonym of 'Happy'?", ["Sad", "Joyful", "Angry", "Tired"], 1),
            ("Choose antonym of 'Hot'?", ["Warm", "Cold", "Boil", "Sun"], 1),
            ("They ___ playing cricket.", ["is", "are", "am", "be"], 1),
            ("Choose synonym of 'Fast'?", ["Slow", "Quick", "Late", "Stop"], 1),
        ]
        q, opts, ans = random.choice(grammars)
        opts_copy = opts.copy()
        correct = opts_copy[ans]
        random.shuffle(opts_copy)
        return (q, opts_copy, opts_copy.index(correct))
    elif cat == "SSC Govt Exam":
        random.seed(quiz_no * 50000 + i * 421)
        ssc_qs = [
            ("What is the capital of India?", ["Mumbai", "New Delhi", "Chennai", "Kolkata"], 1),
            ("Who is known as Missile Man of India?", ["APJ Abdul Kalam", "CV Raman", "Vikram Sarabhai", "Homi Bhabha"], 0),
            ("What is the currency of India?", ["Dollar", "Rupee", "Euro", "Pound"], 1),
            ("In which year did India get independence?", ["1945", "1947", "1950", "1952"], 1),
            ("What is the largest state in India?", ["Madhya Pradesh", "Maharashtra", "Rajasthan", "UP"], 2),
            ("Who wrote the Indian Constitution?", ["Dr. B R Ambedkar", "Jawaharlal Nehru", "Sardar Patel", "Subhash Chandra Bose"], 0),
            ("What is the national bird of India?", ["Peacock", "Eagle", "Parrot", "Owl"], 0),
            ("How many states are there in India?", ["28", "29", "30", "36"], 0),
        ]
        q, opts, ans = random.choice(ssc_qs)
        opts_copy = opts.copy()
        correct = opts_copy[ans]
        random.shuffle(opts_copy)
        return (q, opts_copy, opts_copy.index(correct))
    else:
        random.seed(quiz_no * 60000 + i * 431)
        gk_qs = [
            ("What is the capital of India?", ["Mumbai", "New Delhi", "Chennai", "Kolkata"], 1),
            ("What is the capital of Andhra Pradesh?", ["Hyderabad", "Amaravati", "Vijayawada", "Visakhapatnam"], 1),
            ("What is the capital of Japan?", ["Seoul", "Tokyo", "Beijing", "Bangkok"], 1),
            ("Who is the Prime Minister of India?", ["Narendra Modi", "Rahul Gandhi", "Amit Shah", "Arvind Kejriwal"], 0),
            ("What is the largest ocean?", ["Atlantic", "Indian", "Pacific", "Arctic"], 2),
        ]
        q, opts, ans = random.choice(gk_qs)
        opts_copy = opts.copy()
        correct = opts_copy[ans]
        random.shuffle(opts_copy)
        return (q, opts_copy, opts_copy.index(correct))

if st.session_state.user is None:
    st.markdown('<div class="header"><h1>🎓 CampusPrep</h1><p>Placement + SSC Preparation Portal</p></div>', unsafe_allow_html=True)
    tab1, tab2 = st.tabs(["Login", "Register"])
    with tab1:
        email = st.text_input("Email", key="l_email")
        pwd = st.text_input("Password", type="password", key="l_pwd")
        if st.button("Login"):
            if email in st.session_state.users and st.session_state.users[email] == pwd:
                st.session_state.user = email
                st.rerun()
            else:
                st.error("Wrong email or password")
        g = st.text_input("Google Email")
        if st.button("Continue with Google"):
            if g and "@gmail.com" in g:
                st.session_state.user = g
                st.rerun()
    with tab2:
        email = st.text_input("Email", key="r_email")
        pwd = st.text_input("Password", type="password", key="r_pwd")
        if st.button("Register"):
            if email and pwd:
                st.session_state.users[email] = pwd
                st.session_state.user = email
                st.rerun()
else:
    st.markdown(f'<div class="header"><h2>🎓 CampusPrep</h2><p>{st.session_state.user}</p></div>', unsafe_allow_html=True)
    col_m1, col_m2, col_m3, col_m4 = st.columns(4)
    with col_m1:
        if st.button("🏠 Home"):
            st.session_state.page = "home"
            st.rerun()
    with col_m2:
        if st.button("📊 Dashboard"):
            st.session_state.page = "dashboard"
            st.rerun()
    with col_m3:
        if st.button("🏆 Results"):
            st.session_state.page = "results"
            st.rerun()
    with col_m4:
        if st.button("Logout"):
            st.session_state.user = None
            st.session_state.page = "home"
            st.rerun()

    if st.session_state.page == "dashboard":
        st.write("## 📊 Dashboard")
        my_results = [r for r in st.session_state.results if r["user"] == st.session_state.user]
        if len(my_results) == 0:
            st.info("No quiz completed yet! Go to Home and start a quiz.")
        else:
            total_quizzes = len(my_results)
            avg_perc = sum([r["percentage"] for r in my_results]) / total_quizzes
            best_perc = max([r["percentage"] for r in my_results])
            total_score = sum([r["score"] for r in my_results])
            total_questions = sum([r["total"] for r in my_results])
            c1, c2, c3, c4 = st.columns(4)
            c1.metric("Quizzes Done", total_quizzes)
            c2.metric("Average %", f"{avg_perc:.1f}%")
            c3.metric("Best %", f"{best_perc:.1f}%")
            c4.metric("Total Score", f"{total_score}/{total_questions}")
            st.subheader("Overall Progress")
            st.progress(avg_perc / 100)
            st.write(f"{avg_perc:.1f}%")
            st.subheader("Category Wise Progress")
            cats = list(set([r["category"] for r in my_results]))
            for cat_name in cats:
                cat_res = [r for r in my_results if r["category"] == cat_name]
                cat_avg = sum([r["percentage"] for r in cat_res]) / len(cat_res)
                st.write(f"{cat_name}: {cat_avg:.1f}% ({len(cat_res)} quizzes)")
                st.progress(cat_avg / 100)

    elif st.session_state.page == "results":
        st.write("## 🏆 Quiz Results")
        my_results = [r for r in st.session_state.results if r["user"] == st.session_state.user]
        if len(my_results) == 0:
            st.info("No results yet!")
        else:
            for i, r in enumerate(my_results, 1):
                st.write(f"### Quiz {i}: {r['category']} - Quiz {r['quiz_no']}")
                st.write(f"Score: {r['score']} / {r['total']}")
                st.write(f"Percentage: {r['percentage']:.1f}%")
                st.write(f"Mode: {r['mode']}")
                st.progress(r["percentage"] / 100)
                if r["percentage"] >= 80:
                    st.success("Excellent!")
                elif r["percentage"] >= 50:
                    st.info("Good! Keep it up")
                else:
                    st.warning("Try again!")
                st.write("---")

    elif st.session_state.page == "home":
        st.write("### Choose Category")
        categories = [
            ("💻 Technical", "Software - Python, Java, AI, DSA, SQL", "Technical"),
            ("🏛️ SSC Govt Exam", "CGL, CHSL, GD, MTS, Steno", "SSC Govt Exam"),
            ("🌍 India GK", "General Knowledge", "India GK"),
            ("📚 Grammar", "English Grammar", "Grammar"),
            ("🔢 Maths", "Aptitude", "Maths"),
            ("🧩 Puzzle", "Logical Reasoning", "Puzzle")
        ]
        cols = st.columns(3)
        for i, (title, subtitle, cat_key) in enumerate(categories):
            with cols[i % 3]:
                st.markdown(f'<div class="card"><h2>{title}</h2><p>{subtitle}</p></div>', unsafe_allow_html=True)
                if st.button(f"Start {title}", key=cat_key):
                    st.session_state.selected_cat = cat_key
                    st.session_state.page = "quiz_list"
                    st.rerun()

    elif st.session_state.page == "quiz_list":
        cat = st.session_state.selected_cat
        if st.button("⬅ Back to Home"):
            st.session_state.page = "home"
            st.rerun()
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
                    st.session_state.result_saved = False
                    st.session_state.page = "quiz"
                    st.rerun()
            with col2:
                if st.button(f"Quiz {q} - 5 Mins Speed", key=f"{cat}_{q}_5"):
                    st.session_state.quiz_no = q
                    st.session_state.q_index = 0
                    st.session_state.score = 0
                    st.session_state.time_limit = 300
                    st.session_state.start_time = time.time()
                    st.session_state.result_saved = False
                    st.session_state.page = "quiz"
                    st.rerun()

    elif st.session_state.page == "quiz":
        cat = st.session_state.selected_cat
        qs = [get_q(cat, st.session_state.quiz_no, i) for i in range(30)]
        idx = st.session_state.q_index
        elapsed = time.time() - st.session_state.start_time
        remaining = st.session_state.time_limit - elapsed
        if st.button("⬅ Back"):
            st.session_state.page = "quiz_list"
            st.rerun()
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
            st.progress((idx) / 30)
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
            percentage = (st.session_state.score / 30) * 100
            mode = "10 Mins" if st.session_state.time_limit == 600 else "5 Mins Speed"
            if not st.session_state.result_saved:
                st.session_state.results.append({
                    "user": st.session_state.user,
                    "category": cat,
                    "quiz_no": st.session_state.quiz_no,
                    "score": st.session_state.score,
                    "total": 30,
                    "percentage": percentage,
                    "mode": mode
                })
                st.session_state.result_saved = True
            st.success(f"Quiz Complete! Score: {st.session_state.score} / 30")
            st.write(f"Percentage: {percentage:.1f}%")
            st.progress(percentage / 100)
            st.balloons()
            if st.button("⬅ Back to Home"):
                st.session_state.page = "home"
                st.rerun()
            if st.button("📊 Go to Dashboard"):
                st.session_state.page = "dashboard"
                st.rerun()
