# API Documentation

Run backend and open `http://localhost:8000/docs` for Swagger UI.

| Method | Endpoint | Purpose |
|---|---|---|
| POST | /api/register | Create user account |
| POST | /api/login | Login and receive JWT |
| POST | /api/upload-resume | Upload PDF/DOCX resume |
| POST | /api/analyze-resume | Calculate ATS and job match |
| POST | /api/match-job-description | Compare resume with JD |
| GET | /api/history | User analysis history |
| GET | /api/report/{id} | Single report details |
| GET | /api/admin/users | Admin view users |
| GET | /api/admin/resumes | Admin view resumes |
| GET | /api/admin/reports | Admin view reports |
| DELETE | /api/admin/user/{id} | Admin delete user |
