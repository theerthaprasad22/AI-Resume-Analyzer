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

## Screenshots
Add screenshots of Home, Login, Dashboard, Upload, Result, History, and Admin pages after running the project.

## Viva Questions and Answers
1. Q: Why did you choose this project?
   A: It solves a real placement problem by helping students improve resumes using ATS scoring and job matching.
2. Q: What problem does it solve?
   A: It reduces manual resume checking and gives instant feedback on skills, keywords, sections, and job fit.
3. Q: What is resume parsing?
   A: It is the process of extracting readable text and structured information from resume files.
4. Q: What is NLP?
   A: Natural Language Processing is a field of AI that helps computers understand human language.
5. Q: What is ATS?
   A: Applicant Tracking System software filters resumes based on job requirements and keywords.
6. Q: What is ATS score?
   A: It is a calculated score showing how well a resume matches expected resume quality and job keywords.
7. Q: How is ATS score calculated?
   A: Skill match 40%, keyword match 30%, section completeness 20%, readability 10%.
8. Q: What is keyword matching?
   A: It compares important words in resume and job description.
9. Q: What is skill extraction?
   A: It detects technical and soft skills from resume text using a predefined skill bank.
10. Q: What is TF-IDF?
   A: TF-IDF gives importance to words based on frequency in one document and rarity across documents.
11. Q: What is cosine similarity?
   A: It measures similarity between two text vectors based on the cosine of the angle between them.
12. Q: Why use FastAPI?
   A: FastAPI is fast, beginner-friendly, supports automatic Swagger docs, and is good for REST APIs.
13. Q: What is REST API?
   A: It is a backend interface where frontend communicates using HTTP methods like GET, POST, DELETE.
14. Q: What is frontend?
   A: The user-facing part of the application built with React and Tailwind CSS.
15. Q: What is backend?
   A: The server-side logic that handles authentication, uploads, parsing, analysis, and database operations.
16. Q: What is database?
   A: A structured storage system for users, resumes, reports, job descriptions, and admin logs.
17. Q: What is authentication?
   A: The process of verifying user identity using login credentials and tokens.
18. Q: What is password hashing?
   A: It converts passwords into irreversible secure hashes before saving in database.
19. Q: What is CORS?
   A: Cross-Origin Resource Sharing allows frontend and backend on different domains to communicate.
20. Q: How is PDF text extracted?
   A: The backend uses pdfplumber first and PyPDF2 as fallback.
21. Q: How is DOCX text extracted?
   A: The backend reads paragraphs using python-docx.
22. Q: How is job matching done?
   A: Resume and job description are converted into TF-IDF vectors and compared using cosine similarity.
23. Q: Can this replace a recruiter?
   A: No, it supports screening but cannot fully judge personality, communication, and real experience.
24. Q: What are limitations?
   A: It depends on text quality, predefined skill bank, and cannot perfectly understand all resume formats.
25. Q: How can it be improved?
   A: Use transformer models, advanced entity extraction, OCR, recruiter feedback, and better visualization.
26. Q: How is it deployed?
   A: Frontend can be deployed on Vercel/Netlify and backend on Render/Railway.
27. Q: Why SQLite?
   A: It is simple for local development and MCA demonstrations.
28. Q: How to switch to PostgreSQL?
   A: Change DATABASE_URL in backend environment variables to PostgreSQL connection URL.
29. Q: What is JWT?
   A: JSON Web Token is used to securely maintain login sessions.
30. Q: What is role-based access?
   A: Different permissions are given to user and admin roles.
31. Q: What can admin do?
   A: Admin can view users, resumes, reports, and delete normal users.
32. Q: What is section detection?
   A: It checks if resume contains education, skills, projects, experience, and certifications sections.
33. Q: What is readability score?
   A: A score based on whether resume word count is within a practical range.
34. Q: Why use React?
   A: React makes it easier to build reusable UI components and dashboards.
35. Q: Why Tailwind CSS?
   A: It helps create modern responsive UI quickly using utility classes.
36. Q: What is API base URL?
   A: It is the backend URL used by frontend to call APIs.
37. Q: What happens after upload?
   A: File is saved, text is extracted, and resume record is stored in database.
38. Q: What happens during analysis?
   A: Skills, keywords, sections, ATS score, missing keywords, and suggestions are calculated.
39. Q: What is skill overlap?
   A: Percentage of required job skills found in the resume.
40. Q: What is missing keyword detection?
   A: It finds job-related terms not present in the resume.
41. Q: What is report generation?
   A: The backend creates a PDF summary of resume analysis.
42. Q: What is SQLAlchemy?
   A: It is an ORM that maps Python classes to database tables.
43. Q: What is ORM?
   A: Object Relational Mapping lets developers use Python objects for database operations.
44. Q: What is uvicorn?
   A: It is an ASGI server used to run FastAPI applications.
45. Q: What is multipart form data?
   A: A request format used for file upload and form fields.
46. Q: What is environment variable?
   A: A configurable value like secret key or database URL kept outside source code.
47. Q: What is the project flow?
   A: Register/login, upload resume, parse text, analyze, view result, store history, admin monitors reports.
48. Q: How is security handled?
   A: Passwords are hashed, APIs require JWT token, and admin routes require admin role.
49. Q: What is the users table?
   A: It stores user id, name, email, password hash, role, and creation time.
50. Q: What is resumes table?
   A: It stores uploaded resume details and extracted text.
51. Q: What is analysis_reports table?
   A: It stores ATS score, skills, keywords, suggestions, and report time.
52. Q: What is job_descriptions table?
   A: It stores job descriptions and required skills used for matching.
53. Q: What is admin_logs table?
   A: It records important admin actions.
54. Q: What is cosine score range?
   A: It ranges from 0 to 1, converted to 0 to 100 percentage in this project.
55. Q: Why not use only keywords?
   A: Keywords alone are weak, so TF-IDF and skill overlap improve matching.
56. Q: What file types are supported?
   A: PDF and DOCX resumes.
57. Q: What is Swagger documentation?
   A: FastAPI automatically provides API testing docs at /docs.
58. Q: How do you test this project?
   A: Test registration, login, upload, analysis, history, admin dashboard, and invalid inputs.
59. Q: What is future enhancement for AI?
   A: Use LLM-based feedback, grammar correction, and personalized resume rewriting.
60. Q: What makes it suitable for MCA?
   A: It includes full-stack development, database, authentication, AI/NLP, deployment, and documentation.
61. Q: Explain complete project in one minute.
   A: It is a full-stack AI resume analyzer where users upload resumes, the backend extracts text, calculates ATS and job match scores using NLP, stores reports, and admins manage users and analysis data.
