from fastapi import APIRouter, Depends, HTTPException
from sqlmodel import Session, select, func
from database import get_session
from models import Actor, AmendmentAuthor, QuestionParlementaire

router = APIRouter(prefix="/acteurs", tags=["acteurs"])

@router.get("/")
def list_actors(
    q: str = None,
    page: int = 1,
    per_page: int = 20,
    db: Session = Depends(get_session)
):
    """List all actors with optional search and pagination"""
    query = select(Actor)
    
    # Apply search filter if query provided
    if q:
        search_term = f"%{q}%"
        query = query.where(
            (Actor.nom.like(search_term)) | 
            (Actor.prenom.like(search_term))
        )
    
    # Get total count
    total = db.exec(select(func.count()).select_from(query.subquery())).one()
    
    # Apply pagination
    offset = (page - 1) * per_page
    query = query.offset(offset).limit(per_page)
    
    actors = db.exec(query).all()
    
    return {
        "actors": actors,
        "total": total,
        "page": page,
        "per_page": per_page,
        "total_pages": (total + per_page - 1) // per_page
    }

@router.get("/{actor_id}")
def get_actor(actor_id: str, db: Session = Depends(get_session)):
    actor = db.get(Actor, actor_id)
    if not actor:
        raise HTTPException(status_code=404, detail="Actor not found")
    
    # Aggregation stats
    # Using direct count queries
    amendments_count = db.exec(select(func.count()).select_from(AmendmentAuthor).where(AmendmentAuthor.actor_uid == actor_id)).one()
    questions_count = db.exec(select(func.count()).select_from(QuestionParlementaire).where(QuestionParlementaire.actor_uid == actor_id)).one()
    
    return {
        "actor": actor,
        "stats": {
            "amendments_count": amendments_count,
            "questions_count": questions_count
        }
    }
