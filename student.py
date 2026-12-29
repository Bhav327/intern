from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from ..database import get_db
from ..dependencies import get_current_user
from ..models import User, StudentProfile, Internship, Application
from ..schemas.schemas import ProfileIn, UserOut

router = APIRouter(prefix="/student", tags=["Student"])

@router.get("/me", response_model=UserOut)
def me(user: User = Depends(get_current_user)):
    return user

@router.get("/profile")
def get_profile(user: User = Depends(get_current_user), db: Session = Depends(get_db)):
    profile = db.query(StudentProfile).filter_by(user_id=user.id).first()
    return {"branch": profile.branch, "graduation_year": profile.graduation_year, "skills": profile.skills, "interests": profile.interests, "resume_uploaded": bool(profile.resume_path)}

@router.put("/profile")
def update_profile(payload: ProfileIn, user: User = Depends(get_current_user), db: Session = Depends(get_db)):
    profile = db.query(StudentProfile).filter_by(user_id=user.id).first()
    if not profile:
        profile = StudentProfile(user_id=user.id); db.add(profile)
    profile.branch = payload.branch.strip(); profile.graduation_year = payload.graduation_year
    profile.skills = payload.skills.strip(); profile.interests = payload.interests.strip()
    db.commit()
    return {"message": "Profile updated", "branch": profile.branch, "graduation_year": profile.graduation_year, "skills": profile.skills, "interests": profile.interests}

@router.get("/applications")
def applications(user: User = Depends(get_current_user), db: Session = Depends(get_db)):
    rows = db.query(Application, Internship).join(Internship, Application.internship_id == Internship.id).filter(Application.user_id == user.id).order_by(Application.id.desc()).all()
    return [{"id": a.id, "internship_id": i.id, "title": i.title, "company": i.company, "status": a.status, "created_at": str(a.created_at)} for a, i in rows]
