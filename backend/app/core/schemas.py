from __future__ import annotations

from datetime import datetime
from typing import Literal

from pydantic import BaseModel, Field


MessageRole = Literal["system", "user", "assistant"]
LanguagePreference = Literal["auto", "en", "hi", "bilingual"]
DraftMode = Literal["general", "fir_application", "complaint_letter", "legal_notice"]


class ChatMessage(BaseModel):
    role: MessageRole
    content: str = Field(min_length=1)


class SourceChunk(BaseModel):
    id: str
    title: str
    source_url: str | None = None
    source_slug: str
    snippet: str
    score: float = 0.0
    tags: list[str] = Field(default_factory=list)


class ChatRequest(BaseModel):
    messages: list[ChatMessage] = Field(min_length=1)
    preferred_language: LanguagePreference = "auto"
    draft_mode: DraftMode = "general"
    top_k: int | None = Field(default=None, ge=1, le=12)


class ChatResponse(BaseModel):
    answer: str
    disclaimer: str
    language: LanguagePreference | Literal["en", "hi"]
    sources: list[SourceChunk] = Field(default_factory=list)
    retrieved_at: datetime


class RetrievalRequest(BaseModel):
    query: str = Field(min_length=3)
    top_k: int | None = Field(default=None, ge=1, le=12)


class RetrievalResponse(BaseModel):
    query: str
    results: list[SourceChunk]


class HealthResponse(BaseModel):
    status: str
    app_name: str
    chat_model: str
    embed_model: str
    collection_size: int
    manifest_exists: bool
    ollama_reachable: bool
