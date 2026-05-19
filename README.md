# AI Resume Screening System

## Features
- Resume parsing (PDF/DOCX)
- Job Description matching
- Match percentage calculation
- Resume improvement suggestions
- ATS score calculation

## Tech Stack
- Python
- Streamlit
- Scikit-learn (TF-IDF, Cosine Similarity)
- PDFPlumber / python-docx

## How it Works
1. Upload resume and job description
2. Extract text
3. Convert to vectors using TF-IDF
4. Compute similarity
5. Generate suggestions