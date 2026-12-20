"""Pinecone vector store wiring and embeddings."""

from __future__ import annotations

from functools import lru_cache

from langchain_core.documents import Document
from langchain_core.embeddings import Embeddings
from langchain_pinecone import PineconeVectorStore

from app.core.config import get_settings


@lru_cache
def get_embeddings() -> Embeddings:
    """Local sentence-transformers embeddings (384 dimensions, normalised)."""
    from langchain_huggingface import HuggingFaceEmbeddings

    settings = get_settings()
    return HuggingFaceEmbeddings(
        model_name=settings.embedding_model,
        encode_kwargs={"normalize_embeddings": True},
    )


def ensure_index() -> None:
    """Create the Pinecone serverless index if it does not exist yet."""
    from pinecone import Pinecone, ServerlessSpec

    settings = get_settings()
    if not settings.pinecone_api_key:
        raise RuntimeError("PINECONE_API_KEY is not set")

    pc = Pinecone(api_key=settings.pinecone_api_key)
    if settings.pinecone_index_name in pc.list_indexes().names():
        return

    pc.create_index(
        name=settings.pinecone_index_name,
        dimension=settings.embedding_dimension,
        metric="cosine",
        spec=ServerlessSpec(cloud="aws", region="us-east-1"),
    )
    while not pc.describe_index(settings.pinecone_index_name).status["ready"]:
        pass


@lru_cache
def get_vectorstore() -> PineconeVectorStore:
    """Return a Pinecone vector store bound to the configured namespace."""
    settings = get_settings()
    ensure_index()
    return PineconeVectorStore(
        index_name=settings.pinecone_index_name,
        embedding=get_embeddings(),
        namespace=settings.pinecone_namespace,
        pinecone_api_key=settings.pinecone_api_key,
    )


def add_documents(documents: list[Document]) -> list[str]:
    """Embed documents and upsert them into Pinecone; returns the vector ids."""
    return get_vectorstore().add_documents(documents)
