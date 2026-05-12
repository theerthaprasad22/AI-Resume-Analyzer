import re

SKILL_BANK = [
    "python", "java", "c", "c++", "javascript", "typescript", "react", "next.js", "node.js",
    "fastapi", "flask", "django", "html", "css", "tailwind", "sql", "mysql", "postgresql",
    "mongodb", "sqlite", "machine learning", "deep learning", "nlp", "data analysis", "pandas",
    "numpy", "scikit-learn", "tensorflow", "pytorch", "git", "github", "docker", "aws", "azure",
    "linux", "rest api", "power bi", "excel", "communication", "problem solving", "dbms"
]
SECTION_KEYWORDS = {
    "education": ["education", "degree", "university", "college", "bca", "mca", "b.tech"],
    "skills": ["skills", "technical skills", "technologies"],
    "projects": ["projects", "project experience"],
    "experience": ["experience", "internship", "work experience", "employment"],
    "certifications": ["certifications", "certificate", "courses"]
}

def normalize(text: str) -> str:
    return re.sub(r"\s+", " ", text.lower()).strip()

def extract_skills(text: str):
    clean = normalize(text)
    found = []
    for skill in SKILL_BANK:
        if re.search(r"" + re.escape(skill.lower()) + r"", clean):
            found.append(skill)
    return sorted(set(found))

def detect_sections(text: str):
    clean = normalize(text)
    result = {}
    for section, keywords in SECTION_KEYWORDS.items():
        result[section] = any(k in clean for k in keywords)
    return result

def extract_keywords(text: str):
    words = re.findall(r"[a-zA-Z][a-zA-Z+#.]{2,}", text.lower())
    stop = {"and","the","for","with","from","this","that","are","you","your","will","have","has","was","were","resume","job","description"}
    return sorted({w for w in words if w not in stop})[:80]
