import streamlit as st
import tempfile
import os
from resume_brief import process_resume, extract_text_from_pdf, extract_text_from_docx

st.set_page_config(page_title="Resume Brief Generator", layout="centered")
st.title("Resume Description Brief Generator")

st.markdown("""
Upload your resume (PDF/DOCX) or paste the text below. Select a target job role for a context-aware summary. The app will extract your experience, skills, and roles, and generate a professional brief.
""")

# Input options
input_method = st.radio("Choose input method:", ["Upload File", "Paste Text"])
resume_text = ""

if input_method == "Upload File":
    uploaded_file = st.file_uploader("Upload Resume (PDF or DOCX)", type=["pdf", "docx"])
    if uploaded_file:
        with tempfile.NamedTemporaryFile(delete=False, suffix=os.path.splitext(uploaded_file.name)[-1]) as tmp_file:
            tmp_file.write(uploaded_file.read())
            tmp_path = tmp_file.name
        if uploaded_file.name.lower().endswith(".pdf"):
            resume_text = extract_text_from_pdf(tmp_path)
        elif uploaded_file.name.lower().endswith(".docx"):
            resume_text = extract_text_from_docx(tmp_path)
        else:
            st.error("Invalid file type. Please upload PDF or DOCX.")
        os.unlink(tmp_path)
else:
    resume_text = st.text_area("Paste your resume text here:", height=250)

# Target job role selection
job_roles = ["Software Engineer", "Data Scientist", "Product Manager", "Designer", "Other"]
target_role = st.selectbox("Select target job role:", job_roles)
if target_role == "Other":
    target_role = st.text_input("Enter custom job role:")

# Generate brief button
if st.button("Generate Brief"):
    if not resume_text.strip():
        st.error("Please provide resume text or upload a valid file.")
    else:
        result = process_resume(resume_text, target_role)
        st.subheader("Formatted Summary")
        st.success(result['rewritten'])
        st.markdown("**Extracted Entities:**")
        st.json(result['entities'])
        # Export options
        st.markdown("---")
        st.download_button("Export as JSON", data=str(result), file_name="resume_summary.json")
        import pandas as pd
        df = pd.DataFrame([result['entities']])
        st.download_button("Export as CSV", data=df.to_csv(index=False), file_name="resume_summary.csv")
