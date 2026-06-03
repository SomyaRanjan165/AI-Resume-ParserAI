# 🚀 AI Resume Parser Pro

<div align="center">

#### An Advanced AI-Powered Resume Parser Built with Python, NLP & Streamlit

[![Python 3.8+](https://img.shields.io/badge/Python-3.8%2B-blue?style=flat-square&logo=python)](https://www.python.org/)
[![Streamlit](https://img.shields.io/badge/Streamlit-1.28%2B-red?style=flat-square&logo=streamlit)](https://streamlit.io/)
[![spaCy NLP](https://img.shields.io/badge/spaCy-3.7%2B-09A3D5?style=flat-square&logo=spacy)](https://spacy.io/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg?style=flat-square)](LICENSE)
[![GitHub Stars](https://img.shields.io/github/stars/SomyaRanjan165/AI-Resume-ParserAI?style=flat-square&logo=github)](https://github.com/SomyaRanjan165/AI-Resume-ParserAI)

*Transforming resume analysis with cutting-edge AI technology*

[🎯 Features](#features) • [📦 Installation](#installation) • [🎮 Usage](#usage) • [🏗️ Architecture](#architecture) • [🤝 Contributing](#contributing)

</div>

---

## 📋 Project Overview

**AI Resume Parser Pro** is a sophisticated, production-ready resume parsing system that leverages advanced Natural Language Processing (NLP) and machine learning to automatically extract and analyze critical information from PDF resumes at scale.

Perfect for:
- ✅ **Recruitment Platforms** – Automate candidate screening
- ✅ **HR Systems** – Streamline resume processing
- ✅ **Portfolio Projects** – Showcase AI/ML expertise
- ✅ **Internship Demos** – Impress with real-world solutions
- ✅ **LinkedIn Showcases** – Demonstrate practical AI skills

---

## ✨ Features

### 🔍 **Advanced Data Extraction**
- **Candidate Name Detection** – AI-powered NER (Named Entity Recognition) using spaCy
- **Email & Phone Extraction** – Regex-based contact information parsing
- **Skill Detection** – 50+ predefined technical & soft skills database with NLP matching
- **Education Recognition** – Automatic degree, institution, and qualification extraction

### 📊 **Batch Processing**
- Upload and parse up to 20 resumes simultaneously
- Process 2–5 files per second with optimized algorithms
- Automatic error handling and file validation
- Progress tracking with animated UI

### ⭐ **Resume Scoring System**
- AI-calculated resume quality score (0–100)
- Scoring based on:
  - Skill count & relevance
  - Education credentials
  - Contact information completeness
  - Overall profile strength

### 💾 **Export Capabilities**
- **CSV Export** – Import into spreadsheets or databases
- **Excel Export** – Professional formatting with openpyxl
- **Structured JSON** – API-ready data format
- **Batch Download** – Export all parsed results at once

### 🎨 **Premium Dashboard UI**
- **Cinematic Dark Theme** – Modern, professional interface
- **Glassmorphism Design** – Frosted glass cards with blur effects
- **Animated Backgrounds** – Subtle particle effects and gradient shifts
- **Responsive Layout** – Full desktop & laptop responsiveness
- **Real-time Animations** – Smooth transitions & hover effects
- **Custom Spinner** – Animated loading states with glow effects

### ⚡ **Performance Optimized**
- Cached spaCy models for instant processing
- Streaming PDF extraction with pdfplumber
- Session state management for efficient UI refresh
- Optimized memory usage for batch operations

---

## 📸 Screenshots

### Hero Section
![Hero Section](https://via.placeholder.com/1200x300?text=AI+Resume+Parser+Pro+-+Hero+Section)
*Cinematic animated hero section with gradient text and AI-themed iconography*

### Upload Interface
![Upload Interface](https://via.placeholder.com/1200x300?text=Modern+Drag+and+Drop+Upload+Area)
*Modern drag-and-drop upload area with animated borders*

### Analytics Dashboard
![Analytics Dashboard](https://via.placeholder.com/1200x400?text=Real-Time+Analytics+Dashboard)
*Real-time metrics with glassmorphism cards and hover effects*

### Parsed Results Table
![Results Table](https://via.placeholder.com/1200x400?text=Professional+Results+Table+with+Dark+Theme)
*Styled results table with candidate data and resume scores*

### Export Options
![Export Section](https://via.placeholder.com/1200x250?text=CSV+and+Excel+Export+Options)
*Easy one-click download options for CSV and Excel formats*

---

## 🛠️ Tech Stack

| Component | Technology | Version |
|-----------|-----------|---------|
| **Frontend** | Streamlit | 1.28+ |
| **Backend** | Python | 3.8+ |
| **NLP Engine** | spaCy | 3.7+ |
| **PDF Processing** | pdfplumber | 0.9+ |
| **Data Processing** | pandas | 2.1+ |
| **Excel Export** | openpyxl | 3.1+ |
| **Styling** | Custom CSS + HTML | — |

---

## 📦 Installation

### Prerequisites
- Python 3.8 or higher
- pip (Python package manager)
- Virtual environment (recommended)

### Step 1: Clone the Repository
```bash
git clone https://github.com/SomyaRanjan165/AI-Resume-ParserAI.git
cd AI-Resume-ParserAI
```

### Step 2: Create Virtual Environment
```bash
# Create venv
python -m venv .venv

# Activate venv (Windows PowerShell)
.\.venv\Scripts\Activate.ps1

# Activate venv (macOS/Linux)
source .venv/bin/activate
```

### Step 3: Install Dependencies
```bash
# Upgrade pip
python -m pip install --upgrade pip

# Install from requirements.txt
pip install -r requirements.txt
```

### Step 4: Download spaCy Model
```bash
# Download English language model (required for NER)
python -m spacy download en_core_web_sm
```

### Step 5: Verify Installation
```bash
# Check Python version
python --version

# Verify key packages
python -c "import streamlit; import spacy; import pdfplumber; print('✅ All dependencies installed!')"
```

---

## 🎮 Usage Guide

### Quick Start

#### 1. Launch the Application
```bash
# Ensure venv is activated
python -m streamlit run app.py
```

#### 2. Access the Dashboard
Open your browser and navigate to:
```
http://localhost:8501
```

#### 3. Upload Resumes
- Click the upload area or drag & drop PDF files
- Select 1–20 PDF resumes
- Files must contain selectable text (not scanned images)

#### 4. Parse Resumes
- Click the **"🚀 Parse Resumes"** button
- Monitor real-time progress with animated spinner
- Wait for AI extraction to complete (2–5 seconds per resume)

#### 5. Review Extracted Data
- View parsed information in the results table
- Check extracted name, email, phone, skills, education
- Review AI-calculated resume scores (0–100)

#### 6. Export Results
- **Download CSV** – For spreadsheet software or databases
- **Download Excel** – For advanced formatting and pivots
- Files automatically saved to your downloads folder

### Usage Examples

#### Example 1: Single Resume Analysis
```python
# Extract text from PDF
text = extract_text_from_pdf("resume.pdf")

# Parse resume
parsed_data = parse_resume("resume.pdf", "resume.pdf")

# Output:
# {
#   "Name": "John Doe",
#   "Email": "john@example.com",
#   "Phone": "+1-234-567-8900",
#   "Skills": "Python, Machine Learning, Data Science",
#   "Education": "B.Tech Computer Science",
#   "Resume Score": 87
# }
```

#### Example 2: Batch Processing
```bash
# Upload 10 resumes → Parse all → Export as CSV
# Total time: ~30 seconds
```

#### Example 3: Custom Skill Detection
Edit `SKILLS_LIST` in `app.py` to add industry-specific skills:
```python
SKILLS_LIST = [
    "python", "java", "react", "aws", "kubernetes",
    # Add your custom skills here
    "your-skill-1", "your-skill-2"
]
```

---

## 🏗️ Folder Structure

```
AI-Resume-ParserAI/
├── 📄 app.py                          # Main Streamlit application
├── 📄 requirements.txt                # Python dependencies
├── 📄 README.md                       # Project documentation (this file)
├── 📁 extracted_data/                 # Output folder
│   ├── parsed_resume.csv             # Latest parsed results
│   └── final_parsed_resumes.csv      # Final export
├── 📁 resumes/                        # Sample PDF resumes for testing
│   ├── sample_resume_1.pdf
│   └── sample_resume_2.pdf
├── 📁 notebooks/                      # Jupyter notebooks for exploration
│   └── Resume_Parser.ipynb            # Data analysis & experimentation
└── 📁 .venv/                          # Virtual environment (auto-generated)
```

---

## 🔧 Configuration

### Adjust Settings in `app.py`

#### 1. Maximum Files to Process
```python
max_files = st.slider(
    "📊 Max files to process",
    min_value=1,
    max_value=20,      # Change this limit
    value=5,
    help="Limit files for optimal performance"
)
```

#### 2. Add/Modify Skills Database
```python
SKILLS_LIST = [
    "python", "java", "c", "c++",
    # Add your domain-specific skills
]
```

#### 3. Customize Resume Scoring Weights
```python
def calculate_resume_score(parsed_data: Dict) -> int:
    score = 0
    
    # Skills scoring (adjust multiplier)
    skills = parsed_data.get("Skills", "")
    if skills and skills != "Not Found":
        skill_count = len(skills) if isinstance(skills, list) else len(skills.split(","))
        score += min(skill_count * 5, 30)  # Change weight: skill_count * N
    
    # ... other scoring logic
    return min(score, 100)
```

---

## 🚀 Features in Detail

### **Named Entity Recognition (NER)**
- Powered by spaCy's `en_core_web_sm` model
- Extracts PERSON entities for candidate names
- High accuracy on standard resume formats

### **Skill Matching Algorithm**
- Direct text matching against predefined skills database
- Noun chunk extraction using NLP
- Case-insensitive fuzzy matching
- Detects 50+ technical and soft skills

### **Resume Scoring Logic**
- **0–20 points:** Name extraction
- **15 points:** Email found
- **15 points:** Phone number found
- **20 points:** Education credentials
- **30 points:** Skills detected (5 points per skill, max 6)
- **Total:** 0–100 points

### **Responsive UI**
- Mobile-friendly (tested on 1024px+ screens)
- Dark theme with cyan/purple/pink accent colors
- Smooth animations and transitions
- Accessible dark mode for reduced eye strain

---

## 📊 API-Ready Output Formats

### CSV Format
```csv
File Name,Name,Email,Phone,Skills,Education,Resume Score
resume1.pdf,John Doe,john@email.com,+1-234-567-8900,"Python, Machine Learning, AWS",B.Tech Computer Science,85
resume2.pdf,Jane Smith,jane@email.com,+1-987-654-3210,"Java, Spring Boot, Docker",M.Tech Software Engineering,92
```

### Excel Format
- Same structure as CSV
- Professional formatting with headers
- Color-coded resume scores
- Auto-fitted column widths

---

## 🔮 Future Enhancements

- [ ] **OCR Support** – Parse scanned/image-based PDFs
- [ ] **Resume Matching** – Compare resumes against job descriptions
- [ ] **Multi-Language Support** – Parse resumes in Spanish, French, German, etc.
- [ ] **Resume Ranking** – Auto-rank candidates by match score
- [ ] **API Endpoint** – REST API for programmatic access
- [ ] **Database Integration** – Direct MongoDB/PostgreSQL export
- [ ] **Custom Training** – Fine-tune NER models for specific industries
- [ ] **Real-time Collaboration** – Multi-user dashboard support
- [ ] **Job Description Matching** – Salary prediction & role alignment
- [ ] **Advanced Analytics** – Skill trend analysis & market insights

---

## 🤝 Contributing

Contributions are welcome! Please follow these guidelines:

### 1. Fork the Repository
```bash
git clone https://github.com/YOUR_USERNAME/AI-Resume-ParserAI.git
cd AI-Resume-ParserAI
```

### 2. Create Feature Branch
```bash
git checkout -b feature/your-feature-name
```

### 3. Make Changes
- Follow PEP 8 coding standards
- Add docstrings to functions
- Test your changes thoroughly
- Update README if needed

### 4. Commit & Push
```bash
git add .
git commit -m "✨ Add: Your feature description"
git push origin feature/your-feature-name
```

### 5. Create Pull Request
- Describe your changes clearly
- Link related issues
- Wait for review & approval

### Code Style
```python
# Use type hints
def extract_skills(text: str, skills_list: List[str]) -> List[str]:
    """Extract skills from resume text."""
    pass

# Add docstrings
def parse_resume(pdf_file, file_name: str) -> Optional[Dict]:
    """
    Parse a resume PDF and extract all information.
    
    Args:
        pdf_file: File-like object
        file_name: Name of the file
        
    Returns:
        Dictionary with parsed resume data or None if error
    """
    pass
```

---

## 📝 License

This project is licensed under the **MIT License** – see the [LICENSE](LICENSE) file for details.

You are free to:
- ✅ Use commercially
- ✅ Modify the code
- ✅ Distribute copies
- ✅ Use privately

---

## 👥 Author

**Somya Ranjan**
- 🐙 GitHub: [@SomyaRanjan165](https://github.com/SomyaRanjan165)
- 💼 LinkedIn: [Somya Ranjan](https://linkedin.com/in/somya-ranjan)
- 📧 Email: contact@example.com
- 🌐 Portfolio: [yourportfolio.com](https://yourportfolio.com)

### Credits
- **spaCy** – Advanced NLP library
- **Streamlit** – Interactive web framework
- **pdfplumber** – PDF text extraction
- **pandas** – Data manipulation
- **openpyxl** – Excel generation

---

## 🙏 Acknowledgments

Special thanks to:
- The open-source community for amazing libraries
- All contributors and users
- Inspiration from modern recruitment tech

---

## 📞 Support & Feedback

### Having Issues?
- 🐛 Report bugs via [GitHub Issues](https://github.com/SomyaRanjan165/AI-Resume-ParserAI/issues)
- 💡 Suggest features in [Discussions](https://github.com/SomyaRanjan165/AI-Resume-ParserAI/discussions)
- 📖 Check [Documentation](README.md)

### Questions?
- 📚 See [FAQ](docs/FAQ.md) (coming soon)
- 💬 Start a [Discussion](https://github.com/SomyaRanjan165/AI-Resume-ParserAI/discussions)
- 📧 Reach out to the author

---

<div align="center">

### ⭐ If you found this project helpful, please consider giving it a star!

[⬆ Back to Top](#-ai-resume-parser-pro)

Made with ❤️ by [Somya Ranjan](https://github.com/SomyaRanjan165)

</div>
