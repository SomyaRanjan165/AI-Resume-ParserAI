"""
AI Resume Parser Pro - Cinematic AI Dashboard
Advanced AI-powered resume parsing and analysis system
"""

import streamlit as st
import pdfplumber
import pandas as pd
import spacy
import re
import os
import io
import time
from pathlib import Path
from typing import Dict, List, Optional

# ============================================================================
# CONFIGURATION & INITIALIZATION
# ============================================================================

st.set_page_config(
    page_title="AI Resume Parser Pro",
    page_icon="⚡",
    layout="wide",
    initial_sidebar_state="expanded"
)

st.markdown(r"""
<style>
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700;800&family=Space+Grotesk:wght@400;600;700&display=swap');
    :root{--primary:#00d9ff;--secondary:#9945ff;--accent:#00ffd5;--bg-dark:#050615;--text-primary:#ffffff;--text-secondary:#a0aec0;--border-color:rgba(0,217,255,0.08)}

    html,body,[data-testid="stAppViewContainer"]{background:#050615;color:var(--text-primary);font-family:'Inter',sans-serif}
    .bg-anim{position:fixed;inset:0;z-index:-2;pointer-events:none;background:linear-gradient(120deg,rgba(0,217,255,0.02),rgba(153,69,255,0.02),rgba(0,255,213,0.01));background-size:300% 300%;animation:gradientShift 14s ease infinite}
    @keyframes gradientShift{0%{background-position:0% 50%}50%{background-position:100% 50%}100%{background-position:0% 50%}}

    /* Particles canvas layer */
    .particles{position:fixed;top:0;left:0;width:100%;height:100%;z-index:-1;pointer-events:none;opacity:0.12}

    /* Glass cards */
    .glass-card{background:linear-gradient(180deg,rgba(26,31,58,0.6),rgba(31,27,71,0.35));border:1px solid var(--border-color);border-radius:16px;padding:20px;backdrop-filter:blur(8px);box-shadow:0 12px 40px rgba(0,0,0,0.45);transition:transform .28s,box-shadow .28s}
    .glass-card:hover{transform:translateY(-6px);box-shadow:0 18px 60px rgba(0,217,255,0.12),0 6px 24px rgba(0,0,0,0.6)}

    /* Hero */
    .hero-container{padding:56px;border-radius:18px;margin-bottom:34px;text-align:center;border:1px solid var(--border-color);backdrop-filter:blur(10px)}
    .hero-title{font-family:'Space Grotesk',sans-serif;font-weight:800;font-size:3.2rem;color:transparent;background:linear-gradient(90deg,var(--primary),var(--secondary),var(--accent));-webkit-background-clip:text;background-clip:text;animation:float 4s ease-in-out infinite}
    .hero-sub{color:var(--text-secondary);margin-top:10px;font-size:1.05rem}

    /* Upload area styling */
    .upload-area{border-radius:16px;padding:36px;border:2px dashed rgba(0,217,255,0.14);transition:all .28s;display:flex;align-items:center;justify-content:center;flex-direction:column}
    .upload-area:hover{box-shadow:0 12px 40px rgba(0,217,255,0.08);border-color:var(--accent)}
    .upload-cta{font-size:1.1rem;color:var(--text-secondary);margin-top:10px}

    /* Spinner */
    .custom-spinner{width:72px;height:72px;border-radius:50%;display:inline-block;position:relative}
    .custom-spinner:before{content:'';position:absolute;inset:0;border-radius:50%;background:conic-gradient(from 0deg,var(--primary),var(--secondary),var(--accent));filter:blur(10px);opacity:.9;animation:spin 1.6s linear infinite}
    .spinner-core{width:40px;height:40px;border-radius:50%;background:linear-gradient(180deg,#081124,#0f1530);position:absolute;top:50%;left:50%;transform:translate(-50%,-50%);box-shadow:inset 0 1px 0 rgba(255,255,255,0.02)}
    @keyframes spin{0%{transform:rotate(0)}100%{transform:rotate(360deg)}}

    /* Dataframe tweaks */
    [data-testid="stDataFrame"]{background:transparent!important;border-radius:12px!important}

    /* Footer */
    .footer{padding:30px;border-top:1px solid var(--border-color);margin-top:48px;color:var(--text-secondary);text-align:center}

    /* Button hover */
    .stButton>button:hover{transform:translateY(-3px);box-shadow:0 14px 50px rgba(0,217,255,0.12)}

    @keyframes float{0%,100%{transform:translateY(0)}50%{transform:translateY(-6px)}}
</style>

<div class="bg-anim"></div>
<canvas class="particles" id="particlesCanvas"></canvas>

<script>
// Simple particle animation for background
const canvas=document.getElementById('particlesCanvas');if(canvas){const ctx=canvas.getContext('2d');let w=canvas.width=innerWidth,h=canvas.height=innerHeight;window.addEventListener('resize',()=>{w=canvas.width=innerWidth;h=canvas.height=innerHeight});const ps=[];for(let i=0;i<90;i++)ps.push({x:Math.random()*w,y:Math.random()*h,r:Math.random()*1.6+0.3,dx:(Math.random()-0.5)*0.4,dy:(Math.random()-0.5)*0.4,a:Math.random()*0.6});function loop(){ctx.clearRect(0,0,w,h);ps.forEach(p=>{p.x+=p.dx;p.y+=p.dy;if(p.x<0)p.x=w; if(p.x>w)p.x=0; if(p.y<0)p.y=h; if(p.y>h)p.y=0;ctx.beginPath();ctx.fillStyle='rgba(0,217,255,'+p.a+')';ctx.arc(p.x,p.y,p.r,0,Math.PI*2);ctx.fill()});requestAnimationFrame(loop)}loop();}
</script>
""", unsafe_allow_html=True)


