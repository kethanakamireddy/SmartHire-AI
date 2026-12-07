
import streamlit as st
from html import escape

from modules.resume_parser import extract_resume_text
from modules.skill_extractor import extract_skills
from modules.job_matcher import analyze_job_match

from database import (
    initialize_database,
    save_analysis,
    get_history
)

# ==========================================
# PAGE CONFIGURATION
# ==========================================

st.set_page_config(
    page_title="SmartHire AI",
    page_icon="🤖",
    layout="wide",
    initial_sidebar_state="expanded"
)

initialize_database()

# ==========================================
# CUSTOM CSS
# ==========================================

st.markdown("""
<style>

.stApp {
    background: linear-gradient(
        135deg,
        #0B1120 0%,
        #111827 50%,
        #17132B 100%
    );
}

.block-container {
    max-width: 1250px;
    padding-top: 2rem;
    padding-bottom: 2rem;
}

[data-testid="stSidebar"] {
    background-color: #101827;
    border-right: 1px solid #263247;
}

.hero {
    padding: 40px 25px;
    text-align: center;
    background: linear-gradient(
        135deg,
        #172554,
        #312E81,
        #581C87
    );
    border: 1px solid #6366F1;
    border-radius: 22px;
    margin-bottom: 30px;
}

.hero h1 {
    font-size: 42px;
    font-weight: 800;
    color: #FFFFFF;
    margin: 0;
}

.hero h3 {
    color: #DDD6FE;
    font-weight: 500;
    margin-top: 10px;
}

.hero p {
    color: #CBD5E1;
    font-size: 16px;
}

.section-title {
    color: #F8FAFC;
    font-size: 22px;
    font-weight: 700;
    margin-bottom: 15px;
}

[data-testid="stFileUploaderDropzone"] {
    background: #151E30;
    border: 2px dashed #6366F1;
    border-radius: 15px;
    padding: 25px;
}

.stTextArea textarea {
    background: #151E30;
    border: 1px solid #334155;
    border-radius: 12px;
    color: #F8FAFC;
}

.stButton > button {
    width: 100%;
    min-height: 50px;
    background: linear-gradient(
        90deg,
        #6366F1,
        #9333EA
    );
    color: white;
    border: none;
    border-radius: 12px;
    font-size: 17px;
    font-weight: 600;
    transition: all 0.2s ease;
}

.stButton > button:hover {
    background: linear-gradient(
        90deg,
        #4F46E5,
        #7E22CE
    );
    box-shadow: 0 5px 25px #6366F155;
    color: white;
}

[data-testid="stMetric"] {
    background: #151E30;
    border: 1px solid #334155;
    padding: 25px;
    border-radius: 16px;
}

[data-testid="stMetricValue"] {
    color: #C4B5FD;
    font-size: 36px;
    font-weight: 700;
}

.score-container {
    background: #151E30;
    border: 1px solid #334155;
    border-radius: 18px;
    padding: 25px;
    text-align: center;
    margin-top: 15px;
    margin-bottom: 20px;
}

.score-circle {
    width: 170px;
    height: 170px;
    border-radius: 50%;
    margin: 20px auto;
    display: flex;
    align-items: center;
    justify-content: center;
}

.score-inner {
    width: 140px;
    height: 140px;
    background: #151E30;
    border-radius: 50%;
    display: flex;
    flex-direction: column;
    align-items: center;
    justify-content: center;
}

.score-value {
    font-size: 32px;
    font-weight: 800;
    color: white;
}

.score-label {
    color: #94A3B8;
    font-size: 13px;
}

.skill-panel {
    background: #151E30;
    border: 1px solid #334155;
    border-radius: 15px;
    padding: 22px;
    min-height: 150px;
}

.matched-tag {
    display: inline-block;
    background: #064E3B;
    color: #6EE7B7;
    border: 1px solid #059669;
    border-radius: 20px;
    padding: 7px 15px;
    margin: 5px;
    font-size: 14px;
}

.missing-tag {
    display: inline-block;
    background: #450A0A;
    color: #FCA5A5;
    border: 1px solid #DC2626;
    border-radius: 20px;
    padding: 7px 15px;
    margin: 5px;
    font-size: 14px;
}

.footer {
    text-align: center;
    color: #94A3B8;
    padding: 25px;
    font-size: 13px;
}

#MainMenu {
    visibility: hidden;
}

footer {
    visibility: hidden;
}

</style>
""", unsafe_allow_html=True)

# ==========================================
# SIDEBAR
# ==========================================

with st.sidebar:

    st.title("🤖 SmartHire AI")

    st.caption("Resume Intelligence Platform")

    st.divider()

    st.markdown("### 🏠 Dashboard")

    st.markdown("""
    - 📄 Resume Analyzer
    - 🎯 Job Matching
    - 🧠 Skill Analysis
    - 📚 Analysis History
    """)

    st.divider()

    st.markdown("### 💡 How It Works")

    st.markdown("""
    1. Upload your resume.
    2. Enter the job description.
    3. Analyze your resume.
    4. Discover your skill gaps.
    """)

    st.divider()

    st.markdown("### ⚙️ Technology")

    st.caption("Python • Streamlit • SQLite")

    st.caption("SmartHire AI | Version 1.0")

# ==========================================
# HERO SECTION
# ==========================================

st.markdown("""
<div class="hero">
    <h1>🤖 SmartHire AI</h1>
    <h3>AI-Powered Resume Analyzer & Job Matcher</h3>
    <p>
        Analyze your resume, discover skill gaps
        and prepare for your next career opportunity.
    </p>
</div>
""", unsafe_allow_html=True)

# ==========================================
# INPUT SECTION
# ==========================================

