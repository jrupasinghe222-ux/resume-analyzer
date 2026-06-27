import streamlit as st
import requests
from app.analyzer import analyze_resume
from app.schemas import ResumeRequest

# Use if using API
# API_URL = "http://127.0.0.1:8000/analyze"

st.set_page_config(
    page_title="Resume Analyzer",
    page_icon="📄"
)

st.title("📄 AI Resume Analyzer")

resume = st.text_area(
    "Paste Resume",
    height=250
)

job_description = st.text_area(
    "Paste Job Description",
    height=250
)

# If button is clicked
if st.button("Analyze Resume"):
    if not resume or not job_description:
        st.warning(
            "Please provide both a resume and a job description."
        )
    else:

        try:
            request = ResumeRequest(
                resume=resume,
                job_description=job_description
        )
        except Exception as e:
            st.error(e)
            st.stop()

        result = analyze_resume(request.resume, request.job_description)

        st.subheader("Results")

        st.metric(
        "Match Score",
        f"{result['match_score']}%"
        )

        st.subheader("✅ Matched Skills")

        if result["matched_skills"]:
            for skill in result["matched_skills"]:
                st.write(f"• {skill.title()}")
        else:
            st.success("No matched skills")

        
        st.subheader("❌ Missing Skills")

        if result["missing_skills"]:
            for skill in result["missing_skills"]:
                st.write(f"• {skill}")
        else:
            st.success("No missing skills 🎉")


    # Use if using API

    # payload = {
    # "resume": resume,
    # "job_description": job_description
    # }

    # response = requests.post(API_URL,json=payload)

    # if response.status_code == 200:
    #     result = response.json()

    #     st.subheader("Results")

    #     st.metric(
    #     "Match Score",
    #     f"{result['match_score']}%"
    #     )

    #     st.success("Matched Skills")

    #     st.write(", ".join(result["matched_skills"]))

    #     st.error("Missing Skills")

    #     st.write(", ".join(result["missing_skills"]))

    # else:

    #     st.error(
    #         f"API Error: {response.status_code}"
    #     )

    