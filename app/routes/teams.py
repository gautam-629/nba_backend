from fastapi import APIRouter, HTTPException
from typing import Optional
from app.core.db import execute_query

router = APIRouter()

@router.get("/")
def get_teams():
    query = "SELECT * FROM team ORDER BY full_name"
    results = execute_query(query)
    return {"data": results, "count": len(results)}

@router.get("/{team_id}")
def get_team_details(team_id: str):
    query = """
    SELECT t.*, td.arena, td.arenacapacity, td.owner, td.generalmanager, td.headcoach
    FROM team t
    LEFT JOIN team_details td ON t.id = td.team_id
    WHERE t.id = %s
    """
    results = execute_query(query, (team_id,))
    if not results:
        raise HTTPException(status_code=404, detail="Team not found")
    return results[0]

@router.get("/{team_id}/stats")
def get_team_stats(team_id: str, season: Optional[str] = None):
    query = "SELECT * FROM team_info_common WHERE team_id = %s"
    params = [team_id]
    if season:
        query += " AND season_year = %s"
        params.append(season)
    query += " ORDER BY season_year DESC LIMIT 1"
    results = execute_query(query, tuple(params))
    if not results:
        raise HTTPException(status_code=404, detail="Team stats not found")
    return results[0]
