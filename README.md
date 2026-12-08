
# 🤖 SmartHire AI

### AI-Powered Resume Analyzer & Job Matcher

SmartHire AI is a web-based resume analysis application
designed to help job seekers evaluate their resumes against
job descriptions, identify skill gaps, and improve their
career readiness.

## 🌐 Live Demo

[Launch SmartHire AI](https://smarthire-ai-kethana.streamlit.app)

## ✨ Features

- PDF Resume Upload
- Automatic Resume Text Extraction
- Skill Extraction and Analysis
- Resume and Job Description Matching
- Overall Match Percentage
- Matched Skills Identification
- Missing Skills Identification
- Visual Match Score Progress Bar
- Session-Based Analysis History
- Professional Dark Theme Dashboard
- Input Validation and Error Handling
- Cloud-Based Accessibility

## 🛠️ Technologies Used

| Technology | Purpose |
|------------|---------|
| Python | Backend Development |
| Streamlit | Web Application and UI |
| NLP Techniques | Text Processing |
| Scikit-learn | Text Matching and Analysis |
| PyPDF | PDF Text Extraction |
| Session State | Session-Based History |
| HTML & CSS | Custom UI Design |
| GitHub | Source Code Hosting |
| Streamlit Community Cloud | Deployment |

## 📂 Project Structure

```text
SmartHire-AI/
├── .streamlit/
│   └── config.toml
├── modules/
│   ├── __init__.py
│   ├── resume_parser.py
│   ├── skill_extractor.py
│   └── job_matcher.py
├── app.py
├── database.py
├── requirements.txt
├── .gitignore
└── README.md
```

## ⚙️ How It Works

1. Upload a resume in PDF format.
2. Enter the target job description.
3. Click the Analyze My Resume button.
4. The application extracts text from the resume.
5. Skills are identified from both inputs.
6. The resume is compared with the job description.
7. Match score, matched skills, and missing skills are displayed.
8. Analysis history is maintained within the current session.

## 🚀 Installation and Setup

### Clone the Repository

```bash
git clone https://github.com/kethanakamireddy/SmartHire-AI.git
cd SmartHire-AI
```

### Install Dependencies

```bash
pip install -r requirements.txt
```

### Run the Application

```bash
python -m streamlit run app.py
```

Open the following URL in your browser:

http://localhost:8501

## 🎨 User Interface

SmartHire AI features a modern dark-themed dashboard with:

- Gradient Header Design
- Sidebar Navigation
- Resume Upload Section
- Job Description Input
- Resume Analysis Dashboard
- Visual Match Score
- Analysis History

## 🔒 User Privacy

Analysis history is maintained using Streamlit Session State
instead of a shared SQLite history database.

History is limited to the current session and may be lost
when the session ends or resets.

Users should avoid uploading confidential information
when using the public demonstration.

## 📊 Project Objectives

- Simplify resume evaluation.
- Help job seekers identify relevant skills.
- Identify skill gaps against job requirements.
- Support career preparation.
- Demonstrate Python-based application development.

## 📌 Limitations

- Skill detection depends on the implemented skill vocabulary.
- Scanned PDFs without readable text may not be supported.
- Match scores are estimates, not official ATS scores.
- Analysis history is not permanently stored.

## 🔮 Future Enhancements

- Advanced NLP-Based Skill Extraction
- AI-Powered Resume Recommendations
- Resume Improvement Suggestions
- Downloadable Analysis Reports
- User Authentication
- Personalized Career Recommendations
- Support for DOCX Resumes
- Permanent User-Specific Analysis History

## 👩‍💻 Developer

**Kethana Kamireddy**

GitHub: [kethanakamireddy](https://github.com/kethanakamireddy)

## ⭐ Support

If you find this project useful, consider giving
the repository a star on GitHub.

---

**SmartHire AI | Resume Intelligence Platform**
