"""Application configuration using pydantic-settings."""

from functools import lru_cache

from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    """Application settings loaded from environment variables."""

    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        extra="ignore",
    )

    # Weatherstack API configuration
    weatherstack_api_key: str
    weatherstack_base_url: str = "http://api.weatherstack.com"

    # Cache configuration
    cache_ttl: int = 300  # 5 minutes
    cache_maxsize: int = 100  # Maximum cached cities


@lru_cache
def get_settings() -> Settings:
    """Get cached settings instance."""
    return Settings()
