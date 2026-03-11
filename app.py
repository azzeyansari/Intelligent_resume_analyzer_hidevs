import streamlit as st
import os
import tempfile
from src.parser import ResumeParser
from src.rag_engine import RAGEngine
import pandas as pd
import plotly.express as px

# Validations
if "GROQ_API_KEY" not in os.environ:
    os.environ["GROQ_API_KEY"] = ""

st.set_page_config(page_title="Nexus Resume Matcher", layout="wide")

st.markdown("""
    <style>
    @import url('https://fonts.googleapis.com/css2?family=Orbitron:wght@400;700&family=Rajdhani:wght@300;500;700&display=swap');

    /* Main Background: Midnight Violet & Cyber Noir */
    .stApp {
        background: linear-gradient(135deg, #0d0221 0%, #1a0b2e 50%, #241738 100%);
        color: #e0e0e0;
        font-family: 'Rajdhani', sans-serif;
    }
    
    /* Typography */
    .main-title {
        font-size: 4rem;
        font-weight: 700;
        font-family: 'Orbitron', sans-serif;
        background: linear-gradient(90deg, #00f5ff, #ff007f);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        margin-bottom: 5px;
        text-align: center;
        letter-spacing: 2px;
        filter: drop-shadow(0 0 15px rgba(0, 245, 255, 0.4));
    }
    .sub-header {
        font-size: 1.4rem;
        color: #ff007f;
        margin-bottom: 40px;
        text-align: center;
        font-weight: 300;
        letter-spacing: 4px;
        text-transform: uppercase;
        font-family: 'Orbitron', sans-serif;
    }
    
    /* Text Globals */
    h1, h2, h3, h4, h5, h6, .stMarkdown, p, li {
        color: #ffffff !important;
        font-family: 'Rajdhani', sans-serif;
    }
    .stTextInput > label, .stTextArea > label, .stFileUploader > label {
        color: #00f5ff !important;
        font-weight: 700;
        text-transform: uppercase;
        letter-spacing: 1px;
    }
    small, .caption {
        color: #a0a0a0 !important;
    }
    
    /* Card Styling - Cyber Glassmorphism */
    .card {
        padding: 20px;
        border-radius: 15px;
        background: rgba(13, 2, 33, 0.7);
        border: 1px solid rgba(0, 245, 255, 0.3);
        box-shadow: 0 0 15px rgba(0, 245, 255, 0.1);
        backdrop-filter: blur(10px);
        margin-bottom: 10px;
    }
    .card:hover {
        transform: translateY(-5px);
        border-color: rgba(0, 245, 255, 0.5);
    }
    
    /* Inputs */
    .stTextArea textarea, .stTextInput input {
        background-color: rgba(13, 2, 33, 0.8) !important;
        color: #ffffff !important;
        border: 1px solid rgba(0, 245, 255, 0.3) !important;
        border-radius: 10px !important;
    }
    .stTextArea textarea:focus, .stTextInput input:focus {
        border-color: #ff007f !important;
        box-shadow: 0 0 15px rgba(255, 0, 127, 0.4) !important;
    }
    
    /* Sidebar */
    section[data-testid="stSidebar"] {
        background-color: #080114;
        border-right: 1px solid rgba(160, 32, 240, 0.3);
    }
    
    /* Buttons */
    .stButton>button {
        background: linear-gradient(90deg, #00f5ff 0%, #ff007f 100%);
        color: #ffffff !important;
        border: none;
        padding: 15px 35px;
        border-radius: 8px;
        font-weight: 700;
        font-family: 'Orbitron', sans-serif;
        text-transform: uppercase;
        letter-spacing: 2px;
        transition: all 0.4s cubic-bezier(0.175, 0.885, 0.32, 1.275);
    }
    .stButton>button:hover {
        transform: scale(1.05) translateY(-2px);
        box-shadow: 0 0 30px rgba(0, 245, 255, 0.6), 0 0 15px rgba(255, 0, 127, 0.4);
        color: #ffffff !important;
    }
    
    /* Metric Cards */
    div[data-testid="stMetricValue"] {
        color: #00f5ff !important;
        font-family: 'Orbitron', sans-serif;
        text-shadow: 0 0 10px rgba(0, 245, 255, 0.4);
    }
    
    /* Custom divider */
    hr {
        border-top: 2px solid rgba(0, 245, 255, 0.1) !important;
    }
    </style>
    <div class="main-title">NEXUS RESUME MATCHER</div>
    <div class="sub-header">Precision Talent Intelligence Engine</div>
""", unsafe_allow_html=True)

