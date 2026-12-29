from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.orm import Session
from sqlalchemy import or_
from ..database import get_db
from ..dependencies import get_current_user
from ..models import Internship, Application, User
from ..schemas.schemas import InternshipOut

router = APIRouter(prefix="/internships", tags=["Internships"])

@router.get("/", response_model=list[InternshipOut])
def list_internships(q: str = Query(default="", max_length=100), location: str = "", db: Session = Depends(get_db)):
    query = db.query(Internship).filter(Internship.is_active.is_(True))
    if q.strip():
        term = f"%{q.strip()}%"
        query = query.filter(or_(Internship.title.ilike(term), Internship.company.ilike(term), Internship.description.ilike(term), Internship.required_skills.ilike(term)))
    if location.strip(): query = query.filter(Internship.location.ilike(f"%{location.strip()}%"))
    return query.order_by(Internship.id.desc()).limit(100).all()

@router.get("/{internship_id}", response_model=InternshipOut)
def get_internship(internship_id: int, db: Session = Depends(get_db)):
    item = db.query(Internship).filter_by(id=internship_id, is_active=True).first()
    if not item: raise HTTPException(status_code=404, detail="Internship not found")
    return item

@router.post("/{internship_id}/save")
def save_internship(internship_id: int, user: User = Depends(get_current_user), db: Session = Depends(get_db)):
    item = db.query(Internship).filter_by(id=internship_id, is_active=True).first()
    if not item: raise HTTPException(status_code=404, detail="Internship not found")
    existing = db.query(Application).filter_by(user_id=user.id, internship_id=internship_id).first()
    if existing: return {"message": "Already saved", "application_id": existing.id}
    application = Application(user_id=user.id, internship_id=internship_id, status="saved")
    db.add(application); db.commit(); db.refresh(application)
    return {"message": "Internship saved", "application_id": application.id}