# ============================================================================
# BACKEND FUNCTIONS - Resume Processing
# ============================================================================

@st.cache_resource
def load_spacy_model():
    """Load spaCy English model with caching."""
    try:
        return spacy.load("en_core_web_sm")
    except OSError:
        with st.spinner("🔄 Downloading spaCy model... This happens only once"):
            os.system("python -m spacy download en_core_web_sm")
        return spacy.load("en_core_web_sm")

# Initialize spaCy
nlp = load_spacy_model()

# Predefined skills database
SKILLS_LIST = [
    "python", "java", "c", "c++", "html", "css", "javascript", "sql",
    "mysql", "mongodb", "php", "react", "nodejs", "machine learning",
    "deep learning", "data analysis", "data science", "artificial intelligence",
    "nlp", "computer vision", "tensorflow", "keras", "pandas", "numpy",
    "opencv", "cyber security", "network security", "ethical hacking", "iot",
    "embedded systems", "cloud computing", "aws", "firebase", "git", "github",
    "linux", "problem solving", "communication", "teamwork", "leadership",
    "critical thinking", "docker", "kubernetes", "rest api", "fastapi",
    "django", "flask", "bootstrap", "vue", "angular", "typescript"
]

def extract_text_from_pdf(pdf_file) -> Optional[str]:
    """
    Extract all text from a PDF file.
    
    Args:
        pdf_file: File-like object or path to PDF
        
    Returns:
        Extracted text or None if error occurs
    """
    try:
        text = ""
        with pdfplumber.open(pdf_file) as pdf:
            for page in pdf.pages:
                extracted = page.extract_text()
                if extracted:
                    text += extracted + "\n"
        return text if text.strip() else None
    except Exception as e:
        st.error(f"Error extracting PDF text: {str(e)}")
        return None

def extract_name(text: str) -> str:
    """Extract name using spaCy NER."""
    try:
        doc = nlp(text[:1000])  # Limit to first 1000 chars for efficiency
        for ent in doc.ents:
            if ent.label_ == "PERSON":
                return ent.text
        return "Not Found"
    except Exception as e:
        return "Error"

