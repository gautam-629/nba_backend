from fastapi import FastAPI
from app.core.config import settings
from app.routes import games, players, teams

app = FastAPI(title=settings.APP_NAME, version=settings.VERSION)


app.include_router(players.router, prefix="/api/players", tags=["Players"])
app.include_router(teams.router, prefix="/api/teams", tags=["Teams"])
app.include_router(games.router, prefix="/api/games", tags=["Games"])

@app.get("/")
def root():
    return {"message": settings.APP_NAME, "version": settings.VERSION}