# Streamlit App Setup & Running Guide

## 📋 Table of Contents
1. [Prerequisites](#prerequisites)
2. [Installation](#installation)
3. [Running the App](#running-the-app)
4. [Features](#features)
5. [Troubleshooting](#troubleshooting)

## Prerequisites

- Python 3.8 or higher
- pip (Python package manager)
- At least 500MB of disk space for spaCy model

## Installation

### Step 1: Install Dependencies
```bash
pip install -r requirements.txt
```

### Step 2: Download spaCy Model
The application will automatically download the spaCy English model on first run. You can manually download it using:
```bash
python -m spacy download en_core_web_sm
```

## Running the App

### Option 1: Using Streamlit CLI (Recommended)
```bash
streamlit run app.py
```

The app will automatically open in your default browser at `http://localhost:8501`

### Option 2: Using Python
```bash
python -m streamlit run app.py
```

## Features

### 🎯 Core Functionality
- **Multi-file Upload**: Upload up to 20 PDF resumes at once
- **Information Extraction**:
  - Candidate name (using NLP)
  - Email address (regex pattern)
  - Phone number (regex pattern)
  - Technical skills (50+ skills database)
  - Education details (keyword matching)
  
### 📊 Analysis & Scoring
- **Resume Score (0-100)**: 
  - Name presence: 20 points
  - Email presence: 15 points
  - Phone presence: 15 points
  - Education: 20 points
  - Skills: up to 30 points

### 💾 Export Options
- Download results as CSV
- Download results as Excel (XLSX)

### 📈 Statistics Dashboard
- Average resume score
- Emails found count
- Phone numbers found count
- Average skills per candidate

## Troubleshooting

### Issue: spaCy model not found
**Solution**: Manually download the model
```bash
python -m spacy download en_core_web_sm
```

### Issue: "ModuleNotFoundError" when running the app
**Solution**: Ensure all dependencies are installed
```bash
pip install -r requirements.txt
```

### Issue: App runs slowly
**Solution**: 
- Close unnecessary applications
- Process fewer files at a time
- Ensure your resumes are under 5MB each

### Issue: PDF text extraction fails
**Solution**: 
- Ensure PDFs are not encrypted or password-protected
- Try converting scanned PDFs using OCR tools
- Check that PDFs contain selectable text (not image-based)

### Issue: Low resume scores for valid resumes
**Reasons**:
- Missing contact information
- No recognized skills from the database
- Lack of formal education listed
- **Solution**: Check that resume contains these elements in text form

## Performance Tips

1. **Batch Processing**: Process 2-5 resumes at a time for optimal performance
2. **File Size**: Keep resume PDFs under 2MB
3. **Memory**: Close other applications to free up RAM
4. **Internet**: First run requires downloading spaCy model (~40MB)

## File Structure

```
AI-Resume-ParserAI/
├── app.py                          # Main Streamlit application
├── requirements.txt                # Python dependencies
├── STREAMLIT_SETUP.md              # This file
├── notebooks/
│   └── Resume_Parser.ipynb         # Original Jupyter notebook
├── extracted_data/
│   ├── parsed_resume.csv           # Previous results
│   └── final_parsed_resumes.csv    # Final results
└── resumes/                        # Place your resume PDFs here
```

## Next Steps

1. Place your resume PDFs in the `resumes/` folder
2. Run: `streamlit run app.py`
3. Click "Upload Resumes" to select PDF files
4. Click "Parse Resumes" to start extraction
5. View results and download as CSV or Excel

## Support

For issues or questions:
1. Check the troubleshooting section above
2. Verify all dependencies are installed
3. Ensure PDF files are valid and not corrupted
4. Check console output for error messages

---
**Last Updated**: 2024
**Version**: 1.0
