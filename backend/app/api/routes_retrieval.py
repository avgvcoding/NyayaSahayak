from __future__ import annotations

from fastapi import APIRouter, Depends

from app.api.dependencies import get_retriever
from app.core.schemas import RetrievalRequest, RetrievalResponse
from app.services.retrieval import HybridRetriever


router = APIRouter(prefix="/api/retrieval", tags=["retrieval"])


@router.post("/search", response_model=RetrievalResponse)
async def search_sources(
    request: RetrievalRequest,
    retriever: HybridRetriever = Depends(get_retriever),
) -> RetrievalResponse:
    results = await retriever.search(request.query, request.top_k)
    return RetrievalResponse(query=request.query, results=results)
