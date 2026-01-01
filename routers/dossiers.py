from fastapi import APIRouter, Depends, HTTPException
from sqlmodel import Session
from database import get_session
from models import LegislativeFile

router = APIRouter(prefix="/dossiers", tags=["dossiers"])

@router.get("/{dossier_id}", response_model=LegislativeFile)
def get_dossier(dossier_id: int, db: Session = Depends(get_session)):
    dossier = db.get(LegislativeFile, dossier_id)
    if not dossier:
        raise HTTPException(status_code=404, detail="Dossier not found")
    return dossier
