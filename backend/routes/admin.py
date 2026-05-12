import json
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from database.db import get_db
from models.models import User, Resume, AnalysisReport, AdminLog
from utils.dependencies import require_admin

router = APIRouter(prefix="/api/admin", tags=["Admin"])

@router.get("/users")
def users(admin: User = Depends(require_admin), db: Session = Depends(get_db)):
    return [{"id": u.id, "name": u.name, "email": u.email, "role": u.role, "created_at": u.created_at} for u in db.query(User).all()]

@router.get("/resumes")
def resumes(admin: User = Depends(require_admin), db: Session = Depends(get_db)):
    return [{"id": r.id, "user_id": r.user_id, "file_name": r.file_name, "uploaded_at": r.uploaded_at} for r in db.query(Resume).all()]

@router.get("/reports")
def reports(admin: User = Depends(require_admin), db: Session = Depends(get_db)):
    return [{"id": r.id, "user_id": r.user_id, "resume_id": r.resume_id, "ats_score": r.ats_score, "created_at": r.created_at} for r in db.query(AnalysisReport).all()]

@router.delete("/user/{id}")
def delete_user(id: int, admin: User = Depends(require_admin), db: Session = Depends(get_db)):
    user = db.query(User).filter(User.id == id).first()
    if not user: raise HTTPException(status_code=404, detail="User not found")
    if user.role == "admin": raise HTTPException(status_code=400, detail="Cannot delete admin")
    db.delete(user)
    db.add(AdminLog(admin_id=admin.id, action=f"Deleted user {id}"))
    db.commit()
    return {"message": "User deleted"}
