from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    """Setări globale citite automat din .env."""

    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        extra="ignore",
    )

    database_url: str


settings = Settings()