left_col, right_col = st.columns(2, gap="large")

with left_col:

    st.markdown(
        '<div class="section-title">📄 Upload Your Resume</div>',
        unsafe_allow_html=True
    )

    uploaded_file = st.file_uploader(
        "Choose your resume",
        type=["pdf"],
        help="Upload a PDF resume for analysis."
    )

    if uploaded_file is not None:

        st.success(f"Uploaded: {uploaded_file.name}")

        st.caption(
            f"File size: {uploaded_file.size / 1024:.2f} KB"
        )

    else:

        st.caption("Supported file format: PDF")

with right_col:

    st.markdown(
        '<div class="section-title">💼 Job Description</div>',
        unsafe_allow_html=True
    )

    job_description = st.text_area(
        "Enter target job description",
        height=220,
        placeholder=(
            "Paste the complete job description "
            "including required skills and qualifications..."
        )
    )

st.write("")

# ==========================================
# ANALYZE RESUME
# ==========================================

if st.button(
    "✨ Analyze My Resume",
    type="primary"
):

    if uploaded_file is None:

        st.error("Please upload your resume PDF.")

    elif not job_description.strip():

        st.error("Please enter a job description.")

    else:

        try:

            with st.spinner("Analyzing your resume..."):

                resume_text = extract_resume_text(
                    uploaded_file
                )

                if not resume_text.strip():

                    st.error(
                        "No readable text found in PDF."
                    )

                    st.stop()

                resume_skills = extract_skills(
                    resume_text
                )

                job_skills = extract_skills(
                    job_description
                )

                if not resume_skills:

                    st.warning(
                        "No recognized skills found in resume."
                    )

                result = analyze_job_match(
                    resume_text,
                    job_description,
                    resume_skills,
                    job_skills
                )

                save_analysis(
                    uploaded_file.name,
                    result["score"],
                    result["matched"],
                    result["missing"]
                )

                st.session_state["analysis_result"] = result
                st.session_state["resume_name"] = uploaded_file.name

            st.success(
                "Analysis completed and saved successfully!"
            )

        except Exception as error:

            st.error(
                f"Something went wrong: {error}"
            )

# ==========================================
# ANALYSIS DASHBOARD
# ==========================================

if "analysis_result" in st.session_state:

    result = st.session_state["analysis_result"]

    score = float(result["score"])

    safe_score = min(max(score, 0), 100)

    matched = result["matched"]

    missing = result["missing"]

    st.divider()

    st.header("📊 Resume Analysis Dashboard")

    st.caption(
        f"Resume: {st.session_state['resume_name']}"
    )

    col1, col2, col3 = st.columns(3)

    col1.metric(
        "🎯 Overall Match",
        f"{score:.2f}%"
    )

    col2.metric(
        "✅ Matched Skills",
        len(matched)
    )

    col3.metric(
        "❌ Missing Skills",
        len(missing)
    )

    # ======================================
    # CIRCULAR MATCH SCORE
    # ======================================

    if score >= 75:

        score_color = "#10B981"

        score_status = "High Match"

    elif score >= 50:

        score_color = "#F59E0B"

        score_status = "Moderate Match"

    else:

        score_color = "#EF4444"

        score_status = "Low Match"

    st.markdown(f"""
    <div class="score-container">

        <h3>Resume Match Score</h3>

        <div class="score-circle"
            style="background: conic-gradient(
                {score_color} {safe_score}%,
                #334155 {safe_score}% 100%
            );">

            <div class="score-inner">

                <div class="score-value">
                    {score:.2f}%
                </div>

                <div class="score-label">
                    Match Score
                </div>

            </div>

        </div>

        <h3 style="color: {score_color};">
            {score_status}
        </h3>

    </div>
    """, unsafe_allow_html=True)

    # ======================================
    # SKILL ANALYSIS
    # ======================================

    skill_col1, skill_col2 = st.columns(2)

    with skill_col1:

        matched_html = "".join(
            f'<span class="matched-tag">'
            f'{escape(str(skill))}</span>'
            for skill in matched
        )

        if not matched_html:

            matched_html = "No matching skills found."

        st.markdown(f"""
        <div class="skill-panel">
            <h3 style="color: #34D399;">
                ✅ Matched Skills
            </h3>
            {matched_html}
        </div>
        """, unsafe_allow_html=True)

    with skill_col2:

        missing_html = "".join(
            f'<span class="missing-tag">'
            f'{escape(str(skill))}</span>'
            for skill in missing
        )

        if not missing_html:

            missing_html = "No recognized missing skills."

        st.markdown(f"""
        <div class="skill-panel">
            <h3 style="color: #F87171;">
                ❌ Missing Skills
            </h3>
            {missing_html}
        </div>
        """, unsafe_allow_html=True)

# ==========================================
# ANALYSIS HISTORY
# ==========================================

st.divider()

st.header("📚 Previous Analysis History")

history = get_history()

if history:

    for record in history:

        with st.expander(
            f"📄 {record[1]} | {record[2]}% Match"
        ):

            st.write(
                "**Matched Skills:**",
                record[3]
            )

            st.write(
                "**Missing Skills:**",
                record[4]
            )

            st.write(
                "**Analysis Date:**",
                record[5]
            )

else:

    st.info(
        "No previous analysis available yet. "
        "Upload a resume to get started."
    )

# ==========================================
# FOOTER
# ==========================================

st.divider()

st.markdown("""
<div class="footer">
    <strong>SmartHire AI</strong>
    <br>
    Resume Intelligence & Job Matching Platform
    <br><br>
    Built with Python & Streamlit
</div>
""", unsafe_allow_html=True)