# Sidebar
with st.sidebar:
    st.markdown("### Configuration")
    
    # Check if key exists
    has_key = bool(os.environ.get("GROQ_API_KEY"))
    
    # Use expander to hide the key input
    with st.expander("API Settings", expanded=not has_key):
        api_key_input = st.text_input("Groq API Key", type="password", value=os.environ.get("GROQ_API_KEY", ""))
        if api_key_input:
            os.environ["GROQ_API_KEY"] = api_key_input
            st.success("API Key saved for session")
    
    st.markdown("---")
    st.markdown("Upload your resume and a job description to get a detailed match analysis.")

# Initialize modules
parser = ResumeParser()
# We initialize RAG engine only when needed effectively, or check for key

# Input Section
col1, col2 = st.columns([1, 1])

with col1:
    st.markdown("""
        <div class="card">
            <h3 style="color: #00f5ff; margin-bottom: 20px;">1. JOB SPECIFICATION</h3>
        </div>
    """, unsafe_allow_html=True)
    job_description = st.text_area("Paste requirements here", height=300, placeholder="Enter target role details...", label_visibility="collapsed")

with col2:
    st.markdown("""
        <div class="card">
            <h3 style="color: #00f5ff; margin-bottom: 20px;">2. RESUME UPLOAD</h3>
        </div>
    """, unsafe_allow_html=True)
    uploaded_file = st.file_uploader("Upload Profile", type=["pdf", "docx", "txt"], label_visibility="collapsed")
    st.info("Supported: PDF, DOCX, TXT")