def extract_email(text: str) -> str:
    """Extract email using regex."""
    try:
        emails = re.findall(
            r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}",
            text
        )
        return emails[0] if emails else "Not Found"
    except Exception:
        return "Not Found"

def extract_phone(text: str) -> str:
    """Extract phone number using regex."""
    try:
        phones = re.findall(
            r"\+?\d[\d\s\-]{8,}\d",
            text
        )
        return phones[0] if phones else "Not Found"
    except Exception:
        return "Not Found"

def extract_skills(text: str, skills_list: List[str]) -> List[str]:
    """Extract skills using direct matching and NLP."""
    try:
        text_lower = text.lower()
        doc = nlp(text_lower[:5000])  # Limit for efficiency
        noun_chunks = [chunk.text.lower() for chunk in doc.noun_chunks]
        
        detected_skills = set()
        
        # Direct matching
        for skill in skills_list:
            if skill.lower() in text_lower:
                detected_skills.add(skill)
        
        # NLP noun chunk matching
        for chunk in noun_chunks:
            for skill in skills_list:
                if skill.lower() in chunk:
                    detected_skills.add(skill)
        
        return list(detected_skills)
    except Exception:
        return []

def extract_education(text: str) -> List[str]:
    """Extract education information."""
    try:
        education_keywords = [
            "b.tech", "m.tech", "bachelor", "master", "bca", "mca",
            "bsc", "msc", "phd", "diploma", "higher secondary",
            "secondary school", "cbse", "icse", "bba", "mba",
            "ca", "cs", "chartered", "institute"
        ]
        
        education = []
        lines = text.lower().split("\n")
        
        for line in lines:
            for keyword in education_keywords:
                if keyword in line and len(line.strip()) > 5:
                    education.append(line.strip())
                    break
        
        return list(set(education))
    except Exception:
        return []

def calculate_resume_score(parsed_data: Dict) -> int:
    """Calculate resume score based on extracted data."""
    score = 0
    
    # Skills score
    skills = parsed_data.get("Skills", "")
    if skills and skills != "Not Found":
        skill_count = len(skills) if isinstance(skills, list) else len(skills.split(","))
        score += min(skill_count * 5, 30)  # Max 30 points
    
    # Education score
    education = parsed_data.get("Education", "")
    if education and education != "Not Found":
        score += 20
    
    # Email score
    if parsed_data.get("Email", "") != "Not Found":
        score += 15
    
    # Phone score
    if parsed_data.get("Phone", "") != "Not Found":
        score += 15
    
    # Name score
    if parsed_data.get("Name", "") != "Not Found":
        score += 20
    
    return min(score, 100)

def parse_resume(pdf_file, file_name: str) -> Optional[Dict]:
    """
    Parse a resume PDF and extract all information.
    
    Args:
        pdf_file: File-like object
        file_name: Name of the file
        
    Returns:
        Dictionary with parsed resume data or None if error
    """
    text = extract_text_from_pdf(pdf_file)
    
    if not text:
        return None
    
    skills = extract_skills(text, SKILLS_LIST)
    education = extract_education(text)
    
    parsed_data = {
        "File Name": file_name,
        "Name": extract_name(text),
        "Email": extract_email(text),
        "Phone": extract_phone(text),
        "Skills": ", ".join(skills) if skills else "Not Found",
        "Education": ", ".join(education[:3]) if education else "Not Found"  # Limit to 3
    }
    
    parsed_data["Resume Score"] = calculate_resume_score(parsed_data)
    
    return parsed_data

# ============================================================================
# STREAMLIT UI - CINEMATIC DARK DASHBOARD
# ============================================================================

