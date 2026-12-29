from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from ..database import get_db
from ..dependencies import require_admin
from ..models import User, Internship
from ..schemas.schemas import InternshipIn, InternshipOut

router = APIRouter(prefix="/admin", tags=["Admin"])

@router.get("/stats")
def stats(_: User = Depends(require_admin), db: Session = Depends(get_db)):
    return {"users": db.query(User).count(), "internships": db.query(Internship).count(), "active_internships": db.query(Internship).filter_by(is_active=True).count()}

@router.post("/internships", response_model=InternshipOut, status_code=201)
def create_internship(payload: InternshipIn, _: User = Depends(require_admin), db: Session = Depends(get_db)):
    item = Internship(**payload.model_dump()); db.add(item); db.commit(); db.refresh(item); return item

@router.delete("/internships/{internship_id}")
def deactivate_internship(internship_id: int, _: User = Depends(require_admin), db: Session = Depends(get_db)):
    item = db.query(Internship).filter_by(id=internship_id).first()
    if not item: raise HTTPException(status_code=404, detail="Internship not found")
    item.is_active = False; db.commit(); return {"message": "Internship deactivated"}
