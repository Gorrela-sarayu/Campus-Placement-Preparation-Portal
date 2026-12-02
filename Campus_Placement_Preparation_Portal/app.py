import sqlite3
from datetime import datetime
from pathlib import Path

import pandas as pd
import streamlit as st

APP_DIR = Path(__file__).parent
DB_PATH = APP_DIR / "placement_portal.db"

st.set_page_config(
    page_title="Campus Placement Preparation Portal",
    page_icon="🎓",
    layout="wide",
)

# ------------------------- DATABASE -------------------------
def get_connection():
    return sqlite3.connect(DB_PATH, check_same_thread=False)

def initialize_database():
    with get_connection() as conn:
        conn.execute("""
            CREATE TABLE IF NOT EXISTS results (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                student_name TEXT NOT NULL,
                category TEXT NOT NULL,
                score INTEGER NOT NULL,
                total INTEGER NOT NULL,
                percentage REAL NOT NULL,
                attempted_at TEXT NOT NULL
            )
        """)
        conn.commit()

def save_result(student_name, category, score, total):
    percentage = round((score / total) * 100, 2) if total else 0
    with get_connection() as conn:
        conn.execute(
            """INSERT INTO results
               (student_name, category, score, total, percentage, attempted_at)
               VALUES (?, ?, ?, ?, ?, ?)""",
            (
                student_name,
                category,
                score,
                total,
                percentage,
                datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            ),
        )
        conn.commit()

def load_results(student_name=None):
    with get_connection() as conn:
        if student_name:
            return pd.read_sql_query(
                "SELECT category, score, total, percentage, attempted_at "
                "FROM results WHERE student_name = ? ORDER BY id DESC",
                conn,
                params=(student_name,),
            )
        return pd.read_sql_query(
            "SELECT student_name, category, score, total, percentage, attempted_at "
            "FROM results ORDER BY id DESC",
            conn,
        )

initialize_database()

