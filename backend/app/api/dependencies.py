from __future__ import annotations

from fastapi import Request

from app.services.ollama_client import OllamaClient
from app.services.retrieval import HybridRetriever
from app.services.vector_store import ChromaVectorStore


def get_ollama_client(request: Request) -> OllamaClient:
    return request.app.state.ollama_client


def get_vector_store(request: Request) -> ChromaVectorStore:
    return request.app.state.vector_store


def get_retriever(request: Request) -> HybridRetriever:
    return request.app.state.retriever
