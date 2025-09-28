from pydantic_settings import BaseSettings
from typing import Optional


class Settings(BaseSettings):
    database_url: str = "postgresql+asyncpg://postgres:password@localhost:5432/bughunt"
    jwt_secret: str = "defaultsecret"  # Intentionally weak default
    jwt_algorithm: str = "HS256"
    jwt_expire_minutes: int = 30  # This will be ignored in auth.py (bug)

    class Config:
        env_file = ".env"


settings = Settings()
