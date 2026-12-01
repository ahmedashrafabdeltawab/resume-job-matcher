import streamlit as st
import requests

st.title("🤖 Resume Matcher")

job_description = st.text_area("Paste Job Description", height=150)
resume_file = st.file_uploader("Upload Resume (PDF)", type="pdf")
use_gpt = st.checkbox("Use GPT Ranking", value=True)

if st.button("Rank Resume") and resume_file and job_description:
    with st.spinner("Scoring resume..."):
        files = {"file": (resume_file.name, resume_file.getvalue(), "application/pdf")}
        data = {"job_description": job_description, "use_gpt": str(use_gpt).lower()}

        try:
            response = requests.post("http://127.0.0.1:8000/rank_resume", files=files, data=data)
            result = response.json()

            st.success("✅ Scoring Complete")
            st.markdown(f"**Embedding Score:** {result['embedding_score']} / 10")
            if use_gpt:
                st.markdown(f"**GPT Score:** {result['gpt_score']} / 10")
            st.markdown("### Resume Preview:")
            st.code(result["resume_text"])

        except Exception as e:
            st.error(f"Error: {e}")
else:
    st.info("Please upload a resume and job description.")
