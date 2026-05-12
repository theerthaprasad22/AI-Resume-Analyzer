from services.nlp_service import extract_skills, detect_sections, extract_keywords

def calculate_ats_score(resume_text: str, job_description: str = ""):
    resume_skills = extract_skills(resume_text)
    jd_skills = extract_skills(job_description) if job_description else []
    resume_keywords = set(extract_keywords(resume_text))
    jd_keywords = set(extract_keywords(job_description)) if job_description else set()
    sections = detect_sections(resume_text)

    if jd_skills:
        skill_match = (len(set(resume_skills) & set(jd_skills)) / max(len(set(jd_skills)), 1)) * 40
    else:
        skill_match = min(len(resume_skills) / 12, 1) * 40

    keyword_match = (len(resume_keywords & jd_keywords) / max(len(jd_keywords), 1)) * 30 if jd_keywords else min(len(resume_keywords)/60, 1)*30
    section_score = (sum(sections.values()) / len(sections)) * 20
    word_count = len(resume_text.split())
    readability_score = 10 if 350 <= word_count <= 900 else 6 if 200 <= word_count < 350 or 900 < word_count <= 1200 else 3
    total = round(skill_match + keyword_match + section_score + readability_score, 2)

    missing = sorted(list((set(jd_skills) | jd_keywords) - (set(resume_skills) | resume_keywords)))[:25]
    matched = sorted(list((set(jd_skills) | jd_keywords) & (set(resume_skills) | resume_keywords)))[:25]
    suggestions = []
    if len(resume_skills) < 6: suggestions.append("Add more relevant technical skills with proof in projects or experience.")
    for sec, ok in sections.items():
        if not ok: suggestions.append(f"Add a clear {sec.title()} section.")
    if missing: suggestions.append("Add missing job-related keywords naturally, not by keyword stuffing.")
    if word_count < 350: suggestions.append("Resume looks short. Add measurable project outcomes and achievements.")
    return {
        "ats_score": min(total, 100),
        "extracted_skills": resume_skills,
        "missing_keywords": missing,
        "matched_keywords": matched,
        "sections": sections,
        "suggestions": suggestions or ["Resume is well structured. Improve impact by adding quantified achievements."],
        "word_count": word_count
    }