# ===== HERO SECTION =====
st.markdown("""
<div class="hero-container">
    <div style="display:flex;align-items:center;justify-content:center;gap:14px;margin-bottom:18px">
        <div style="width:72px;height:72px;border-radius:16px;background:linear-gradient(135deg,#00112255,#00224433);display:flex;align-items:center;justify-content:center;box-shadow:0 8px 30px rgba(0,0,0,0.5)">
            <svg width="36" height="36" viewBox="0 0 24 24" fill="none" xmlns="http://www.w3.org/2000/svg"><path d="M12 2L15 8L22 9L17 14L18 21L12 18L6 21L7 14L2 9L9 8L12 2Z" fill="#00d9ff"/></svg>
        </div>
    </div>
    <div class="hero-title">⚡ AI Resume Parser Pro</div>
    <div class="hero-sub">Cinematic AI-Powered Recruitment Platform</div>
    <div style="margin-top:14px;color:var(--text-secondary);max-width:760px;margin-left:auto;margin-right:auto">Advanced resume parsing powered by machine learning • Extract insights in seconds • Designed for portfolio demos and startup showcases</div>
</div>
""", unsafe_allow_html=True)

# ===== SIDEBAR CONFIGURATION =====
with st.sidebar:
    st.markdown("---")
    st.subheader("⚙️  System Configuration")
    st.markdown("---")
    
    max_files = st.slider(
        "📊 Max files to process",
        min_value=1,
        max_value=20,
        value=5,
        help="Limit files for optimal performance"
    )
    
    st.markdown("---")
    st.subheader("🎯 Features")
    st.markdown("""
    ✨ **What this system extracts:**
    - 👤 Candidate Name (NLP-powered)
    - 📧 Email & Phone Detection
    - 🛠️ Technical Skills (50+ database)
    - 🎓 Education & Qualifications
    - ⭐ AI Resume Score (0-100)
    - 📊 Advanced Analytics
    """)
    
    st.markdown("---")
    st.subheader("📖 Quick Guide")
    st.markdown("""
    **Step 1:** Upload PDF resumes
    **Step 2:** Click "Parse Resumes"
    **Step 3:** View AI-generated insights
    **Step 4:** Download results
    """)
    
    st.markdown("---")
    st.subheader("🔧 System Info")
    col1, col2 = st.columns(2)
    with col1:
        st.caption("🤖 AI Engine: spaCy")
    with col2:
        st.caption("📚 Skills DB: 50+")

# ===== MAIN UPLOAD SECTION =====
st.markdown("<br>", unsafe_allow_html=True)

col1, col2 = st.columns([3, 1])

with col1:
    st.markdown("""
    <div style="margin-bottom: 12px; display:flex;align-items:center;justify-content:space-between">
      <h3 style="color: #00d9ff; font-size: 1.2rem; margin: 0;">📤 Upload & Parse</h3>
      <div style="color:var(--text-secondary);font-size:0.95rem">Max: {max_files}</div>
    </div>
    """.format(max_files=max_files), unsafe_allow_html=True)

    st.markdown("""
    <div class="upload-area glass-card">
      <svg width="48" height="48" viewBox="0 0 24 24" fill="none"><path d="M12 2L12 13" stroke="#00d9ff" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"/><path d="M5 12L12 5L19 12" stroke="#9945ff" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"/><path d="M21 16v2a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2v-2" stroke="#00ffd5" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"/></svg>
      <div class="upload-cta">Drag & drop PDF resumes here, or click to browse</div>
    </div>
    """, unsafe_allow_html=True)

    uploaded_files = st.file_uploader(
        "Upload resumes",
        type=["pdf"],
        accept_multiple_files=True,
        help=f"Upload up to {max_files} high-quality PDF resumes",
        label_visibility="collapsed"
    )

with col2:
    st.markdown("<br>", unsafe_allow_html=True)
    if uploaded_files:
        st.markdown(f"""
        <div class="stat-card">
            <div class="stat-number">{min(len(uploaded_files), max_files)}</div>
            <div class="stat-label">Files Ready</div>
        </div>
        """, unsafe_allow_html=True)
    else:
        st.markdown(f"""
        <div class="stat-card">
            <div class="stat-number">0</div>
            <div class="stat-label">Files Selected</div>
        </div>
        """, unsafe_allow_html=True)

st.markdown("<br>", unsafe_allow_html=True)

