from pydantic_settings import BaseSettings
from typing import Optional


class Settings(BaseSettings):
    """Application settings and configuration."""

    PROJECT_NAME: str = "FastAPI Template"
    API_V1_PREFIX: str = "/api/v1"
    ENVIRONMENT: str = "development"
    DEBUG: bool = True

    # Database
    DATABASE_URL: str = "postgresql://user:password@localhost:5432/fastapi_db"

    class Config:
        env_file = ".env"
        case_sensitive = True


settings = Settings()
