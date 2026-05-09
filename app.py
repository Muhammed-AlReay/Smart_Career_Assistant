import streamlit as st
import pandas as pd

# ========== Load models & components ==========
# (هتستورد هنا كل حاجة من notebook بعد ما تفصلها لاحقًا)
# embedder, index, retrieve, ask_about_resume, etc.

st.set_page_config(page_title="Smart Career Assistant", layout="wide")

st.title("💼 Smart Career Assistant (RAG + LLM)")

menu = st.sidebar.selectbox(
    "Choose Feature",
    [
        "💬 Resume Q&A",
        "📄 Job Description Generator",
        "🔍 Skill Gap Analysis",
        "🎯 Job Matching"
    ]
)

# ===================== 1. Q&A =====================
if menu == "💬 Resume Q&A":
    st.header("Ask about Resume")

    question = st.text_input("Enter your question")

    if st.button("Ask"):
        if question:
            answer = ask_about_resume(question)
            st.success(answer)
        else:
            st.warning("Please enter a question")

# ===================== 2. Job Description =====================
elif menu == "📄 Job Description Generator":
    st.header("Generate Job Description")

    title = st.text_input("Job Title")

    responsibilities = st.text_area("Responsibilities (comma separated)")
    requirements = st.text_area("Requirements (comma separated)")

    if st.button("Generate"):
        resp_list = [r.strip() for r in responsibilities.split(",") if r]
        req_list = [r.strip() for r in requirements.split(",") if r]

        jd = generate_job_description(title, resp_list, req_list)
        st.text_area("Generated JD", jd, height=300)

# ===================== 3. Skill Gap =====================
elif menu == "🔍 Skill Gap Analysis":
    st.header("Skill Gap Analysis")

    resume_text = st.text_area("Resume Text")
    job_text = st.text_area("Job Description")

    if st.button("Analyze"):
        result = skill_gap_analysis(resume_text, job_text)

        st.subheader("Resume Skills")
        st.write(result["resume_skills"])

        st.subheader("Job Skills")
        st.write(result["job_skills"])

        st.subheader("Missing Skills")
        st.error(result["missing_skills"])

# ===================== 4. Job Matching =====================
elif menu == "🎯 Job Matching":
    st.header("Resume - Job Match Score")

    resume_text = st.text_area("Resume")
    job_text = st.text_area("Job Description")

    if st.button("Calculate Match"):
        score = match_resume_to_job(resume_text, job_text)

        st.metric("Match Score", f"{score:.2f}")