from __future__ import annotations

from contextlib import asynccontextmanager

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.api.routes_chat import router as chat_router
from app.api.routes_health import router as health_router
from app.api.routes_retrieval import router as retrieval_router
from app.config import get_settings
from app.services.ollama_client import OllamaClient
from app.services.retrieval import HybridRetriever
from app.services.vector_store import ChromaVectorStore


@asynccontextmanager
async def lifespan(app: FastAPI):
    settings = get_settings()
    vector_store = ChromaVectorStore(settings)
    ollama_client = OllamaClient(settings)
    retriever = HybridRetriever(settings, vector_store, ollama_client)
    retriever.refresh()

    app.state.vector_store = vector_store
    app.state.ollama_client = ollama_client
    app.state.retriever = retriever
    yield


settings = get_settings()
app = FastAPI(title=settings.app_name, lifespan=lifespan)

app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.cors_origins_list,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(health_router)
app.include_router(chat_router)
app.include_router(retrieval_router)


@app.get("/")
async def root() -> dict[str, str]:
    return {"message": "NyayaSahayak API is running."}
