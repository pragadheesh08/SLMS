from pathlib import Path

from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):

    LOG_DIR: Path = Path("logs")

    DATABASE_URL: str = "sqlite:///./data/gateway.db"

    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        extra="ignore",
    )


settings = Settings()

def get_settings() -> Settings:
    return settings 