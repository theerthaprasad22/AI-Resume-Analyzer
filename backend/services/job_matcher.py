from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
from services.nlp_service import extract_skills

def match_job_description(resume_text: str, job_description: str):
    vectorizer = TfidfVectorizer(stop_words="english")
    vectors = vectorizer.fit_transform([resume_text, job_description])
    cosine = cosine_similarity(vectors[0:1], vectors[1:2])[0][0]
    resume_skills = set(extract_skills(resume_text))
    jd_skills = set(extract_skills(job_description))
    overlap = len(resume_skills & jd_skills) / max(len(jd_skills), 1)
    final_score = round(((cosine * 0.7) + (overlap * 0.3)) * 100, 2)
    return {
        "job_match_score": final_score,
        "cosine_similarity": round(cosine * 100, 2),
        "skill_overlap_percentage": round(overlap * 100, 2),
        "matched_skills": sorted(resume_skills & jd_skills),
        "missing_skills": sorted(jd_skills - resume_skills)
    }
