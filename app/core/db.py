import psycopg2
from psycopg2.extras import RealDictCursor
from fastapi import HTTPException
from .config import settings

def get_db_connection():
    try:
        return psycopg2.connect(settings.DATABASE_URL)
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Database connection failed: {str(e)}")

def execute_query(query: str, params: tuple = None):
    conn = get_db_connection()
    try:
        with conn.cursor(cursor_factory=RealDictCursor) as cur:
            cur.execute(query, params)
            rows = cur.fetchall()
            return [dict(row) for row in rows]
    finally:
        conn.close()
