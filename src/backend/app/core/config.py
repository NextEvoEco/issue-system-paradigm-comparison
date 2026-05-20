"""
Application Configuration

Trace ID: CODE-BE-CORE-CONFIG-001
SDS Trace: SDS-OVW-002
CAS Trace: CAS-IC-002
"""

from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    """Application settings.

    Trace: CFG-BE-001
    """

    # Application
    APP_NAME: str = "Issue Management System"
    APP_VERSION: str = "1.0.0"

    # Database
    DATABASE_URL: str = "sqlite:///./issues.db"

    # CORS
    CORS_ORIGINS: list[str] = [
        "http://localhost:5173",
        "http://localhost:3000",
        "http://127.0.0.1:5173",
        "http://127.0.0.1:3000"
    ]

    # Security
    SECRET_KEY: str = "your-secret-key-change-in-production"
    SESSION_EXPIRY_HOURS: int = 24

    class Config:
        env_file = ".env"


settings = Settings()
