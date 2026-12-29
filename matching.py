from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from ..database import get_db
from ..dependencies import get_current_user
from ..models import User, StudentProfile, Internship
from ..services.matching_service import score_internship

router = APIRouter(prefix="/matching", tags=["AI Matching"])

@router.get("/recommendations")
def recommendations(user: User = Depends(get_current_user), db: Session = Depends(get_db)):
    profile = db.query(StudentProfile).filter_by(user_id=user.id).first()
    if not profile: return []
    items = db.query(Internship).filter_by(is_active=True).all()
    results = [score_internship(profile.skills, profile.interests, item) for item in items]
    return sorted(results, key=lambda x: x["match_score"], reverse=True)[:50]