# ------------------------- QUESTION BANK -------------------------
# These practice questions are original sample questions based on the
# placement preparation areas in the campus guide. They are not official test questions.
QUESTION_BANK = {
    "Aptitude": [
        {
            "question": "A product costs ₹800. It is sold at a 10% discount. What is the selling price?",
            "options": ["₹700", "₹720", "₹740", "₹760"],
            "answer": "₹720",
            "explanation": "10% of 800 = 80. Selling price = 800 - 80 = ₹720.",
        },
        {
            "question": "What is 25% of 240?",
            "options": ["40", "50", "60", "80"],
            "answer": "60",
            "explanation": "25% means one-fourth. 240 ÷ 4 = 60.",
        },
        {
            "question": "A car travels 150 km in 3 hours. What is its average speed?",
            "options": ["30 km/h", "40 km/h", "50 km/h", "60 km/h"],
            "answer": "50 km/h",
            "explanation": "Speed = Distance ÷ Time = 150 ÷ 3 = 50 km/h.",
        },
        {
            "question": "Find the simple interest on ₹2,000 at 5% per year for 2 years.",
            "options": ["₹100", "₹150", "₹200", "₹250"],
            "answer": "₹200",
            "explanation": "SI = (Principal × Rate × Time) ÷ 100 = 2000 × 5 × 2 ÷ 100 = ₹200.",
        },
        {
            "question": "If 5 workers complete a task in 12 days, how many worker-days are needed?",
            "options": ["17", "50", "60", "72"],
            "answer": "60",
            "explanation": "Total worker-days = 5 × 12 = 60.",
        },
        {
            "question": "Simplify: 18 + 6 × 3.",
            "options": ["72", "36", "24", "42"],
            "answer": "36",
            "explanation": "Multiplication first: 6 × 3 = 18; then 18 + 18 = 36.",
        },
        {
            "question": "The ratio of boys to girls is 2:3. If there are 25 students, how many are girls?",
            "options": ["10", "12", "15", "18"],
            "answer": "15",
            "explanation": "Total parts = 5. One part = 25 ÷ 5 = 5. Girls = 3 × 5 = 15.",
        },
        {
            "question": "A shopkeeper buys an item for ₹500 and sells it for ₹600. What is the profit percentage?",
            "options": ["10%", "15%", "20%", "25%"],
            "answer": "20%",
            "explanation": "Profit = 600 - 500 = 100. Profit % = (100 ÷ 500) × 100 = 20%.",
        },
    ],
    "Logical Reasoning": [
        {
            "question": "Find the next number: 2, 4, 8, 16, __",
            "options": ["20", "24", "30", "32"],
            "answer": "32",
            "explanation": "Each number is multiplied by 2.",
        },
        {
            "question": "Choose the odd one out.",
            "options": ["Apple", "Mango", "Carrot", "Banana"],
            "answer": "Carrot",
            "explanation": "Carrot is generally classified as a vegetable; the others are fruits.",
        },
        {
            "question": "If CAT is coded as DBU (each letter moved one step forward), how is DOG coded?",
            "options": ["EPH", "EOG", "FPH", "DPH"],
            "answer": "EPH",
            "explanation": "D→E, O→P, G→H.",
        },
        {
            "question": "Ravi faces north. He turns right, then right again. Which direction is he facing?",
            "options": ["North", "South", "East", "West"],
            "answer": "South",
            "explanation": "North → right to East → right to South.",
        },
        {
            "question": "Complete the series: A, C, E, G, __",
            "options": ["H", "I", "J", "K"],
            "answer": "I",
            "explanation": "The series skips one letter each time.",
        },
        {
            "question": "All roses are flowers. Which statement must be true?",
            "options": [
                "All flowers are roses",
                "All roses are flowers",
                "No rose is a flower",
                "Some flowers are not plants",
            ],
            "answer": "All roses are flowers",
            "explanation": "This is exactly the relationship stated in the question.",
        },
        {
            "question": "Meena is taller than Anu. Anu is taller than Riya. Who is the shortest?",
            "options": ["Meena", "Anu", "Riya", "Cannot say"],
            "answer": "Riya",
            "explanation": "Meena > Anu > Riya, so Riya is the shortest.",
        },
        {
            "question": "Find the missing number: 3, 6, 9, 12, __",
            "options": ["13", "14", "15", "18"],
            "answer": "15",
            "explanation": "Add 3 each time.",
        },
    ],
    "English": [
        {
            "question": "Choose the grammatically correct sentence.",
            "options": [
                "She go to college every day.",
                "She goes to college every day.",
                "She going to college every day.",
                "She gone to college every day.",
            ],
            "answer": "She goes to college every day.",
            "explanation": "With 'she' in the simple present tense, use 'goes'.",
        },
        {
            "question": "Choose the synonym of 'Brief'.",
            "options": ["Long", "Short", "Difficult", "Late"],
            "answer": "Short",
            "explanation": "'Brief' means short in duration or length.",
        },
        {
            "question": "Fill in the blank: He is interested ___ learning Python.",
            "options": ["on", "at", "in", "for"],
            "answer": "in",
            "explanation": "The correct phrase is 'interested in'.",
        },
        {
            "question": "Choose the antonym of 'Expand'.",
            "options": ["Increase", "Enlarge", "Contract", "Extend"],
            "answer": "Contract",
            "explanation": "'Contract' means to become smaller; it is the opposite of expand.",
        },
        {
            "question": "Choose the correct article: She is ___ honest person.",
            "options": ["a", "an", "the", "no article"],
            "answer": "an",
            "explanation": "'Honest' begins with a vowel sound, so use 'an'.",
        },
        {
            "question": "Choose the correct past tense: They ___ the assignment yesterday.",
            "options": ["complete", "completed", "completing", "completes"],
            "answer": "completed",
            "explanation": "'Yesterday' indicates past time; use 'completed'.",
        },
        {
            "question": "Select the correctly spelled word.",
            "options": ["Enviroment", "Environment", "Envirnoment", "Environmant"],
            "answer": "Environment",
            "explanation": "The correct spelling is Environment.",
        },
        {
            "question": "Choose the correct word: The students ___ ready for the test.",
            "options": ["is", "am", "are", "be"],
            "answer": "are",
            "explanation": "The plural subject 'students' takes 'are'.",
        },
    ],
}

# ------------------------- SESSION STATE -------------------------
if "student_name" not in st.session_state:
    st.session_state.student_name = ""
if "active_test" not in st.session_state:
    st.session_state.active_test = None
if "submitted_result" not in st.session_state:
    st.session_state.submitted_result = None

# ------------------------- SIDEBAR -------------------------
with st.sidebar:
    st.title("🎓 Placement Portal")
    st.caption("Practice • Track • Improve")
    page = st.radio(
        "Navigation",
        ["Dashboard", "Practice Tests", "My Results", "About Project"],
    )
    st.divider()
    st.subheader("Student")
    entered_name = st.text_input(
        "Enter your name",
        value=st.session_state.student_name,
        placeholder="e.g. Sarayu",
    )
    if st.button("Save student name", use_container_width=True):
        cleaned = entered_name.strip()
        if cleaned:
            st.session_state.student_name = cleaned
            st.success("Student name saved.")
        else:
            st.warning("Please enter your name.")

student_name = st.session_state.student_name

# ------------------------- HEADER -------------------------
st.title("Campus Placement Preparation Portal")
st.caption("A simple practice platform for aptitude, logical reasoning and English.")

if not student_name:
    st.info("Start by entering your name in the sidebar and clicking **Save student name**.")

