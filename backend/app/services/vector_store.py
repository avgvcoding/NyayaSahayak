from __future__ import annotations

from dataclasses import dataclass

import chromadb
from chromadb.config import Settings as ChromaSettings

from app.config import Settings
from app.services.chunking import TextChunk


@dataclass(slots=True)
class StoredChunk:
    id: str
    text: str
    title: str
    source_url: str | None
    source_slug: str
    tags: list[str]
    score: float = 0.0


class ChromaVectorStore:
    def __init__(self, settings: Settings) -> None:
        self.settings = settings
        self.client = chromadb.PersistentClient(
            path=str(settings.chroma_dir),
            settings=ChromaSettings(
                anonymized_telemetry=False,
                chroma_product_telemetry_impl="app.services.chroma_telemetry.NoOpProductTelemetry",
                chroma_telemetry_impl="app.services.chroma_telemetry.NoOpProductTelemetry",
            ),
        )
        self.collection = self.client.get_or_create_collection(
            name=settings.chroma_collection,
            metadata={"hnsw:space": "cosine"},
        )

    def reset(self) -> None:
        ids = self.collection.get(include=[])["ids"]
        if ids:
            self.collection.delete(ids=ids)

    def upsert(self, chunks: list[TextChunk], embeddings: list[list[float]]) -> None:
        if not chunks:
            return
        self.collection.upsert(
            ids=[chunk.chunk_id for chunk in chunks],
            documents=[chunk.text for chunk in chunks],
            embeddings=embeddings,
            metadatas=[
                {
                    "title": chunk.title,
                    "source_url": chunk.source_url or "",
                    "source_slug": chunk.source_slug,
                    "tags": ",".join(chunk.tags),
                }
                for chunk in chunks
            ],
        )

    def query(self, embedding: list[float], top_k: int) -> list[StoredChunk]:
        result = self.collection.query(
            query_embeddings=[embedding],
            n_results=top_k,
            include=["documents", "metadatas", "distances"],
        )
        documents = result.get("documents", [[]])[0]
        metadatas = result.get("metadatas", [[]])[0]
        distances = result.get("distances", [[]])[0]
        ids = result.get("ids", [[]])[0]

        chunks: list[StoredChunk] = []
        for chunk_id, document, metadata, distance in zip(ids, documents, metadatas, distances, strict=False):
            chunks.append(
                StoredChunk(
                    id=chunk_id,
                    text=document,
                    title=metadata.get("title", "Untitled source"),
                    source_url=metadata.get("source_url") or None,
                    source_slug=metadata.get("source_slug", "unknown"),
                    tags=[tag for tag in metadata.get("tags", "").split(",") if tag],
                    score=max(0.0, 1.0 - float(distance)),
                )
            )
        return chunks

    def all_chunks(self) -> list[StoredChunk]:
        result = self.collection.get(include=["documents", "metadatas"])
        chunks: list[StoredChunk] = []
        for chunk_id, document, metadata in zip(
            result.get("ids", []),
            result.get("documents", []),
            result.get("metadatas", []),
            strict=False,
        ):
            chunks.append(
                StoredChunk(
                    id=chunk_id,
                    text=document,
                    title=metadata.get("title", "Untitled source"),
                    source_url=metadata.get("source_url") or None,
                    source_slug=metadata.get("source_slug", "unknown"),
                    tags=[tag for tag in metadata.get("tags", "").split(",") if tag],
                )
            )
        return chunks

    def count(self) -> int:
        return self.collection.count()