# ===== PARSE BUTTON & PROCESSING =====
if uploaded_files:
    col1, col2, col3, col4 = st.columns([2, 2, 2, 1])
    
    with col1:
        parse_button = st.button(
            "🚀 Parse Resumes", 
            use_container_width=True, 
            type="primary",
            key="parse_btn"
        )
    
    with col2:
        if "parsed_resumes" in st.session_state and st.session_state.parsed_resumes:
            reset_button = st.button("🔄 Clear Results", use_container_width=True, key="reset_btn")
            if reset_button:
                st.session_state.parsed_resumes = []
                st.session_state.errors = []
                st.rerun()
    
    with col3:
        if "parsed_resumes" in st.session_state and st.session_state.parsed_resumes:
            st.button("💾 Auto Export CSV", use_container_width=True, disabled=True)
    
    st.markdown("<br>", unsafe_allow_html=True)
    
    if parse_button:
        files_to_process = uploaded_files[:max_files]
        
        if len(files_to_process) > 0:
            # Animated progress section
            st.markdown("""
            <div style="margin: 30px 0;display:flex;gap:14px;align-items:center;">
                <div style="display:flex;align-items:center;gap:14px">
                  <div class="custom-spinner"><div class="spinner-core"></div></div>
                  <div style="color:#00d9ff;font-weight:600;font-size:1.05rem">⚡ Processing Resumes...</div>
                </div>
            </div>
            """, unsafe_allow_html=True)
            
            progress_container = st.container()
            status_container = st.container()
            
            parsed_resumes = []
            errors = []
            
            with progress_container:
                progress_bar = st.progress(0)
                
                for idx, uploaded_file in enumerate(files_to_process):
                    progress = (idx + 1) / len(files_to_process)
                    progress_bar.progress(progress)
                    
                    with status_container:
                        st.markdown(f"""
                        <div style="padding: 10px; background: rgba(0, 217, 255, 0.05); border-radius: 8px; margin-bottom: 10px;">
                            <p style="margin: 0; color: #00d9ff; font-weight: 500;">
                            📄 Processing: <span style="color: #9945ff;">{uploaded_file.name}</span> 
                            <span style="color: #a0aec0;">({idx + 1}/{len(files_to_process)})</span>
                            </p>
                        </div>
                        """, unsafe_allow_html=True)
                    
                    try:
                        with st.spinner(f"🔍 Extracting data..."):
                                parsed_data = parse_resume(uploaded_file, uploaded_file.name)
                        
                        if parsed_data:
                            parsed_resumes.append(parsed_data)
                        else:
                            errors.append(f"Could not extract text from {uploaded_file.name}")
                    
                    except Exception as e:
                        errors.append(f"Error processing {uploaded_file.name}: {str(e)}")
            
            # Store in session state
            st.session_state.parsed_resumes = parsed_resumes
            st.session_state.errors = errors
            
            st.markdown("<br>", unsafe_allow_html=True)
            
            # Success notification
            if parsed_resumes:
                st.markdown(f"""
                <div style="
                    background: linear-gradient(135deg, rgba(16, 185, 129, 0.15) 0%, rgba(0, 217, 255, 0.1) 100%);
                    border: 1px solid rgba(16, 185, 129, 0.5);
                    border-radius: 12px;
                    padding: 20px;
                    margin-bottom: 30px;
                ">
                    <h3 style="color: #10b981; margin: 0 0 10px 0;">✅ Success!</h3>
                    <p style="color: #a0aec0; margin: 0;">Successfully parsed <span style="color: #10b981; font-weight: 600;">{len(parsed_resumes)}</span> resume(s)</p>
                </div>
                """, unsafe_allow_html=True)
                
                # ===== ANALYTICS DASHBOARD =====
                df_results = pd.DataFrame(parsed_resumes)
                
                st.markdown("""
                <h2 style="color: #00d9ff; font-size: 1.8rem; margin-top: 24px; margin-bottom: 20px;">📊 Analytics Dashboard</h2>
                """, unsafe_allow_html=True)
                
                # Statistics cards
                col1, col2, col3, col4, col5 = st.columns(5)
                
                with col1:
                    avg_score = df_results["Resume Score"].mean()
                    st.markdown(f"""
                    <div class="stat-card">
                        <div class="stat-number">{avg_score:.0f}</div>
                        <div class="stat-label">Avg Score</div>
                    </div>
                    """, unsafe_allow_html=True)
                
                with col2:
                    with_email = (df_results["Email"] != "Not Found").sum()
                    st.markdown(f"""
                    <div class="stat-card">
                        <div class="stat-number">{with_email}</div>
                        <div class="stat-label">Emails Found</div>
                    </div>
                    """, unsafe_allow_html=True)
                
                with col3:
                    with_phone = (df_results["Phone"] != "Not Found").sum()
                    st.markdown(f"""
                    <div class="stat-card">
                        <div class="stat-number">{with_phone}</div>
                        <div class="stat-label">Phones Found</div>
                    </div>
                    """, unsafe_allow_html=True)
                
                with col4:
                    avg_skills = df_results["Skills"].apply(
                        lambda x: len(x.split(", ")) if x != "Not Found" else 0
                    ).mean()
                    st.markdown(f"""
                    <div class="stat-card">
                        <div class="stat-number">{avg_skills:.1f}</div>
                        <div class="stat-label">Avg Skills</div>
                    </div>
                    """, unsafe_allow_html=True)
                
                with col5:
                    education_count = (df_results["Education"] != "Not Found").sum()
                    st.markdown(f"""
                    <div class="stat-card">
                        <div class="stat-number">{education_count}</div>
                        <div class="stat-label">Education Found</div>
                    </div>
                    """, unsafe_allow_html=True)
                
                st.markdown("<br>", unsafe_allow_html=True)
                
                # Results table
                st.markdown("""
                <h3 style="color: #00d9ff; font-size: 1.5rem; margin-bottom: 20px;">📋 Parsed Resume Data</h3>
                """, unsafe_allow_html=True)
                
                st.dataframe(
                    df_results,
                    use_container_width=True,
                    hide_index=True,
                    column_config={
                        "Resume Score": st.column_config.NumberColumn(
                            "Resume Score",
                            format="%d ⭐"
                        ),
                        "Email": st.column_config.TextColumn(
                            "Email",
                            width="medium"
                        ),
                        "Phone": st.column_config.TextColumn(
                            "Phone",
                            width="medium"
                        ),
                        "Skills": st.column_config.TextColumn(
                            "Skills",
                            width="large"
                        )
                    }
                )
                
                st.markdown("<br>", unsafe_allow_html=True)
                
                # Export section
                st.markdown("""
                <h3 style="color: #00d9ff; font-size: 1.5rem; margin-bottom: 20px;">💾 Export Results</h3>
                """, unsafe_allow_html=True)
                
                # Create CSV
                csv_buffer = io.StringIO()
                df_results.to_csv(csv_buffer, index=False)
                csv_data = csv_buffer.getvalue().encode()
                
                col1, col2, col3 = st.columns([2, 2, 1])
                
                with col1:
                    st.download_button(
                        label="📥 Download CSV",
                        data=csv_data,
                        file_name="parsed_resumes.csv",
                        mime="text/csv",
                        use_container_width=True
                    )
                
                with col2:
                    try:
                        with io.BytesIO() as excel_buffer:
                            with pd.ExcelWriter(excel_buffer, engine='openpyxl') as writer:
                                df_results.to_excel(writer, sheet_name='Resumes', index=False)
                            excel_data = excel_buffer.getvalue()
                        
                        st.download_button(
                            label="📊 Download Excel",
                            data=excel_data,
                            file_name="parsed_resumes.xlsx",
                            mime="application/vnd.ms-excel",
                            use_container_width=True
                        )
                    except Exception:
                        st.info("ℹ️ Excel export requires openpyxl", icon="ℹ️")
                
                st.markdown("<br>", unsafe_allow_html=True)
            
            # Show errors if any
            if errors:
                st.markdown(f"""
                <div style="
                    background: linear-gradient(135deg, rgba(239, 68, 68, 0.15) 0%, rgba(245, 158, 11, 0.1) 100%);
                    border: 1px solid rgba(239, 68, 68, 0.5);
                    border-radius: 12px;
                    padding: 20px;
                    margin-top: 20px;
                ">
                    <h3 style="color: #ef4444; margin: 0 0 10px 0;">⚠️ Processing Notes</h3>
                    <p style="color: #a0aec0; margin: 0;"><span style="color: #ef4444; font-weight: 600;">{len(errors)}</span> file(s) could not be processed</p>
                </div>
                """, unsafe_allow_html=True)
                
                for error in errors:
                    st.caption(f"❌ {error}")

