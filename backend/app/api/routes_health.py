from __future__ import annotations

from fastapi import APIRouter, Depends

from app.api.dependencies import get_ollama_client, get_vector_store
from app.config import Settings, get_settings
from app.core.schemas import HealthResponse
from app.services.ollama_client import OllamaClient
from app.services.vector_store import ChromaVectorStore


router = APIRouter(prefix="/api/health", tags=["health"])


@router.get("", response_model=HealthResponse)
async def health_check(
    settings: Settings = Depends(get_settings),
    ollama_client: OllamaClient = Depends(get_ollama_client),
    vector_store: ChromaVectorStore = Depends(get_vector_store),
) -> HealthResponse:
    return HealthResponse(
        status="ok",
        app_name=settings.app_name,
        chat_model=settings.ollama_chat_model,
        embed_model=settings.ollama_embed_model,
        collection_size=vector_store.count(),
        manifest_exists=settings.manifest_path.exists(),
        ollama_reachable=await ollama_client.is_available(),
    )
