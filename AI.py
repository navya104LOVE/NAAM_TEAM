import requests
import streamlit as st

N8N_WEBHOOK_URL = "https://meghan007.app.n8n.cloud/form/resume-screening-upload"

if st.button("Prepare AI Screening"):

    if not uploaded_files:
        st.error("Please upload a resume first.")

    else:
        with st.spinner("AI is screening resumes..."):

            for resume in uploaded_files:
                response = requests.post(
                    N8N_WEBHOOK_URL,
                    files={
                        "resume": (
                            resume.name,
                            resume.getvalue(),
                            "application/pdf"
                        )
                    },
                    data={
                        "job_title": job_title,
                        "experience": experience,
                        "job_description": job_description
                    },
                    timeout=120
                )

                if response.ok:
                    st.success(f"{resume.name} submitted successfully!")
                    st.json(response.json())
                else:
                    st.error(response.text)