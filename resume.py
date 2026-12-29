from pathlib import Path
from uuid import uuid4
from fastapi import APIRouter, Depends, UploadFile, File, HTTPException
from sqlalchemy.orm import Session
from ..database import get_db
from ..config import UPLOAD_DIR
from ..dependencies import get_current_user
from ..models import User, StudentProfile

router = APIRouter(prefix="/resume", tags=["Resume"])
ALLOWED = {".pdf", ".docx"}
MAX_BYTES = 5 * 1024 * 1024

@router.post("/upload")
async def upload_resume(file: UploadFile = File(...), user: User = Depends(get_current_user), db: Session = Depends(get_db)):
    suffix = Path(file.filename or "").suffix.lower()
    if suffix not in ALLOWED: raise HTTPException(status_code=400, detail="Only PDF and DOCX files are accepted")
    content = await file.read(MAX_BYTES + 1)
    if not content or len(content) > MAX_BYTES: raise HTTPException(status_code=400, detail="File must be non-empty and at most 5 MB")
    safe_name = f"user_{user.id}_{uuid4().hex}{suffix}"
    target = UPLOAD_DIR / safe_name
    target.write_bytes(content)
    profile = db.query(StudentProfile).filter_by(user_id=user.id).first()
    if not profile: profile = StudentProfile(user_id=user.id); db.add(profile)
    if profile.resume_path:
        old = Path(profile.resume_path)
        if old.exists() and old.parent == UPLOAD_DIR: old.unlink(missing_ok=True)
    profile.resume_path = str(target); db.commit()
    return {"message": "Resume uploaded", "filename": safe_name, "size_bytes": len(content)}
