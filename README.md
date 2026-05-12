# AI Resume Analyzer

## Introduction
AI Resume Analyzer is a full-fledged MCA end-term web application that analyzes PDF/DOCX resumes using AI/NLP techniques. It extracts resume text, detects skills, calculates ATS score, matches resumes with job descriptions, identifies missing keywords, gives improvement suggestions, stores resume history, and provides an admin dashboard.

## Problem Statement
Students and job seekers often do not know whether their resume is ATS-friendly or suitable for a job description. Manual resume checking is slow and inconsistent. This project automates resume analysis and gives clear feedback.

## Objective
- Build a deployable resume analyzer web app.
- Extract text from PDF/DOCX resumes.
- Detect skills and important sections.
- Calculate ATS score.
- Match resume with job description.
- Provide suggestions and downloadable reports.
- Provide admin monitoring features.

## Scope
This project is suitable for colleges, placement cells, MCA students, and job seekers. It can be extended with LLM APIs, OCR, advanced analytics, and recruiter dashboards.

## Existing System
Traditional resume review is manual. Job seekers depend on seniors, faculty, or paid services. Feedback may be delayed and subjective.

## Proposed System
The proposed system provides instant resume parsing, ATS scoring, keyword matching, skill extraction, job matching, resume history, and admin management.

## Tech Stack
Frontend: React.js, Tailwind CSS, Axios, Recharts  
Backend: Python FastAPI, SQLAlchemy, JWT Auth  
Database: SQLite locally, PostgreSQL/MySQL in production  
AI/NLP: pdfplumber, PyPDF2, python-docx, scikit-learn TF-IDF, cosine similarity, custom skill bank

## Folder Structure
```text
AI-Resume-Analyzer/
├── frontend/
│   ├── src/components/
│   ├── src/pages/
│   ├── src/services/
│   ├── package.json
│   └── .env.example
├── backend/
│   ├── main.py
│   ├── routes/
│   ├── models/
│   ├── database/
│   ├── services/
│   ├── utils/
│   ├── uploads/
│   ├── reports/
│   ├── requirements.txt
│   └── .env.example
├── documentation/
├── README.md
└── LICENSE
```

## Main Features
1. User registration and login
2. User dashboard
3. Resume upload PDF/DOCX
4. Resume text extraction
5. Skill extraction
6. ATS score calculation
7. Job description matching
8. Missing keyword detection
9. Resume strength analysis
10. Section detection
11. Suggestions for improvement
12. Resume history
13. PDF report generation
14. Admin login
15. Admin dashboard
16. Manage users
17. View resumes and reports
18. About and contact pages
19. Responsive UI
20. REST API backend

## System Architecture
React frontend sends API requests to FastAPI backend. FastAPI handles authentication, resume upload, parsing, NLP analysis, report generation, and database operations. SQLite stores users, resumes, reports, job descriptions, and admin logs.

## Database Schema
### users
id, name, email, password_hash, role, created_at

### resumes
id, user_id, file_name, file_path, extracted_text, uploaded_at

### analysis_reports
id, user_id, resume_id, ats_score, extracted_skills, missing_keywords, matched_keywords, suggestions, job_match_score, created_at

### job_descriptions
id, user_id, title, description, required_skills, created_at

### admin_logs
id, admin_id, action, created_at

## ER Diagram Explanation
- One user can upload many resumes.
- One resume can have many analysis reports.
- One user can create many job descriptions.
- Admin logs store actions performed by admin users.

## DFD Explanation
Level 0: User uploads resume and job description. System returns analysis report. Admin manages records.  
Level 1: Authentication, Upload, Parsing, Analysis, Report Storage, Admin Monitoring.

## AI/NLP Algorithm Explanation
The system extracts text from resume files. Then it normalizes text, checks predefined skill bank, detects common resume sections, extracts keywords, and calculates ATS score. For job matching, it converts resume and job description into TF-IDF vectors and applies cosine similarity.

## ATS Score Formula
ATS Score = Skill Match + Keyword Match + Section Score + Readability Score

- Skill match score: 40%
- Keyword match score: 30%
- Section completeness score: 20%
- Resume length/readability score: 10%

## Job Description Matching
The backend uses:
- TF-IDF vectorization
- Cosine similarity
- Skill overlap percentage
- Matched and missing skill detection

## API Documentation
FastAPI Swagger docs are available at:
```text
http://localhost:8000/docs
```

Important APIs:
- POST /api/register
- POST /api/login
- POST /api/upload-resume
- POST /api/analyze-resume
- POST /api/match-job-description
- GET /api/history
- GET /api/report/{id}
- GET /api/admin/users
- GET /api/admin/resumes
- GET /api/admin/reports
- DELETE /api/admin/user/{id}

## Installation Steps
### Backend
```bash
cd backend
python -m venv venv
venv\Scriptsctivate   # Windows
# source venv/bin/activate   # Linux/Mac
pip install -r requirements.txt
copy .env.example .env
python -m database.init_db
uvicorn main:app --reload
```

### Frontend
```bash
cd frontend
npm install
copy .env.example .env
npm run dev
```

## Sample Login Credentials
Admin: admin@resumeai.com / admin123  
User: student@example.com / student123

## How to Create Database
Run:
```bash
cd backend
python -m database.init_db
```
This creates SQLite tables and inserts sample admin/user accounts.

## Switching to PostgreSQL/MySQL
Change backend `.env`:
```text
DATABASE_URL=postgresql://username:password@host:5432/database_name
```
For MySQL, install a MySQL driver and use:
```text
DATABASE_URL=mysql+pymysql://username:password@host:3306/database_name
```

## Deployment
### Frontend on Vercel/Netlify
1. Push project to GitHub.
2. Import frontend folder.
3. Set build command: `npm run build`.
4. Set output directory: `dist`.
5. Add `VITE_API_BASE_URL` as backend URL.

### Backend on Render/Railway
1. Push backend to GitHub.
2. Create web service.
3. Build command: `pip install -r requirements.txt`.
4. Start command: `uvicorn main:app --host 0.0.0.0 --port $PORT`.
5. Add environment variables.
6. Set CORS frontend URL in `.env`.

## Environment Variables
Backend:
- DATABASE_URL
- SECRET_KEY
- ALGORITHM
- ACCESS_TOKEN_EXPIRE_MINUTES
- FRONTEND_URL

Frontend:
- VITE_API_BASE_URL

## Testing Explanation
Test registration, login, token-protected dashboard, resume upload, invalid file upload, analysis result, history, admin routes, and user deletion.

## Limitations
- Skill extraction uses a predefined skill bank.
- Scanned image resumes need OCR, which is not included.
- ATS score is approximate and educational.
- It cannot replace a real recruiter.

## Future Enhancements
- OCR for scanned resumes
- LLM-based resume rewriting
- Grammar checking
- Recruiter dashboard
- Advanced analytics
- Email report sharing
- Resume template suggestions

## Conclusion
AI Resume Analyzer is a complete full-stack AI/NLP project suitable for MCA end-term submission. It includes frontend, backend, database, authentication, admin panel, NLP analysis, ATS score, job matching, documentation, and viva preparation.


.
