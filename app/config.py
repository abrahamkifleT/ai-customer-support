from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        extra="ignore",
    )

    google_client_id: str = ""
    google_client_secret: str = ""
    google_refresh_token: str = ""
    database_url: str = ""
    openrouter_api_key: str = ""
    classifier_model: str = "openrouter:anthropic/claude-haiku-5.5"
    agent_model: str = "openrouter:anthropic/claude-sonnet-5.5"
    poll_interval_seconds: int = 30
    dashboard_username: str = "admin"
    dashboard_password: str = ""


settings = Settings()