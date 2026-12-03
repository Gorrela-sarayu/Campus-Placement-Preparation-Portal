import streamlit as st
import random

st.set_page_config(page_title="CampusPrep", page_icon="🎓")
st.title("🎓 CampusPrep - Placement App")

st.markdown("""
<style>
    * {text-decoration: none !important;}
    #MainMenu {visibility: hidden !important; display: none !important;}
    header {visibility: hidden !important; display: none !important;}
    footer {visibility: hidden !important; display: none !important;}
    [data-testid="stAppDeployButton"] {display: none !important;}
    [data-testid="stToolbar"] {display: none !important;}
    [data-testid="stDecoration"] {display: none !important;}
</style>
""", unsafe_allow_html=True)

if 'asked' not in st.session_state:
    st.session_state.asked = []
if 'score' not in st.session_state:
    st.session_state.score = 0
if 'q_index' not in st.session_state:
    st.session_state.q_index = 0

# === QUESTION BANKS - ANNI DIFFERENT ===
technical = [
    ("What is the full form of CPU?", ["Central Processing Unit", "Computer Personal Unit", "Central Program Utility", "Core Processing Utility"], 0),
    ("Which is a Python keyword?", ["print", "def", "class", "All of these"], 3),
    ("HTML lo largest heading tag enti?", ["<h6>", "<heading>", "<h1>", "<head>"], 2),
    ("Binary lo 1010 ante decimal lo enti?", ["8", "10", "12", "5"], 1),
    ("Which data structure uses LIFO?", ["Queue", "Stack", "Array", "Linked List"], 1),
    ("SQL lo data ni retrieve cheyyadaniki enti?", ["INSERT", "SELECT", "DELETE", "UPDATE"], 1),
    ("What is the time complexity of Binary Search?", ["O(n)", "O(log n)", "O(n log n)", "O(1)"], 1),
    ("Which is NOT an OS?", ["Windows", "Linux", "Python", "Ubuntu"], 2),
    ("IP address lo total bits enni?", ["16", "32", "64", "128"], 1),
    ("Which protocol is used for web?", ["FTP", "HTTP", "SMTP", "TCP only"], 1),
    ("C lo %d dani kosam enti?", ["float", "char", "int", "string"], 2),
    ("Which is a NoSQL database?", ["MySQL", "MongoDB", "Oracle", "PostgreSQL"], 1),
    ("What is a Primary Key?", ["Duplicate allowed", "Unique and Not Null", "Only for show", "Foreign key"], 1),
    ("Which is a loop in Python?", ["for", "while", "Both", "None"], 2),
    ("Git lo code push cheyyadaniki command enti?", ["git push", "git pull", "git commit", "git clone"], 0),
    ("Which is a frontend language?", ["Python", "Java", "HTML", "C++"], 2),
    ("What is API?", ["Application Programming Interface", "Advanced Programming", "Automated Process", "Application Process"], 0),
    ("Which sorting is fastest in worst case?", ["Quick Sort", "Merge Sort", "Bubble Sort", "Selection Sort"], 1),
    ("What is the output of len('Campus')?", ["5", "6", "7", "Error"], 1),
    ("Which tag is used for link in HTML?", ["<link>", "<a>", "<href>", "<url>"], 1),
]

