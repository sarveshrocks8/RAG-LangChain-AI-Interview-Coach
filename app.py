from dotenv import load_dotenv
load_dotenv()

import streamlit as st
from interview_chain import build_interview_chain
import tempfile

st.set_page_config(page_title="AI Interview Coach")
st.title("🧠 AI Interview Preparation Coach")

role = st.text_input("Enter Job Role (e.g. Java Developer, AI Engineer)")
print(role)
resume_file = st.file_uploader("Upload Resume (PDF)", type=["pdf"])

# -------------------------
# Session State Init
# -------------------------
if "chain" not in st.session_state:
    st.session_state.chain = None

if "question" not in st.session_state:
    st.session_state.question = None

if "interview_started" not in st.session_state:
    st.session_state.interview_started = False

# -------------------------
# Start Interview (FIRST QUESTION)
# -------------------------
if resume_file and role and not st.session_state.interview_started:
    # Initialize LLM ONCE
    st.session_state.chain = build_interview_chain()

    first_prompt = f"""
You are a technical interviewer.

Task:
Ask ONE {role} interview question.

Rules:
- Output ONLY the question.
- Do NOT explain.
- Do NOT give answers.
"""

    response = st.session_state.chain.invoke(first_prompt)
    st.session_state.question = response.content.strip()
    st.session_state.interview_started = True

    st.success("Interview started!")

# -------------------------
# Show Current Question
# -------------------------
if st.session_state.question:
    st.markdown("### Interview Question")
    st.write(st.session_state.question)

# -------------------------
# Answer Form (NO DOUBLE CLICK BUG)
# -------------------------
if st.session_state.interview_started:
    with st.form("answer_form", clear_on_submit=True):
        user_answer = st.text_input("Your Answer")
        submitted = st.form_submit_button("Submit Answer")

    if submitted and user_answer.strip():
        followup_prompt = f"""
You are a technical interviewer.

Previous question:
{st.session_state.question}

Candidate answer:
{user_answer}

Rules:
- Ask ONE new follow-up interview question.
- The question must be DIFFERENT.
- Do NOT explain.
- Do NOT answer.
- Output ONLY the question.
"""

        response = st.session_state.chain.invoke(followup_prompt)
        st.session_state.question = response.content.strip()

        st.rerun()
