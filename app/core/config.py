"""Application settings loaded from the environment."""
from functools import lru_cache

from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file=".env", extra="ignore")

    app_name: str = "Enterprise HR Policy & Employee Support Agentic RAG Copilot"
    app_env: str = "development"

    # --- private HR knowledge base ---
    sample_kb_dir: str = "data/sample_kb"

    # --- Pinecone ---
    pinecone_api_key: str | None = None
    pinecone_index_name: str = "industry-agentic-rag-kb"
    pinecone_namespace: str = "company-hr-kb"

    # --- embeddings ---
    embedding_model: str = "sentence-transformers/all-MiniLM-L6-v2"
    embedding_dimension: int = 384

    # --- optional providers ---
    openai_api_key: str | None = None
    tavily_api_key: str | None = None
    groq_api_key: str | None = None


@lru_cache
def get_settings() -> Settings:
    """Return the cached settings instance."""
    return Settings()


settings = get_settings()
