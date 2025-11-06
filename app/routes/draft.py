from fastapi import APIRouter, Query
from typing import Optional
from app.core.db import execute_query

router = APIRouter()

@router.get("/history")
def get_draft_history(season: Optional[str] = None, team_id: Optional[str] = None, limit: int = Query(100, ge=1, le=500)):
    query = "SELECT * FROM draft_history WHERE 1=1"
    params = []
    if season:
        query += " AND season = %s"
        params.append(season)
    if team_id:
        query += " AND team_id = %s"
        params.append(team_id)
    query += " ORDER BY season DESC, overall_pick ASC LIMIT %s"
    params.append(limit)
    results = execute_query(query, tuple(params))
    return {"data": results, "count": len(results)}

@router.get("/combine")
def get_draft_combine(season: Optional[str] = None, player_id: Optional[str] = None):
    query = "SELECT * FROM draft_combine_stats WHERE 1=1"
    params = []
    if season:
        query += " AND season = %s"
        params.append(season)
    if player_id:
        query += " AND player_id = %s"
        params.append(player_id)
    query += " ORDER BY season DESC"
    results = execute_query(query, tuple(params))
    return {"data": results, "count": len(results)}
