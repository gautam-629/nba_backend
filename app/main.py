from fastapi import FastAPI
from app.core.config import settings
from app.routes import analytics, draft, games, players, teams

app = FastAPI(title=settings.APP_NAME, version=settings.VERSION)


app.include_router(players.router, prefix="/api/players", tags=["Players"])
app.include_router(teams.router, prefix="/api/teams", tags=["Teams"])
app.include_router(games.router, prefix="/api/games", tags=["Games"])
app.include_router(draft.router, prefix="/api/draft", tags=["Draft"])
app.include_router(analytics.router, prefix="/api/analytics", tags=["Analytics"])

@app.get("/")
def root():
    return {"message": settings.APP_NAME, "version": settings.VERSION}