ssc = [
    ("What is the capital of India?", ["Mumbai", "New Delhi", "Kolkata", "Chennai"], 1),
    ("Who wrote 'Gitanjali'?", ["Rabindranath Tagore", "Sarojini Naidu", "Bankim Chandra", "Kazi Nazrul"], 0),
    ("What is the value of pi?", ["3.14", "3.16", "3.12", "3.18"], 0),
    ("India lo total states enni?", ["27", "28", "29", "30"], 1),
    ("What is the square root of 144?", ["11", "12", "13", "14"], 1),
    ("Who is the President of India?", ["Draupadi Murmu", "Narendra Modi", "Rahul Gandhi", "Amit Shah"], 0),
    ("What is the chemical symbol of Gold?", ["Gd", "Au", "Ag", "Go"], 1),
    ("If x+5=12, x=?", ["5", "6", "7", "8"], 2),
    ("What is the largest ocean?", ["Atlantic", "Indian", "Pacific", "Arctic"], 2),
    ("English lo 'Synonym' ante enti?", ["Same meaning", "Opposite", "Small word", "Big word"], 0),
    ("What is 15% of 200?", ["20", "25", "30", "35"], 2),
    ("Who discovered Gravity?", ["Newton", "Einstein", "Galileo", "Edison"], 0),
    ("What is the currency of Japan?", ["Won", "Yen", "Dollar", "Ringgit"], 1),
    ("Which is a prime number?", ["21", "23", "25", "27"], 1),
    ("What is the past tense of 'Go'?", ["Goed", "Went", "Gone", "Going"], 1),
    ("India lo first woman President evaru?", ["Pratibha Patil", "Sarojini Naidu", "Indira Gandhi", "Kiran Bedi"], 0),
    ("What is the value of 7*8+2?", ["56", "58", "60", "54"], 1),
    ("Which gas do plants absorb?", ["Oxygen", "Carbon Dioxide", "Nitrogen", "Hydrogen"], 1),
    ("What is the full form of SSC?", ["Staff Selection Commission", "State Service Commission", "School Selection Commission", "Staff Selection Committee"], 0),
    ("If train speed 60 km/h, 2 hours lo distance?", ["60 km", "100 km", "120 km", "140 km"], 2),
]

campus = [
    ("Tell me about yourself lo first ga em cheppali?", ["Family details", "Education + Skills + Project", "Salary expectations", "Hobbies only"], 1),
    ("Why should we hire you? ante em cheppali?", ["I am best", "My skills match job + I can learn fast", "I need money", "No reason"], 1),
    ("HR ni impress cheyyadaniki best tip enti?", ["Dress well + Confident ga matladu", "Late ga vellu", "Phone chudu", "Silent ga undu"], 0),
    ("Project lekapothe em cheppali?", ["I have no project", "My college project / Mini project cheppu", "Lie cheppu", "Skip cheyu"], 1),
    ("Strength cheppinappudu em cheppali?", ["I am lazy", "I am punctual and fast learner", "I don't know", "I sleep early"], 1),
    ("Weakness cheppinappudu?", ["I have no weakness", "Nenu konchem shy, kani communication practice chesthunna", "I am angry", "I don't work"], 1),
    ("Group Discussion lo ela undali?", ["Gattiga aruvu", "Others ni kuda chance ivvu, points tho matladu", "Silent ga undu", "Vellipovu"], 1),
    ("Aptitude test ki ela prepare avvali?", ["Last day chaduvu", "Daily 20 questions practice cheyu", "Copy kottu", "Padukonu"], 1),
    ("Interview lo dress ela undali?", ["Shorts", "Formal dress - shirt pant", "T-shirt", "Chappals"], 1),
    ("Last lo em adagali?", ["Salary first adugu", "Thank you cheppu, job gurinchi adugu", "Em adagaku", "Phone number adugu"], 1),
]

banks = {"Technical": technical, "SSC": ssc, "CampusPrep": campus}

tab1, tab2, tab3 = st.tabs(["💻 Technical", "📚 SSC Mock", "🏢 CampusPrep"])

for tab, name in zip([tab1, tab2, tab3], ["Technical", "SSC", "CampusPrep"]):
    with tab:
        qs = banks[name][:]
        random.shuffle(qs)
        # repeat avvakunda undalante ee logic
        if st.session_state.q_index >= len(qs):
            st.session_state.q_index = 0
            st.session_state.asked = []
        
        q = qs[st.session_state.q_index]
        st.subheader(f"Question {st.session_state.q_index+1}")
        st.write(f"**{q[0]}**")
        ans = st.radio("Choose:", q[1], key=f"{name}_{st.session_state.q_index}", horizontal=False)
        
        if st.button("Next Question ➡️", key=f"btn_{name}"):
            if q[1].index(ans) == q[2]:
                st.session_state.score += 1
                st.success("Correct! 🎉")
            else:
                st.error(f"Wrong! Correct: {q[1][q[2]]}")
            st.session_state.q_index += 1
            st.rerun()

st.sidebar.write(f"Score: {st.session_state.score}")
if st.sidebar.button("Reset Score"):
    st.session_state.score = 0
    st.session_state.q_index = 0
    st.rerun()
