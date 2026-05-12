import json
from pathlib import Path
from fastapi import APIRouter, Depends, UploadFile, File, Form, HTTPException
from sqlalchemy.orm import Session
from database.db import get_db
from models.models import Resume, AnalysisReport, JobDescription, User
from utils.dependencies import get_current_user
from services.resume_parser import extract_resume_text
from services.ats_service import calculate_ats_score
from services.job_matcher import match_job_description
from services.report_service import create_pdf_report

router = APIRouter(prefix="/api", tags=["Resume Analysis"])
UPLOAD_DIR = Path("uploads")
UPLOAD_DIR.mkdir(exist_ok=True)

@router.post("/upload-resume")
async def upload_resume(file: UploadFile = File(...), current_user: User = Depends(get_current_user), db: Session = Depends(get_db)):
    if not file.filename.lower().endswith((".pdf", ".docx")):
        raise HTTPException(status_code=400, detail="Only PDF and DOCX files are allowed")
    safe_name = f"user_{current_user.id}_{file.filename}"
    path = UPLOAD_DIR / safe_name
    path.write_bytes(await file.read())
    text = extract_resume_text(str(path))
    resume = Resume(user_id=current_user.id, file_name=file.filename, file_path=str(path), extracted_text=text)
    db.add(resume); db.commit(); db.refresh(resume)
    return {"message": "Resume uploaded", "resume_id": resume.id, "extracted_preview": text[:500]}

@router.post("/analyze-resume")
def analyze_resume(resume_id: int = Form(...), job_description: str = Form(""), current_user: User = Depends(get_current_user), db: Session = Depends(get_db)):
    resume = db.query(Resume).filter(Resume.id == resume_id, Resume.user_id == current_user.id).first()
    if not resume: raise HTTPException(status_code=404, detail="Resume not found")
    ats = calculate_ats_score(resume.extracted_text or "", job_description)
    match = match_job_description(resume.extracted_text or "", job_description) if job_description else {"job_match_score": 0}
    report = AnalysisReport(
        user_id=current_user.id, resume_id=resume.id, ats_score=ats["ats_score"], job_match_score=match.get("job_match_score", 0),
        extracted_skills=json.dumps(ats["extracted_skills"]), missing_keywords=json.dumps(ats["missing_keywords"]),
        matched_keywords=json.dumps(ats["matched_keywords"]), suggestions=json.dumps(ats["suggestions"])
    )
    db.add(report)
    if job_description:
        db.add(JobDescription(user_id=current_user.id, title="Custom Job Description", description=job_description, required_skills=json.dumps(ats["matched_keywords"])))
    db.commit(); db.refresh(report)
    return {"report_id": report.id, **ats, **match}

@router.post("/match-job-description")
def match_job(resume_id: int = Form(...), job_description: str = Form(...), current_user: User = Depends(get_current_user), db: Session = Depends(get_db)):
    resume = db.query(Resume).filter(Resume.id == resume_id, Resume.user_id == current_user.id).first()
    if not resume: raise HTTPException(status_code=404, detail="Resume not found")
    return match_job_description(resume.extracted_text or "", job_description)

@router.get("/history")
def history(current_user: User = Depends(get_current_user), db: Session = Depends(get_db)):
    reports = db.query(AnalysisReport).filter(AnalysisReport.user_id == current_user.id).order_by(AnalysisReport.created_at.desc()).all()
    return [{"id": r.id, "resume_id": r.resume_id, "ats_score": r.ats_score, "job_match_score": r.job_match_score, "created_at": r.created_at} for r in reports]

@router.get("/report/{id}")
def get_report(id: int, current_user: User = Depends(get_current_user), db: Session = Depends(get_db)):
    report = db.query(AnalysisReport).filter(AnalysisReport.id == id, AnalysisReport.user_id == current_user.id).first()
    if not report: raise HTTPException(status_code=404, detail="Report not found")
    pdf_path = create_pdf_report(report)
    return {
        "id": report.id, "ats_score": report.ats_score, "job_match_score": report.job_match_score,
        "extracted_skills": json.loads(report.extracted_skills or "[]"),
        "missing_keywords": json.loads(report.missing_keywords or "[]"),
        "matched_keywords": json.loads(report.matched_keywords or "[]"),
        "suggestions": json.loads(report.suggestions or "[]"),
        "download_path": pdf_path
    }
