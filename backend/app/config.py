from functools import lru_cache

from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        extra="ignore",
    )

    app_name: str = "Venture Intelligence API"
    environment: str = "development"

    # LLM provider: "mock" | "openai" | "anthropic"
    llm_provider: str = "mock"

    openai_api_key: str | None = None
    openai_model: str = "gpt-4o-mini"

    anthropic_api_key: str | None = None
    anthropic_model: str = "claude-3-5-haiku-latest"


@lru_cache
def get_settings() -> Settings:
    return Settings()
