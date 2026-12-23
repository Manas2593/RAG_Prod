from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    app_name: str = "rag-backend"
    qdrant_url: str = "http://localhost:6333"
    qdrant_collection: str = "documents"

    model_config = SettingsConfigDict(env_file="../.env", extra="ignore")


settings = Settings()