# ------------------------- PAGES -------------------------
if page == "Dashboard":
    st.header("📊 Student Dashboard")
    if student_name:
        results = load_results(student_name)
        total_tests = len(results)
        avg_score = round(results["percentage"].mean(), 1) if total_tests else 0
        best_score = round(results["percentage"].max(), 1) if total_tests else 0

        c1, c2, c3 = st.columns(3)
        c1.metric("Tests completed", total_tests)
        c2.metric("Average score", f"{avg_score}%")
        c3.metric("Best score", f"{best_score}%")

        st.subheader(f"Welcome, {student_name}!")
        if total_tests:
            st.write("Your recent performance:")
            chart_data = results.sort_values("attempted_at")
            st.bar_chart(chart_data.set_index("attempted_at")["percentage"])
            st.dataframe(results.head(5), use_container_width=True, hide_index=True)
        else:
            st.write("You have not attempted a test yet. Open **Practice Tests** to begin.")
    else:
        st.subheader("Prepare for your next opportunity")
        st.write(
            "This portal provides short practice tests and stores your scores "
            "so you can monitor your progress."
        )
        st.markdown(
            "- **Aptitude:** percentages, speed, simple interest and calculations\n"
            "- **Logical Reasoning:** series, coding-decoding and directions\n"
            "- **English:** grammar, vocabulary and sentence correctness"
        )

elif page == "Practice Tests":
    st.header("📝 Practice Tests")
    st.write("Choose a category. Each practice test contains 8 sample questions.")
    category = st.selectbox("Select test category", list(QUESTION_BANK.keys()))

    if not student_name:
        st.warning("Enter and save your name in the sidebar before starting a test.")
    else:
        with st.form(key=f"quiz_form_{category}"):
            answers = {}
            for index, question in enumerate(QUESTION_BANK[category]):
                st.markdown(f"**Q{index + 1}. {question['question']}**")
                answers[index] = st.radio(
                    "Choose one answer",
                    question["options"],
                    index=None,
                    key=f"{category}_{index}",
                    label_visibility="collapsed",
                )
                st.divider()

            submitted = st.form_submit_button("Submit test", type="primary", use_container_width=True)

        if submitted:
            unanswered = [i for i, answer in answers.items() if answer is None]
            if unanswered:
                st.warning(f"You have {len(unanswered)} unanswered question(s). Please answer all questions.")
            else:
                questions = QUESTION_BANK[category]
                score = sum(
                    1 for i, q in enumerate(questions)
                    if answers[i] == q["answer"]
                )
                save_result(student_name, category, score, len(questions))
                st.session_state.submitted_result = {
                    "category": category,
                    "score": score,
                    "total": len(questions),
                    "answers": answers.copy(),
                }
                st.success("Your test has been submitted and your result was saved.")

        result = st.session_state.submitted_result
        if result and result["category"] == category:
            st.subheader("Your Result")
            percentage = round(result["score"] / result["total"] * 100, 1)
            a, b, c = st.columns(3)
            a.metric("Score", f"{result['score']} / {result['total']}")
            b.metric("Percentage", f"{percentage}%")
            c.metric("Category", result["category"])
            st.progress(result["score"] / result["total"])

            with st.expander("Review correct answers and explanations", expanded=True):
                for i, q in enumerate(QUESTION_BANK[category]):
                    selected = result["answers"][i]
                    is_correct = selected == q["answer"]
                    st.markdown(
                        f"**Q{i+1}. {q['question']}**  \n"
                        f"Your answer: {selected}  \n"
                        f"Correct answer: {q['answer']}  \n"
                        f"{'✅ Correct' if is_correct else '❌ Incorrect'}"
                    )
                    st.caption(q["explanation"])
                    st.divider()

elif page == "My Results":
    st.header("📚 My Test Results")
    if not student_name:
        st.warning("Enter and save your name in the sidebar to view your results.")
    else:
        results = load_results(student_name)
        if results.empty:
            st.info("No saved results yet. Complete a practice test first.")
        else:
            st.metric("Total attempts", len(results))
            st.dataframe(results, use_container_width=True, hide_index=True)
            st.download_button(
                "Download my results as CSV",
                data=results.to_csv(index=False).encode("utf-8"),
                file_name="my_placement_test_results.csv",
                mime="text/csv",
            )

elif page == "About Project":
    st.header("ℹ️ About This Project")
    st.write(
        "The Campus Placement Preparation Portal is a beginner-friendly web application "
        "that helps students practise common placement-test topics and review their performance."
    )
    st.subheader("Technology stack")
    st.markdown(
        "- **Python:** application logic and score calculation\n"
        "- **Streamlit:** web interface\n"
        "- **SQLite:** persistent storage of test results\n"
        "- **Pandas:** reading and displaying result data"
    )
    st.subheader("Database design")
    st.code(
        "results(\n"
        "  id, student_name, category,\n"
        "  score, total, percentage, attempted_at\n"
        ")",
        language="text",
    )
    st.info(
        "The included questions are sample practice questions created for this project. "
        "They are not official PIE Infotech questions and the application does not predict hiring outcomes."
    )

st.divider()
st.caption("Built as a student practice project • Use the About Project page to review its design.")
