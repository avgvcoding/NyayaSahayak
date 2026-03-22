from __future__ import annotations

import re
from collections import defaultdict

from rank_bm25 import BM25Okapi

from app.config import Settings
from app.core.schemas import SourceChunk
from app.services.ollama_client import OllamaClient
from app.services.vector_store import ChromaVectorStore, StoredChunk


TOKEN_PATTERN = re.compile(r"[A-Za-z0-9_]+")


def _tokenize(text: str) -> list[str]:
    return TOKEN_PATTERN.findall(text.lower())


class HybridRetriever:
    def __init__(self, settings: Settings, store: ChromaVectorStore, ollama_client: OllamaClient) -> None:
        self.settings = settings
        self.store = store
        self.ollama_client = ollama_client
        self._bm25: BM25Okapi | None = None
        self._corpus: list[StoredChunk] = []

    def refresh(self) -> None:
        self._corpus = self.store.all_chunks()
        tokenized_corpus = [_tokenize(chunk.text) for chunk in self._corpus]
        self._bm25 = BM25Okapi(tokenized_corpus) if tokenized_corpus else None

    async def search(self, query: str, top_k: int | None = None) -> list[SourceChunk]:
        requested_k = top_k or self.settings.retrieval_top_k
        dense_candidates = await self._dense_search(query, requested_k * 2)
        lexical_candidates = self._keyword_search(query, requested_k * 2)
        fused = self._fuse(dense_candidates, lexical_candidates)
        return [
            SourceChunk(
                id=chunk.id,
                title=chunk.title,
                source_url=chunk.source_url,
                source_slug=chunk.source_slug,
                snippet=chunk.text[: self.settings.retrieval_snippet_chars],
                score=score,
                tags=chunk.tags,
            )
            for chunk, score in fused[:requested_k]
        ]

    async def _dense_search(self, query: str, top_k: int) -> list[StoredChunk]:
        embedding = (await self.ollama_client.embed([query]))[0]
        return self.store.query(embedding, top_k)

    def _keyword_search(self, query: str, top_k: int) -> list[StoredChunk]:
        if self._bm25 is None:
            self.refresh()
        if self._bm25 is None:
            return []

        scores = self._bm25.get_scores(_tokenize(query))
        ranked = sorted(
            zip(self._corpus, scores, strict=False),
            key=lambda item: item[1],
            reverse=True,
        )
        output: list[StoredChunk] = []
        for chunk, score in ranked[:top_k]:
            output.append(
                StoredChunk(
                    id=chunk.id,
                    text=chunk.text,
                    title=chunk.title,
                    source_url=chunk.source_url,
                    source_slug=chunk.source_slug,
                    tags=chunk.tags,
                    score=float(score),
                )
            )
        return output

    def _fuse(
        self,
        dense_candidates: list[StoredChunk],
        lexical_candidates: list[StoredChunk],
    ) -> list[tuple[StoredChunk, float]]:
        lookup: dict[str, StoredChunk] = {}
        scores: defaultdict[str, float] = defaultdict(float)
        k = 60

        for rank, chunk in enumerate(dense_candidates, start=1):
            lookup[chunk.id] = chunk
            scores[chunk.id] += self.settings.hybrid_dense_weight / (k + rank)

        for rank, chunk in enumerate(lexical_candidates, start=1):
            if chunk.id not in lookup:
                lookup[chunk.id] = chunk
            scores[chunk.id] += self.settings.hybrid_keyword_weight / (k + rank)

        ranked = sorted(scores.items(), key=lambda item: item[1], reverse=True)
        return [(lookup[chunk_id], score) for chunk_id, score in ranked]