else:
    # Empty state
    st.markdown("""
    <div style="text-align: center; padding: 60px 20px;">
        <h2 style="color: #a0aec0; font-size: 1.8rem; margin-bottom: 20px;">👆 Ready to get started?</h2>
        <p style="color: #a0aec0; font-size: 1.1rem; margin-bottom: 40px;">Upload your first resume PDF above to begin AI-powered analysis</p>
        
        <div style="
            background: linear-gradient(135deg, rgba(0, 217, 255, 0.1) 0%, rgba(153, 69, 255, 0.1) 100%);
            border: 1px solid rgba(0, 217, 255, 0.2);
            border-radius: 16px;
            padding: 40px;
            max-width: 600px;
            margin: 0 auto;
        ">
            <h3 style="color: #00d9ff; margin-top: 0;">✨ What happens next?</h3>
            <p style="text-align: left; color: #a0aec0; line-height: 1.8;">
                <strong style="color: #00d9ff;">🔍 Smart Analysis:</strong> Our AI extracts critical data<br>
                <strong style="color: #00d9ff;">⚡ Instant Processing:</strong> Results in seconds<br>
                <strong style="color: #00d9ff;">📊 Rich Analytics:</strong> Comprehensive candidate insights<br>
                <strong style="color: #00d9ff;">💾 Easy Export:</strong> Download as CSV or Excel
            </p>
        </div>
    </div>
    """, unsafe_allow_html=True)
    
    with st.expander("❓ How to use this system"):
        st.markdown("""
        ### 📋 Step-by-Step Guide
        
        **Step 1: Prepare Your Resumes**
        - Ensure PDFs contain selectable text (not scanned images)
        - Max 20 files per batch
        - Recommended size: <2MB per file
        
        **Step 2: Upload Files**
        - Click the upload area
        - Select PDF files
        - You can upload multiple files at once
        
        **Step 3: Parse Data**
        - Click the "Parse Resumes" button
        - Watch the AI analyze your resumes
        - Takes 2-5 seconds per resume
        
        **Step 4: Review Results**
        - View extracted information in table
        - Check analytics dashboard
        - Note any extraction issues
        
        **Step 5: Export & Use**
        - Download as CSV or Excel
        - Use data for further processing
        - Import into your ATS or database
        
        ### 🎯 What Gets Extracted
        
        | Field | Description |
        |-------|-------------|
        | **Name** | Candidate name via AI NER |
        | **Email** | Contact email address |
        | **Phone** | Contact phone number |
        | **Skills** | Technical & soft skills |
        | **Education** | Degrees & institutions |
        | **Score** | AI-calculated resume quality |
        
        ### 🔧 Tips for Best Results
        
        ✅ Use high-quality PDF files  
        ✅ Ensure text is selectable (PDFs have OCR)  
        ✅ Include standard resume sections  
        ✅ Use clear formatting and sections  
        ✅ Process 2-5 files at a time for speed  
        
        """)

st.markdown("<br><br>", unsafe_allow_html=True)

# Footer
st.markdown("""
<div class="footer">
    <div style="font-weight:700;color:#bfefff">AI Resume Parser</div>
    <div style="margin-top:6px;color:var(--text-secondary)">Built with Streamlit • spaCy NLP • Designed for demos & portfolio showcases</div>
</div>
""", unsafe_allow_html=True)
