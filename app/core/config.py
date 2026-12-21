"""Application settings loaded from the environment."""
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file=".env", extra="ignore")

    # TODO: OPENAI_API_KEY, TAVILY_API_KEY, PINECONE_API_KEY,
    #       PINECONE_INDEX_NAME, PINECONE_NAMESPACE, OPENAI_MODEL,
    #       EMBEDDING_MODEL, ADMIN_API_KEY, APP_ENV
    app_env: str = "development"


settings = Settings()
