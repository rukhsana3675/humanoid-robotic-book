from pydantic_settings import BaseSettings, SettingsConfigDict

class Settings(BaseSettings):
    DATABASE_URL: str = "postgresql+asyncpg://user:password@host:port/dbname"
    OPENAI_API_KEY: str = "your_openai_api_key"
    QDRANT_URL: str = "http://localhost:6333"
    QDRANT_API_KEY: str = "your_qdrant_api_key"

    model_config = SettingsConfigDict(env_file=".env", extra="ignore")

settings = Settings()
