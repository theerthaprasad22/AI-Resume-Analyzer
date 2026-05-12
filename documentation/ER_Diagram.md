# ER Diagram

```mermaid
erDiagram
USERS ||--o{ RESUMES : uploads
USERS ||--o{ ANALYSIS_REPORTS : owns
RESUMES ||--o{ ANALYSIS_REPORTS : generates
USERS ||--o{ JOB_DESCRIPTIONS : creates
USERS ||--o{ ADMIN_LOGS : performs
USERS { int id string name string email string password_hash string role datetime created_at }
RESUMES { int id int user_id string file_name string file_path text extracted_text datetime uploaded_at }
ANALYSIS_REPORTS { int id int user_id int resume_id float ats_score text extracted_skills text missing_keywords text matched_keywords text suggestions datetime created_at }
JOB_DESCRIPTIONS { int id int user_id string title text description text required_skills datetime created_at }
ADMIN_LOGS { int id int admin_id string action datetime created_at }
```
