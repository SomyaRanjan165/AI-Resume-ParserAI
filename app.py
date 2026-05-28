"""
AI Resume Parser - Streamlit Web Application
Extract and analyze resume information from multiple PDF files.
"""

import streamlit as st
import pdfplumber
import pandas as pd
import spacy
import re
import os
import io
from pathlib import Path
from typing import Dict, List, Optional

# ============================================================================
# CONFIGURATION & INITIALIZATION
# ============================================================================

st.set_page_config(
    page_title="AI Resume Parser",
    page_icon="📄",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS for modern UI
st.markdown("""
    <style>
    .main {
        padding: 0rem 0rem;
    }
    .stMetric {
        background-color: #f0f2f6;
        padding: 10px;
        border-radius: 5px;
    }
    .header-container {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        padding: 40px;
        border-radius: 10px;
        color: white;
        text-align: center;
        margin-bottom: 30px;
    }
    .header-container h1 {
        margin: 0;
        font-size: 2.5rem;
    }
    .header-container p {
        margin: 10px 0 0 0;
        font-size: 1.1rem;
        opacity: 0.9;
    }
    .success-box {
        background-color: #d4edda;
        border: 1px solid #c3e6cb;
        color: #155724;
        padding: 15px;
        border-radius: 5px;
        margin: 10px 0;
    }
    .error-box {
        background-color: #f8d7da;
        border: 1px solid #f5c6cb;
        color: #721c24;
        padding: 15px;
        border-radius: 5px;
        margin: 10px 0;
    }
    </style>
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
        st.warning("Downloading spaCy model...")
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
# STREAMLIT UI
# ============================================================================

# Header
st.markdown("""
    <div class="header-container">
        <h1>🎯 AI Resume Parser</h1>
        <p>Extract and analyze resume information from multiple PDF files</p>
    </div>
    """, unsafe_allow_html=True)

# Sidebar Configuration
with st.sidebar:
    st.header("⚙️ Configuration")
    st.markdown("---")
    
    max_files = st.slider(
        "Maximum files to upload",
        min_value=1,
        max_value=20,
        value=5,
        help="Limit the number of files to process"
    )
    
    st.markdown("---")
    st.subheader("📊 About")
    st.info(
        "This app extracts key information from resumes including:\n"
        "• Candidate Name\n"
        "• Email & Phone\n"
        "• Technical Skills\n"
        "• Education\n"
        "• Resume Score (0-100)"
    )
    
    st.markdown("---")
    st.subheader("📝 Instructions")
    st.markdown(
        "1. Upload PDF resumes\n"
        "2. Click 'Parse Resumes' button\n"
        "3. View results in the table\n"
        "4. Download as CSV"
    )

# Main Content
col1, col2 = st.columns([3, 1])

with col1:
    st.subheader("📤 Upload Resumes")
    uploaded_files = st.file_uploader(
        "Select PDF files to parse",
        type=["pdf"],
        accept_multiple_files=True,
        help=f"Upload up to {max_files} PDF files"
    )

with col2:
    st.subheader("📈 Statistics")
    if uploaded_files:
        st.metric("Files Selected", len(uploaded_files) if len(uploaded_files) <= max_files else max_files)

st.markdown("---")

# Process Button and Results
if uploaded_files:
    col1, col2, col3 = st.columns([2, 2, 2])
    
    with col1:
        parse_button = st.button("🚀 Parse Resumes", use_container_width=True, type="primary")
    
    with col2:
        if "parsed_resumes" in st.session_state and st.session_state.parsed_resumes:
            st.button("🔄 Clear Results", use_container_width=True)
    
    if parse_button:
        files_to_process = uploaded_files[:max_files]
        
        if len(files_to_process) > 0:
            progress_bar = st.progress(0)
            status_text = st.empty()
            
            parsed_resumes = []
            errors = []
            
            for idx, uploaded_file in enumerate(files_to_process):
                # Update progress
                progress = (idx + 1) / len(files_to_process)
                progress_bar.progress(progress)
                status_text.text(f"Processing {idx + 1}/{len(files_to_process)}: {uploaded_file.name}")
                
                try:
                    # Parse resume
                    with st.spinner(f"Extracting data from {uploaded_file.name}..."):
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
            
            # Clear progress indicators
            progress_bar.empty()
            status_text.empty()
            
            # Show results
            if parsed_resumes:
                st.success(f"✅ Successfully parsed {len(parsed_resumes)} resume(s)!")
                
                # Create DataFrame
                df_results = pd.DataFrame(parsed_resumes)
                
                # Display statistics
                st.subheader("📊 Summary Statistics")
                col1, col2, col3, col4 = st.columns(4)
                
                with col1:
                    avg_score = df_results["Resume Score"].mean()
                    st.metric("Average Score", f"{avg_score:.1f}/100")
                
                with col2:
                    with_email = (df_results["Email"] != "Not Found").sum()
                    st.metric("Emails Found", f"{with_email}/{len(df_results)}")
                
                with col3:
                    with_phone = (df_results["Phone"] != "Not Found").sum()
                    st.metric("Phones Found", f"{with_phone}/{len(df_results)}")
                
                with col4:
                    avg_skills = df_results["Skills"].apply(
                        lambda x: len(x.split(", ")) if x != "Not Found" else 0
                    ).mean()
                    st.metric("Avg Skills", f"{avg_skills:.1f}")
                
                st.markdown("---")
                
                # Display results table
                st.subheader("📋 Parsed Results")
                
                # Create sortable/filterable dataframe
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
                        "Skills": st.column_config.TextColumn(
                            "Skills",
                            width="large"
                        )
                    }
                )
                
                st.markdown("---")
                
                # Download Results
                st.subheader("💾 Export Results")
                
                # Convert to CSV
                csv_buffer = io.StringIO()
                df_results.to_csv(csv_buffer, index=False)
                csv_data = csv_buffer.getvalue().encode()
                
                col1, col2 = st.columns(2)
                
                with col1:
                    st.download_button(
                        label="📥 Download as CSV",
                        data=csv_data,
                        file_name="parsed_resumes.csv",
                        mime="text/csv",
                        use_container_width=True
                    )
                
                with col2:
                    # Excel export option
                    try:
                        with io.BytesIO() as excel_buffer:
                            with pd.ExcelWriter(excel_buffer, engine='openpyxl') as writer:
                                df_results.to_excel(writer, sheet_name='Resumes', index=False)
                            excel_data = excel_buffer.getvalue()
                        
                        st.download_button(
                            label="📊 Download as Excel",
                            data=excel_data,
                            file_name="parsed_resumes.xlsx",
                            mime="application/vnd.ms-excel",
                            use_container_width=True
                        )
                    except Exception:
                        st.info("Excel export requires openpyxl")
            
            # Show errors if any
            if errors:
                st.markdown("---")
                st.warning(f"⚠️ {len(errors)} file(s) could not be processed:")
                for error in errors:
                    st.caption(f"❌ {error}")

else:
    # Empty state
    st.info("👆 Upload PDF files to get started. You can upload multiple resumes at once.")
    
    # Example information
    with st.expander("ℹ️ What information does this app extract?"):
        st.markdown("""
        **Candidate Information:**
        - **Name**: Extracted using NLP (Named Entity Recognition)
        - **Email**: Identified using regex pattern matching
        - **Phone**: Extracted using regex pattern matching
        
        **Professional Information:**
        - **Skills**: Matched against a database of 50+ technical and soft skills
        - **Education**: Identifies degrees and educational institutions
        
        **Resume Score:**
        - Score from 0-100 based on:
            - Name presence (20 points)
            - Email presence (15 points)
            - Phone presence (15 points)
            - Education details (20 points)
            - Skills count (30 points max)
        """)

# Footer
st.markdown("---")
st.markdown(
    """
    <div style='text-align: center; color: #888; padding: 20px;'>
        <p>🤖 AI Resume Parser v1.0 | Built with Streamlit, spaCy & pdfplumber</p>
        <p style='font-size: 0.9rem;'>Process multiple resumes at once and export results</p>
    </div>
    """,
    unsafe_allow_html=True
)

# Initialize session state
if "parsed_resumes" not in st.session_state:
    st.session_state.parsed_resumes = []
if "errors" not in st.session_state:
    st.session_state.errors = []
