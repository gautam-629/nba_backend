from fastapi import APIRouter, Query, HTTPException
from app.core.db import execute_query

router = APIRouter()

@router.get("/top-scorers")
def get_top_scorers(season: str | None = None, limit: int = Query(10, ge=1, le=50)):
    query = """
    SELECT team_id, team_city, team_name, team_abbreviation, season_year,
           CAST(pts_pg AS FLOAT) as avg_points,
           CAST(w AS INT) as wins, CAST(l AS INT) as losses
    FROM team_info_common
    WHERE pts_pg IS NOT NULL AND pts_pg != ''
    """
    params = []
    if season:
        query += " AND season_year = %s"
        params.append(season)
    query += " ORDER BY CAST(pts_pg AS FLOAT) DESC LIMIT %s"
    params.append(limit)
    results = execute_query(query, tuple(params))
    return {"data": results, "count": len(results)}

@router.get("/team-performance")
def get_team_performance():
    query = """
    SELECT team_abbreviation, season_year,
           CAST(w AS INT) as wins, CAST(l AS INT) as losses,
           CAST(pct AS FLOAT) as win_percentage,
           CAST(pts_pg AS FLOAT) as avg_points,
           CAST(opp_pts_pg AS FLOAT) as avg_opp_points
    FROM team_info_common
    WHERE w IS NOT NULL AND l IS NOT NULL
    ORDER BY season_year DESC, CAST(pct AS FLOAT) DESC
    LIMIT 200
    """
    results = execute_query(query)
    return {"data": results, "count": len(results)}

@router.get("/draft-picks-by-round")
def get_draft_picks_by_round():
    query = """
    SELECT round_number, COUNT(*) as pick_count, season
    FROM draft_history
    WHERE round_number IS NOT NULL
    GROUP BY round_number, season
    ORDER BY season DESC, round_number ASC
    """
    results = execute_query(query)
    return {"data": results, "count": len(results)}

@router.get("/player-countries")
def get_player_countries():
    query = """
    SELECT country, COUNT(*) as player_count
    FROM common_player_info
    WHERE country IS NOT NULL AND country != ''
    GROUP BY country
    ORDER BY player_count DESC
    LIMIT 30
    """
    results = execute_query(query)
    return {"data": results, "count": len(results)}

@router.get("/home-vs-away")
def get_home_vs_away_performance():
    query = """
    SELECT 
        COUNT(*) as total_games,
        SUM(CASE WHEN wl_home = 'W' THEN 1 ELSE 0 END) as home_wins,
        SUM(CASE WHEN wl_home = 'L' THEN 1 ELSE 0 END) as home_losses,
        ROUND(SUM(CASE WHEN wl_home = 'W' THEN 1 ELSE 0 END)::numeric / COUNT(*)::numeric, 3) as home_win_pct
    FROM game
    WHERE wl_home IS NOT NULL
    """
    results = execute_query(query)
    return results[0] if results else {}

@router.get("/attendance")
def get_attendance_stats(limit: int = Query(20, ge=1, le=100)):
    query = """
    SELECT g.game_id, g.game_date, 
           g.team_name_home, g.team_name_away,
           g.pts_home, g.pts_away,
           gi.attendance
    FROM game g
    JOIN game_info gi ON g.game_id = gi.game_id
    WHERE gi.attendance IS NOT NULL 
          AND gi.attendance != ''
    ORDER BY 
        CASE 
            WHEN gi.attendance ~ E'^[0-9.]+$' 
            THEN CAST(gi.attendance AS NUMERIC) 
            ELSE 0 
        END DESC
    LIMIT %s
    """
    try:
        results = execute_query(query, (limit,))
        for row in results:
            if row.get('attendance'):
                try:
                    row['attendance'] = int(float(row['attendance']))
                except:
                    row['attendance'] = 0
        return {"data": results, "count": len(results)}
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error fetching attendance: {str(e)}")