if st.button("Analyze Resume", type="primary"):
    if not os.environ.get("GROQ_API_KEY"):
        st.error("Please enter your Groq API Key in the sidebar.")
    elif not job_description:
        st.warning("Please provide a Job Description.")
    elif not uploaded_file:
        st.warning("Please upload a resume.")
    else:
        with st.spinner("Analyzing..."):
            try:
                # Save uploaded file temporarily
                with tempfile.NamedTemporaryFile(delete=False, suffix=f".{uploaded_file.name.split('.')[-1]}") as tmp_file:
                    tmp_file.write(uploaded_file.getbuffer())
                    tmp_path = tmp_file.name

                # Parse Resume
                resume_text = parser.parse(tmp_path)
                
                # Cleanup temp file
                os.remove(tmp_path)
                
                # Initialize RAG Engine
                rag_engine = RAGEngine()
                
                # Validate if it's a resume
                with st.spinner("Verifying document type..."):
                    if not rag_engine.validate_resume(resume_text):
                        st.error("The uploaded document does not appear to be a valid Resume or CV. Please upload a valid resume.")
                        st.stop()
                
                # Analyze with RAG Engine
                analysis_result = rag_engine.analyze_resume(resume_text, job_description)

                # Display Results
                st.success("Analysis Complete!")
                
                # Display Score
                score = analysis_result.get("match_score", 0)
                st.metric(label="Match Score", value=f"{score}/100")
                
                # Progress Bar
                st.progress(score / 100)
                
                # Detailed Breakdown with Radar Chart
                breakdown = analysis_result.get("match_breakdown", {})
                if breakdown:
                    st.divider()
                    st.subheader("Match Analysis Visualization")
                    
                    # Create DataFrame for Plotly
                    data = pd.DataFrame(dict(
                        r=[
                            breakdown.get('skills_match', 0),
                            breakdown.get('experience_match', 0),
                            breakdown.get('education_match', 0),
                            breakdown.get('communication_style', 0),
                            breakdown.get('skills_match', 0) # Close the loop
                        ],
                        theta=['Skills', 'Experience', 'Education', 'Communication', 'Skills']
                    ))
                    
                    fig = px.line_polar(data, r='r', theta='theta', line_close=True, range_r=[0, 100])
                    fig.update_traces(fill='toself', fillcolor='rgba(0, 245, 255, 0.3)', line_color='#ff007f', line_width=3)
                    fig.update_layout(
                        paper_bgcolor='rgba(0,0,0,0)',
                        plot_bgcolor='rgba(0,0,0,0)',
                        polar=dict(
                            bgcolor='rgba(13, 2, 33, 0.5)',
                            radialaxis=dict(visible=True, range=[0, 100], gridcolor='rgba(0, 245, 255, 0.1)', tickfont=dict(color='#00f5ff')),
                            angularaxis=dict(gridcolor='rgba(0, 245, 255, 0.1)', tickfont=dict(color='#00f5ff'))
                        ),
                        showlegend=False,
                        height=450,
                        margin=dict(l=80, r=80, t=40, b=40)
                    )
                    
                    # Display Chart and Metrics side-by-side
                    viz_col1, viz_col2 = st.columns([1.5, 1])
                    with viz_col1:
                        st.plotly_chart(fig, use_container_width=True)
                    with viz_col2:
                        st.caption("Score Breakdown")
                        st.progress(breakdown.get('skills_match', 0) / 100, text=f"Skills: {breakdown.get('skills_match', 0)}%")
                        st.progress(breakdown.get('experience_match', 0) / 100, text=f"Experience: {breakdown.get('experience_match', 0)}%")
                        st.progress(breakdown.get('education_match', 0) / 100, text=f"Education: {breakdown.get('education_match', 0)}%")
                        st.progress(breakdown.get('communication_style', 0) / 100, text=f"Communication: {breakdown.get('communication_style', 0)}%")
                
                # Resume Improvements
                improvements = analysis_result.get("resume_improvements", [])
                if improvements:
                    st.divider()
                    st.subheader("Resume Refinement Suggestions")
                    for item in improvements:
                        with st.expander(f"Improvement for: {item.get('section', 'General')}"):
                            st.write(f"**Suggestion:** {item.get('suggestion')}")
                            st.info(f"**Example Rewrite:** {item.get('example')}")

                # Layout for details
                st.divider()
                st.subheader("Skills Analysis")
                res_col1, res_col2 = st.columns(2)
                
                with res_col1:
                    st.info("### Matching Skills")
                    for skill in analysis_result.get("matching_skills", []):
                        st.write(f"- {skill}")

                with res_col2:
                    st.warning("### Missing Skills")
                    for skill in analysis_result.get("missing_skills", []):
                        st.write(f"- {skill}")
                
                st.divider()
                st.subheader("Summary")
                st.markdown(f"""
                <div class="card">
                    {analysis_result.get("summary", "No summary available.")}
                </div>
                """, unsafe_allow_html=True)
                
                st.subheader("Recommendation")
                rec = analysis_result.get("recommendation", "N/A")
                if rec.lower() == "hire":
                    st.success(f"**{rec}**")
                elif rec.lower() == "interview":
                    st.warning(f"**{rec}**")
                else:
                    st.error(f"**{rec}**")
                
                questions = analysis_result.get("interview_questions", [])
                if questions:
                    st.divider()
                    st.subheader("Interview Preparation Hub")
                    st.markdown("ask specific questions tailored to your profile to help you **crack the interview**.")
                    
                    for i, item in enumerate(questions, 1):
                        # Handle both simple string (fallback) and new dict format
                        if isinstance(item, str):
                            q_text = item
                            q_context = "General fit"
                            q_tip = "Use the STAR method (Situation, Task, Action, Result) to structure your answer."
                        else:
                            q_text = item.get("question", "Question")
                            q_context = item.get("context", "Relevant to your background")
                            q_tip = item.get("answer_tip", "Be confident and concise.")

                        with st.expander(f"**Q{i}: {q_text}**"):
                            st.markdown(f"**Why this question?**\n\n_{q_context}_")
                            st.info(f"**Pro Tip:** {q_tip}")
                    
            except Exception as e:
                st.error(f"An error occurred: {str(e)}")
                import traceback
                st.text(traceback.format_exc())
