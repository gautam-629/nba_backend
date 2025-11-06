from fastapi import APIRouter, HTTPException, Query
from typing import Optional
from app.core.db import execute_query

router = APIRouter()

@router.get("/")
def get_players(limit: int = Query(100, ge=1, le=1000), offset: int = 0, is_active: Optional[str] = None):
    query = "SELECT * FROM player WHERE 1=1"
    params = []
    if is_active is not None:
        query += " AND is_active = %s"
        params.append(is_active)
    query += " ORDER BY full_name LIMIT %s OFFSET %s"
    params.extend([limit, offset])
    results = execute_query(query, tuple(params))
    return {"data": results, "count": len(results)}

@router.get("/{player_id}")
def get_player_details(player_id: str):
    query = """
    SELECT p.*, cpi.birthdate, cpi.school, cpi.country, cpi.height, cpi.weight,
           cpi.position, cpi.team_name, cpi.team_abbreviation,
           cpi.draft_year, cpi.draft_round, cpi.draft_number
    FROM player p
    LEFT JOIN common_player_info cpi ON p.id = cpi.person_id
    WHERE p.id = %s
    """
    results = execute_query(query, (player_id,))
    if not results:
        raise HTTPException(status_code=404, detail="Player not found")
    return results[0]

@router.get("/search/{name}")
def search_players(name: str):
    query = """
    SELECT * FROM player 
    WHERE LOWER(full_name) LIKE LOWER(%s)
       OR LOWER(first_name) LIKE LOWER(%s)
       OR LOWER(last_name) LIKE LOWER(%s)
    LIMIT 50
    """
    search_term = f"%{name}%"
    results = execute_query(query, (search_term, search_term, search_term))
    return {"data": results, "count": len(results)}
