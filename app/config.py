from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    app_name: str = "API-REST"
    environment: str = "development"
    database_url: str = "postgresql+psycopg://api_user:change_me@localhost:5432/api_rest"

    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        extra="ignore",
    )


settings = Settings()
