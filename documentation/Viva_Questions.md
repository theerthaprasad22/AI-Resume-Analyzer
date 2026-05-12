# Viva Questions and Answers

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
