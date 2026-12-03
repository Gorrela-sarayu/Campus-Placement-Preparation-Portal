import streamlit as st

st.set_page_config(page_title="Quiz App", page_icon="🧠", layout="wide")

# SESSION STATE
if 'category' not in st.session_state:
    st.session_state.category = None
if 'q_index' not in st.session_state:
    st.session_state.q_index = 0
if 'score' not in st.session_state:
    st.session_state.score = 0
if 'results' not in st.session_state:
    st.session_state.results = []
if 'page' not in st.session_state:
    st.session_state.page = "home"

quizzes = {
    "Technical": [
        ("What is decimal 83 in binary?", ["1010011", "1010101", "1010010", "1011011"], "1010011"),
        ("Python lo list ni ela create chestaru?", ["list()", "create list", "both", "none"], "list()"),
        ("HTML full form enti?", ["Hyper Text Markup Language", "High Text Machine Language", "Hyperlinks Text Mark Language", "None"], "Hyper Text Markup Language"),
    ],
    "Maths": [
        ("2 + 2 = ?", ["3", "4", "5", "6"], "4"),
        ("10 x 5 = ?", ["40", "45", "50", "55"], "50"),
        ("15 + 25 = ?", ["30", "35", "40", "45"], "40"),
    ],
    "Grammar": [
        ("He ___ to school daily.", ["go", "goes", "going", "gone"], "goes"),
        ("She ___ a teacher.", ["is", "are", "am", "be"], "is"),
    ],
    "India GK": [
        ("India capital enti?", ["Delhi", "Mumbai", "Chennai", "Kolkata"], "Delhi"),
        ("India lo states enni?", ["28", "29", "30", "32"], "28"),
    ],
    "Puzzle": [
        ("What comes next: 1, 2, 4, 7, ?", ["10", "11", "12", "13"], "11"),
        ("Odd one out: Apple, Banana, Potato, Mango", ["Apple", "Banana", "Potato", "Mango"], "Potato"),
    ],
    "SSC Govt Exam": [
        ("SSC full form?", ["Staff Selection Commission", "State Selection Commission", "Staff Service Commission", "None"], "Staff Selection Commission"),
    ]
}

# SIDEBAR MENU
st.sidebar.title("🧠 Quiz App")
menu = st.sidebar.radio("Menu", ["Home", "Dashboard", "Results"])

if menu == "Home":
    st.session_state.page = "home"
elif menu == "Dashboard":
    st.session_state.page = "dashboard"
elif menu == "Results":
    st.session_state.page = "results"

# DASHBOARD PAGE
if st.session_state.page == "dashboard":
    st.title("📊 Dashboard")
    st.write("Nee motham progress ikkada kanipisthundi!")

    if len(st.session_state.results) == 0:
        st.info("Inka ye quiz complete cheyyaledu! Home ki velli quiz start cheyyi.")
    else:
        total = len(st.session_state.results)
        avg = sum([r["percentage"] for r in st.session_state.results]) / total
        best = max([r["percentage"] for r in st.session_state.results])

        col1, col2, col3 = st.columns(3)
        col1.metric("Total Quizzes", total)
        col2.metric("Average %", f"{avg:.1f}%")
        col3.metric("Best Score %", f"{best:.1f}%")

        st.subheader("Overall Progress")
        st.progress(avg / 100)
        st.write(f"{avg:.1f}% Complete")

        st.subheader("Category Wise Progress")
        for cat in quizzes.keys():
            cat_results = [r for r in st.session_state.results if r["category"] == cat]
            if cat_results:
                cat_avg = sum([r["percentage"] for r in cat_results]) / len(cat_results)
                st.write(f"{cat}: {cat_avg:.1f}%")
                st.progress(cat_avg / 100)

# RESULTS PAGE
elif st.session_state.page == "results":
    st.title("🏆 Quiz Results")

    if len(st.session_state.results) == 0:
        st.info("Results levu! Oka quiz complete cheyyi.")
    else:
        for i, r in enumerate(st.session_state.results, 1):
            st.subheader(f"Quiz {i}: {r['category']}")
            st.write(f"Score: {r['score']} / {r['total']}")
            st.write(f"Percentage: {r['percentage']:.1f}%")
            st.progress(r["percentage"] / 100)
            if r["percentage"] >= 80:
                st.success("Excellent! 🎉")
            elif r["percentage"] >= 50:
                st.info("Good! Konchem practice cheyyi 👍")
            else:
                st.warning("Malli try cheyyi, vastundi! 💪")
            st.write("---")

# HOME + QUIZ PAGE
else:
    # HOME - list ikkade matrame
    if st.session_state.category is None:
        st.title("🧠 Choose Category")
        st.write("Oka category select cheyyi!")

        for cat in quizzes.keys():
            col1, col2 = st.columns([3, 1])
            with col1:
                st.subheader(cat)
                st.write(f"{len(quizzes[cat])} Questions")
            with col2:
                if st.button(f"Start {cat}", key=cat):
                    st.session_state.category = cat
                    st.session_state.q_index = 0
                    st.session_state.score = 0
                    st.rerun()

    # QUIZ PAGE - list undadhu, only quiz matrame
    else:
        cat = st.session_state.category
        questions = quizzes[cat]

        st.title(f"📝 {cat} Quiz")
        st.write(f"Score: {st.session_state.score}")

        if st.session_state.q_index < len(questions):
            q, options, correct = questions[st.session_state.q_index]

            st.write(f"Question {st.session_state.q_index + 1} / {len(questions)}")
            st.progress((st.session_state.q_index) / len(questions))

            st.subheader(q)
            selected = st.radio("Answer select cheyyi:", options, key=f"q{st.session_state.q_index}")

            if st.button("Next ➡️"):
                if selected == correct:
                    st.session_state.score += 1
                st.session_state.q_index += 1
                st.rerun()

        else:
            percentage = (st.session_state.score / len(questions)) * 100

            # result save cheyyi - okkasari matrame
            if len(st.session_state.results) == 0 or st.session_state.results[-1].get("saved_id") != f"{cat}_{st.session_state.score}_{len(st.session_state.results)}":
                st.session_state.results.append({
                    "category": cat,
                    "score": st.session_state.score,
                    "total": len(questions),
                    "percentage": percentage,
                    "saved_id": f"{cat}_{st.session_state.score}_{len(st.session_state.results)}"
                })

            st.success("Quiz Complete! 🎉")
            st.write(f"Nee Score: {st.session_state.score} / {len(questions)}")
            st.write(f"Percentage: {percentage:.1f}%")
            st.progress(percentage / 100)

        if st.button("⬅️ Back to Home"):
            st.session_state.category = None
            st.session_state.q_index = 0
            st.session_state.score = 0
            st.rerun()
