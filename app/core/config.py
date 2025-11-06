import os
from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    APP_NAME: str = "NBA Analytics API"
    VERSION: str = "1.0.0"
    DATABASE_URL: str = os.getenv("DATABASE_URL") or "postgresql://postgres:root@localhost:5432/postgres"

    class Config:
        env_file = ".env"

settings = Settings()
