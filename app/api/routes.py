"""REST endpoints for the HR Policy Copilot API."""
from fastapi import APIRouter

router = APIRouter(prefix="/api", tags=["chat"])

# TODO: POST /chat -> invoke the LangGraph workflow and return the answer
# TODO: POST /documents -> authorized HR upload for ingestion
