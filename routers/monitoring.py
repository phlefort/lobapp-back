from fastapi import APIRouter, Depends
from sqlmodel import Session, select, func, col
from database import get_session
from models import LegislativeFile, Amendment
from datetime import datetime, timedelta

router = APIRouter(prefix="/monitoring", tags=["monitoring"])

@router.get("/alerts")
def get_alerts(since: datetime = None, db: Session = Depends(get_session)):
    # Default to 24h if not provided
    if not since:
        since = datetime.now() - timedelta(days=1)
    
    # Logic: count items created after 'since'
    # Note: LegislativeFile has created_at (as per schema inspect), Amendment table schema showed 'date_depot' but not created_at timestamp?
    # Inspect schema showed 'created_at' in legislative_file.
    # Amendment schema showed date_depot.
    # We'll use what we have.
    
    # We might need to cast 'since' to match DB format or use date comparison
    
    new_dossiers = db.exec(select(func.count()).select_from(LegislativeFile).where(col(LegislativeFile.created_at) >= since)).one()
    
    # For amendments, date_depot is a date, not timestamp. Comparison might be rough.
    # checking date_depot >= since.date()
    new_amendments = db.exec(select(func.count()).select_from(Amendment).where(col(Amendment.date_depot) >= since.date())).one()

    return {
        "since": since,
        "alerts": {
            "new_dossiers": new_dossiers,
            "new_amendments": new_amendments
        }
    }
