from fastapi import APIRouter, HTTPException, Query
from typing import Optional
from app.core.db import execute_query

router = APIRouter()

@router.get("/")
def get_games(team_id: Optional[str] = None, season: Optional[str] = None, limit: int = Query(50, ge=1, le=500)):
    query = "SELECT * FROM game WHERE 1=1"
    params = []
    if team_id:
        query += " AND (team_id_home = %s OR team_id_away = %s)"
        params.extend([team_id, team_id])
    if season:
        query += " AND season_id = %s"
        params.append(season)
    query += " ORDER BY game_date DESC LIMIT %s"
    params.append(limit)
    results = execute_query(query, tuple(params))
    return {"data": results, "count": len(results)}

@router.get("/{game_id}")
def get_game_details(game_id: str):
    query = """
    SELECT g.*, gi.attendance, gi.game_time,
           os.pts_paint_home, os.pts_paint_away, os.lead_changes, os.times_tied
    FROM game g
    LEFT JOIN game_info gi ON g.game_id = gi.game_id
    LEFT JOIN other_stats os ON g.game_id = os.game_id
    WHERE g.game_id = %s
    """
    results = execute_query(query, (game_id,))
    if not results:
        raise HTTPException(status_code=404, detail="Game not found")
    return results[0]
