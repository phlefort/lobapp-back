from fastapi import APIRouter, Depends
from sqlmodel import Session
from typing import List
from database import get_session
from models import SearchResult
from sqlalchemy import text

router = APIRouter(prefix="/search", tags=["search"])

@router.get("/", response_model=List[SearchResult])
def search(q: str, db: Session = Depends(get_session)):
    if not q:
        return []
    
    # FTS5 match query
    # We use explicit column indices for snippet if needed, but FTS5 functions usually take column name or index
    # snippet(table, column_index, open_tag, close_tag, ellipsis, max_tokens)
    # create table order: title, content, ...
    # So content is column 1.
    
    # Sanitize query slightly to prevent syntax errors with special chars if needed, 
    # but parameter binding usually safe. FTS query syntax can be strict though.
    # Enclosing in quotes allows phrase search, but standard text is fine.
    
    sql = text("""
    SELECT 
        title, 
        snippet(search_index, 1, '<b>', '</b>', '...', 30) as snippet, 
        source_type, 
        source_id
    FROM search_index 
    WHERE search_index MATCH :query 
    ORDER BY rank 
    LIMIT 50
    """)
    
    try:
        results = db.connection().execute(sql, {"query": q}).fetchall()
        return [
            SearchResult(
                title=row[0],
                snippet=row[1],
                source_type=row[2],
                source_id=row[3]
            ) for row in results
        ]
    except Exception as e:
        print(f"Search error: {e}")
        return []
