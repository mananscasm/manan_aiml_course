from functools import lru_cache
from typing import List, Optional

from pydantic import Field
from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    # Application
    APP_NAME: str = "Autopilot YouTube"
    APP_VERSION: str = "1.0.0"
    DEBUG: bool = False
    ENVIRONMENT: str = "development"
    SECRET_KEY: str = "dev-secret-change-me-in-production"
    ACCESS_TOKEN_EXPIRE_MINUTES: int = 60 * 24 * 7  # 7 days
    ALGORITHM: str = "HS256"

    # Database (PostgreSQL in production; SQLite for local dev)
    # Example PostgreSQL: postgresql+psycopg2://user:pass@localhost:5432/autopilot
    DATABASE_URL: str = "sqlite:///./autopilot.db"

    # Redis / Celery
    REDIS_URL: str = "redis://localhost:6379/0"
    CELERY_BROKER_URL: str = "redis://localhost:6379/0"
    CELERY_RESULT_BACKEND: str = "redis://localhost:6379/0"

    # Security / encryption at rest for stored credentials
    ENCRYPTION_KEY: Optional[str] = None  # 32-byte base64 key; required in production

    # YouTube / Google OAuth
    GOOGLE_CLIENT_ID: Optional[str] = None
    GOOGLE_CLIENT_SECRET: Optional[str] = None
    GOOGLE_REDIRECT_URI: str = "http://localhost:8000/api/auth/google/callback"

    # AI Providers (credentials stored per-user in DB; these are defaults/fallbacks)
    GROQ_API_KEY: Optional[str] = None
    OPENAI_API_KEY: Optional[str] = None
    ANTHROPIC_API_KEY: Optional[str] = None
    ELEVENLABS_API_KEY: Optional[str] = None
    PLAY_HT_API_KEY: Optional[str] = None
    STABILITY_API_KEY: Optional[str] = None
    RUNWAY_API_KEY: Optional[str] = None
    PIAPI_KEY: Optional[str] = None

    # Storage
    STORAGE_BACKEND: str = "local"  # local | s3 | gcs
    LOCAL_STORAGE_PATH: str = "./storage"
    S3_BUCKET: Optional[str] = None
    AWS_ACCESS_KEY_ID: Optional[str] = None
    AWS_SECRET_ACCESS_KEY: Optional[str] = None
    AWS_REGION: str = "us-east-1"

    # Budget / cost controls
    MONTHLY_AI_BUDGET_USD: float = 100.0
    COST_PER_1K_TOKENS_ESTIMATE: float = 0.002

    # CORS
    CORS_ORIGINS: List[str] = ["http://localhost:3000"]

    class Config:
        env_file = ".env"
        env_file_encoding = "utf-8"
        case_sensitive = True
        extra = "ignore"


@lru_cache
def get_settings() -> Settings:
    return Settings()


settings = get_settings()
