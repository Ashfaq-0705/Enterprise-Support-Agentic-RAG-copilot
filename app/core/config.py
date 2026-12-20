"""Application settings loaded from the environment."""
from functools import lru_cache

from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file=".env", extra="ignore")

    app_name: str = "Enterprise HR Policy & Employee Support Agentic RAG Copilot"
    app_env: str = "development"

    # TODO: OPENAI_API_KEY, TAVILY_API_KEY, PINECONE_API_KEY,
    #       PINECONE_INDEX_NAME, PINECONE_NAMESPACE, OPENAI_MODEL,
    #       EMBEDDING_MODEL, ADMIN_API_KEY


@lru_cache
def get_settings() -> Settings:
    """Return the cached settings instance."""
    return Settings()


settings = get_settings()
