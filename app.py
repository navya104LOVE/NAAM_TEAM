import streamlit as st
import requests
import json
import os

# ================= CONFIG =================

st.set_page_config(
    page_title="NEXUS AI Resume Screening",
    page_icon="✦",
    layout="wide"
)

N8N_WEBHOOK_URL = os.getenv(
    "N8N_WEBHOOK_URL",
    "https://meghan007.app.n8n.cloud/form/resume-screening-upload"
)

# ================= SESSION STATE =================

if "results" not in st.session_state:
    st.session_state.results = []

if "saved_files" not in st.session_state:
    st.session_state.saved_files = []

if "job_data" not in st.session_state:
    st.session_state.job_data = {}

# ================= PREMIUM GLASS UI =================

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap');

.stApp {
    background:
      radial-gradient(circle at 10% 10%, #26366c 0%, transparent 35%),
      radial-gradient(circle at 90% 90%, #49245f 0%, transparent 35%),
      linear-gradient(135deg,#080d1b,#111b35,#100d25);
    color: #ffffff;
    font-family: Inter, sans-serif;
}

.block-container {
    max-width: 1200px;
    padding-top: 2rem;
}

[data-testid="stSidebar"] {
    background: #10182e;
}

[data-testid="stSidebar"] * {
    color: #ffffff !important;
}

.hero {
    padding: 30px;
    border-radius: 24px;
    border: 1px solid rgba(255,255,255,.18);
    background: rgba(255,255,255,.08);
    box-shadow: 0 15px 45px rgba(0,0,0,.25);
    margin-bottom: 25px;
}

.hero h1 {
    color: white;
    font-size: clamp(30px,4vw,46px);
    font-weight: 800;
}

.hero p {
    color: #cbd5e1;
}

.glass {
    background: rgba(255,255,255,.08);
    border: 1px solid rgba(255,255,255,.16);
    border-radius: 20px;
    padding: 24px;
    margin-bottom: 20px;
    box-shadow: 0 12px 35px rgba(0,0,0,.18);
}

h1,h2,h3,h4,p,label {
    color: #f8fafc;
}

.stTextInput label,
.stTextArea label,
.stSelectbox label,
.stFileUploader label {
    color: #ffffff !important;
    font-weight: 600 !important;
}

.stTextInput input,
.stTextArea textarea {
    background: #111c35 !important;
    color: #ffffff !important;
    border: 1px solid #64748b !important;
    border-radius: 12px !important;
}

.stTextInput input::placeholder,
.stTextArea textarea::placeholder {
    color: #cbd5e1 !important;
}

div[data-baseweb="select"] > div {
    background: #111c35 !important;
    border: 1px solid #64748b !important;
    border-radius: 12px !important;
}

div[data-baseweb="select"] * {
    color: white !important;
}

div[data-baseweb="popover"],
div[data-baseweb="menu"],
li[role="option"] {
    background: #172443 !important;
    color: white !important;
}

[data-testid="stFileUploader"] section {
    background: rgba(10,20,40,.8);
    border: 1px dashed #a78bfa;
    border-radius: 15px;
}

[data-testid="stFileUploader"] * {
    color: white !important;
}

.stButton button,
.stDownloadButton button {
    background: linear-gradient(100deg,#7c3aed,#2563eb);
    color: white !important;
    border: none;
    border-radius: 12px;
    min-height: 48px;
    font-weight: 700;
}

.stButton button:hover,
.stDownloadButton button:hover {
    box-shadow: 0 8px 25px rgba(124,58,237,.4);
    border: 1px solid #c4b5fd;
}

.metric {
    background: rgba(255,255,255,.08);
    border: 1px solid rgba(255,255,255,.15);
    padding: 22px;
    border-radius: 18px;
    text-align: center;
}

.metric h2 {
    color: #c4b5fd;
    font-size: 30px;
}

.metric p {
    color: #cbd5e1;
}

.footer {
    color: #94a3b8;
    text-align: center;
    padding: 25px;
    font-size: 12px;
}

</style>
""", unsafe_allow_html=True)


# ================= BACKEND FUNCTION =================

def send_to_n8n(file_info, job_title, experience, job_description):

    files = {
        "resume": (
            file_info["name"],
            file_info["data"],
            "application/pdf"
        )
    }

    data = {
        "job_title": job_title,
        "experience": experience,
        "job_description": job_description
    }

    response = requests.post(
        N8N_WEBHOOK_URL,
        files=files,
        data=data,
        timeout=180
    )

    response.raise_for_status()

    try:
        return response.json()
    except ValueError:
        return {"response_text": response.text}


# ================= SIDEBAR =================

st.sidebar.title("✦ NEXUS")
st.sidebar.caption("AI RESUME INTELLIGENCE")
st.sidebar.divider()

page = st.sidebar.radio(
    "NAVIGATION",
    [
        "Dashboard",
        "Resume Screening",
        "Candidate Reports",
        "Rerank Candidates"
    ]
)

st.sidebar.divider()
st.sidebar.success("n8n endpoint configured")
st.sidebar.caption("Ranking Agent | Report Agent")


# ================= HEADER =================

st.markdown("""
<div class="hero">
    <p style="letter-spacing:4px;color:#c4b5fd;font-weight:700;">
        MULTI-AGENT RECRUITMENT SYSTEM
    </p>
    <h1>Find the right talent.<br>
    <span style="color:#a78bfa;">Powered by AI.</span></h1>
    <p>Screen resumes, compare skills, rank candidates
    and generate evaluation reports.</p>
</div>
""", unsafe_allow_html=True)


# ================= DASHBOARD =================

if page == "Dashboard":

    total = len(st.session_state.results)

    successful = sum(
        1 for item in st.session_state.results
        if item["status"] == "Success"
    )

    failed = total - successful

    c1, c2, c3 = st.columns(3)

    with c1:
        st.markdown(f"""
        <div class="metric">
            <h2>{total}</h2>
            <p>Resumes Processed</p>
        </div>
        """, unsafe_allow_html=True)

    with c2:
        st.markdown(f"""
        <div class="metric">
            <h2>{successful}</h2>
            <p>Successful Responses</p>
        </div>
        """, unsafe_allow_html=True)

    with c3:
        st.markdown(f"""
        <div class="metric">
            <h2>{failed}</h2>
            <p>Failed Requests</p>
        </div>
        """, unsafe_allow_html=True)

    st.markdown("## Your AI Agents")

    c1, c2 = st.columns(2)

    with c1:
        st.markdown("""
        <div class="glass">
            <h3>🧠 Ranking Agent</h3>
            <p>Generate candidate rankings based on job requirements.</p>
        </div>
        """, unsafe_allow_html=True)

    with c2:
        st.markdown("""
        <div class="glass">
            <h3>📄 Report Agent</h3>
            <p>Generate individual candidate evaluation reports.</p>
        </div>
        """, unsafe_allow_html=True)

    st.info(
        "Start a new screening from the Resume Screening page."
    )


# ================= RESUME SCREENING =================

elif page == "Resume Screening":

    st.markdown('<div class="glass">', unsafe_allow_html=True)
    st.header("01 — Job Requirements")

    job_title = st.text_input(
        "Job Title",
        placeholder="Example: Python Developer"
    )

    experience = st.text_input(
        "Required Experience",
        placeholder="Example: 2-4 years"
    )

    job_description = st.text_area(
        "Job Description",
        placeholder="Enter required skills, responsibilities and qualifications...",
        height=150
    )

    st.markdown('</div>', unsafe_allow_html=True)

    st.markdown('<div class="glass">', unsafe_allow_html=True)
    st.header("02 — Upload Resumes")

    uploaded_files = st.file_uploader(
        "Upload PDF resumes",
        type=["pdf"],
        accept_multiple_files=True
    )

    if uploaded_files:
        st.success(
            str(len(uploaded_files)) + " resumes selected"
        )

        if len(uploaded_files) > 20:
            st.error("Maximum 20 resumes allowed.")

        for file in uploaded_files:
            st.write("📄 " + file.name)

    st.markdown('</div>', unsafe_allow_html=True)

    st.markdown('<div class="glass">', unsafe_allow_html=True)
    st.header("03 — AI Screening")

    if st.button(
        "🚀 Prepare AI Screening",
        use_container_width=True
    ):

        if not job_title.strip():
            st.error("Enter the job title.")

        elif not experience.strip():
            st.error("Enter the required experience.")

        elif not job_description.strip():
            st.error("Enter the job description.")

        elif not uploaded_files:
            st.error("Upload at least one resume.")

        elif len(uploaded_files) > 20:
            st.error("Upload a maximum of 20 resumes.")

        else:

            st.session_state.saved_files = [
                {
                    "name": file.name,
                    "data": file.getvalue()
                }
                for file in uploaded_files
            ]

            st.session_state.job_data = {
                "job_title": job_title,
                "experience": experience,
                "job_description": job_description
            }

            results = []

            progress = st.progress(0)

            with st.spinner("AI agents are screening resumes..."):

                for index, file_info in enumerate(
                    st.session_state.saved_files
                ):

                    try:
                        result = send_to_n8n(
                            file_info,
                            job_title,
                            experience,
                            job_description
                        )

                        results.append({
                            "filename": file_info["name"],
                            "status": "Success",
                            "result": result
                        })

                    except requests.RequestException as error:

                        results.append({
                            "filename": file_info["name"],
                            "status": "Failed",
                            "error": str(error)
                        })

                    progress.progress(
                        (index + 1) / len(st.session_state.saved_files)
                    )

            st.session_state.results = results

            success_count = sum(
                1 for item in results
                if item["status"] == "Success"
            )

            if success_count == len(results):
                st.success("All resumes received a backend response!")
            else:
                st.warning(
                    f"{success_count} of {len(results)} requests succeeded. "
                    "Check failed requests in Candidate Reports."
                )

    st.markdown('</div>', unsafe_allow_html=True)


# ================= REPORTS =================

elif page == "Candidate Reports":

    st.header("🏆 Candidate Reports")

    results = st.session_state.results

    if not results:
        st.info("No reports yet. Run resume screening first.")

    else:

        for index, item in enumerate(results):

            with st.expander(
                f"{item['filename']} — {item['status']}"
            ):

                if item["status"] == "Success":
                    st.json(item["result"])

                else:
                    st.error(item["error"])

        report_json = json.dumps(
            results,
            indent=4,
            ensure_ascii=False
        )

        st.download_button(
            "⬇ Download All Reports",
            data=report_json,
            file_name="candidate_reports.json",
            mime="application/json",
            use_container_width=True
        )


# ================= RERANK =================

elif page == "Rerank Candidates":

    st.header("🔄 Change Requirements & Rerank")

    if not st.session_state.saved_files:
        st.info("Run your first screening before reranking.")

    else:

        st.success(
            f"{len(st.session_state.saved_files)} saved resumes available."
        )

        old_job = st.session_state.job_data

        new_title = st.text_input(
            "Updated Job Title",
            value=old_job.get("job_title", "")
        )

        new_experience = st.text_input(
            "Updated Experience",
            value=old_job.get("experience", "")
        )

        new_description = st.text_area(
            "Updated Job Description",
            value=old_job.get("job_description", ""),
            height=150
        )

        if st.button(
            "🔁 Rerank Candidates",
            use_container_width=True
        ):

            if not new_title.strip() or not new_experience.strip() or not new_description.strip():
                st.error("Complete all job requirement fields.")

            else:

                new_results = []

                with st.spinner("Rerunning candidates through n8n..."):

                    progress = st.progress(0)

                    for index, file_info in enumerate(
                        st.session_state.saved_files
                    ):

                        try:
                            result = send_to_n8n(
                                file_info,
                                new_title,
                                new_experience,
                                new_description
                            )

                            new_results.append({
                                "filename": file_info["name"],
                                "status": "Success",
                                "result": result
                            })

                        except requests.RequestException as error:

                            new_results.append({
                                "filename": file_info["name"],
                                "status": "Failed",
                                "error": str(error)
                            })

                        progress.progress(
                            (index + 1) / len(st.session_state.saved_files)
                        )

                st.session_state.results = new_results

                st.session_state.job_data = {
                    "job_title": new_title,
                    "experience": new_experience,
                    "job_description": new_description
                }

                st.success("Reranking requests completed!")


# ================= FOOTER =================

st.markdown("""
<div class="footer">
    NEXUS AI RESUME INTELLIGENCE<br>
    POWERED BY N8N AUTOMATION
</div>
""", unsafe_allow_html=True)