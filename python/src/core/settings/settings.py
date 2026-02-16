import os
from functools import lru_cache
from pathlib import Path

from pydantic import Field
from pydantic_settings import BaseSettings, SettingsConfigDict

project_root_path = Path(__file__).parent.parent
env_file_path = project_root_path / ".env"
APP_ENV = os.getenv("APP_ENV", "local")


class Settings(BaseSettings):
    """Centralized application settings."""

    model_config = SettingsConfigDict(
        env_file=str(env_file_path),
        env_file_encoding="utf-8",
        extra="ignore",
        case_sensitive=False,
    )

    RABBITMQ_HOST: str = Field(alias="RABBITMQ_HOST")
    RABBITMQ_PORT: int = Field(alias="RABBITMQ_PORT")
    RABBITMQ_USERNAME: str = Field(alias="RABBITMQ_USERNAME")
    RABBITMQ_PASSWORD: str = Field(alias="RABBITMQ_PASSWORD")
    RABBITMQ_EXCHANGE: str = Field(alias="RABBITMQ_EXCHANGE")
    RABBITMQ_QUEUE: str = Field(alias="RABBITMQ_QUEUE")
    TELEGRAM_BOT_TOKEN: str = Field(alias="TELEGRAM_BOT_TOKEN")
    TELEGRAM_USERNAME_BOT: str = Field(alias="TELEGRAM_USERNAME_BOT")
    TELEGRAM_CHAT_ID: str = Field(alias="TELEGRAM_CHAT_ID")
    OPENAI_API_KEY: str = Field(alias="OPENAI_API_KEY")


@lru_cache
def get_settings() -> Settings:
    return Settings()
