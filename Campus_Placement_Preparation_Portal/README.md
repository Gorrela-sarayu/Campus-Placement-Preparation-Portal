# Campus Placement Preparation Portal

A one-day beginner-friendly placement practice project built with Python, Streamlit, SQLite and Pandas.

## Features
- Student name entry
- Aptitude, Logical Reasoning and English practice tests
- Automatic scoring and explanations
- SQLite storage for test results
- Dashboard with average and best score
- Results table and CSV download

## Requirements
- Windows 10/11
- Python 3.10 or newer
- VS Code

## Run on Windows

Open this folder in VS Code. Open Terminal > New Terminal and run:

```powershell
py -m venv .venv
.venv\Scripts\activate
py -m pip install -r requirements.txt
py -m streamlit run app.py
```

If `py` does not work, try `python` instead.

Streamlit will print a local URL, usually http://localhost:8501. Open it in your browser.

## Database
The app automatically creates `placement_portal.db` in the project folder when it runs.
The `results` table stores the student's name, test category, score, total, percentage and timestamp.

## Deployment (optional)
1. Create a GitHub repository and upload `app.py` and `requirements.txt`.
2. Open https://share.streamlit.io/
3. Sign in with GitHub and choose the repository.
4. Select `app.py` as the main file and deploy.

Note: Streamlit Community Cloud's local filesystem may be ephemeral. This demo uses SQLite for a simple student project; for production multi-user persistence, use a hosted database.

## Important
The questions are sample practice questions written for this project. They are not official company questions. Understand the code and be honest about what you implemented.
