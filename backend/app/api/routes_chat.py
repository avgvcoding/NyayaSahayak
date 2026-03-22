from __future__ import annotations

from datetime import datetime, timezone

from fastapi import APIRouter, Depends, HTTPException

from app.api.dependencies import get_ollama_client, get_retriever
from app.config import Settings, get_settings
from app.core.guardrails import check_for_blocked_request
from app.core.language import resolve_response_language
from app.core.prompts import build_context_prompt, build_system_prompt, ensure_disclaimer
from app.core.schemas import ChatRequest, ChatResponse
from app.services.ollama_client import OllamaClient
from app.services.retrieval import HybridRetriever


router = APIRouter(prefix="/api/chat", tags=["chat"])


@router.post("", response_model=ChatResponse)
async def chat(
    request: ChatRequest,
    settings: Settings = Depends(get_settings),
    retriever: HybridRetriever = Depends(get_retriever),
    ollama_client: OllamaClient = Depends(get_ollama_client),
) -> ChatResponse:
    latest_user_message = next(
        (message.content for message in reversed(request.messages) if message.role == "user"),
        request.messages[-1].content,
    )
    language = resolve_response_language(request.preferred_language, latest_user_message)

    blocked_response = check_for_blocked_request(latest_user_message)
    if blocked_response:
        answer = ensure_disclaimer(blocked_response, settings.legal_disclaimer)
        return ChatResponse(
            answer=answer,
            disclaimer=settings.legal_disclaimer,
            language=language,
            sources=[],
            retrieved_at=datetime.now(timezone.utc),
        )

    sources = await retriever.search(latest_user_message, request.top_k)
    system_prompt = build_system_prompt(str(language), request.draft_mode, settings.legal_disclaimer)
    context_prompt = build_context_prompt(sources)

    history = [
        {"role": message.role, "content": message.content}
        for message in request.messages[-settings.conversation_history_limit :]
        if message.role in {"user", "assistant"}
    ]

    try:
        answer = await ollama_client.chat(
            [
                {"role": "system", "content": system_prompt},
                {"role": "system", "content": context_prompt},
                *history,
            ]
        )
    except RuntimeError as exc:
        raise HTTPException(status_code=503, detail=str(exc)) from exc
    answer = ensure_disclaimer(answer, settings.legal_disclaimer)

    return ChatResponse(
        answer=answer,
        disclaimer=settings.legal_disclaimer,
        language=language,
        sources=sources,
        retrieved_at=datetime.now(timezone.utc),
    )
