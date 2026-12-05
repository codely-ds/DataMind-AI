from pathlib import Path
from pydantic_settings import BaseSettings, SettingsConfigDict

BASE_DIR = Path(__file__).resolve().parents[3]

class Settings(BaseSettings):

    APP_NAME : str = "DataMind AI"
    APP_VERSION : str = "1.0.0"
    ENVIRONMENT : str = "development"
    API_V1_PREFIX : str = "/api/v1"
    FRONTEND_URL : str = "http://localhost:8501"

    model_config = SettingsConfigDict(
        env_file = BASE_DIR / ".env",
        env_file_encoding = "utf-8",
        extra = "ignore"
    )

settings = Settings()