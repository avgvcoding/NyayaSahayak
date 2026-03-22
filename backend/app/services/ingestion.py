from __future__ import annotations

import json
from dataclasses import dataclass
from datetime import datetime, timezone
from urllib.parse import urljoin

import httpx
import trafilatura
from bs4 import BeautifulSoup
from pypdf import PdfReader

from app.config import Settings
from app.services.chunking import chunk_text
from app.services.ollama_client import OllamaClient
from app.services.sources import DEFAULT_LEGAL_SOURCES, SourceSeed
from app.services.vector_store import ChromaVectorStore


@dataclass(slots=True)
class FetchedDocument:
    slug: str
    title: str
    source_url: str
    text: str
    tags: list[str]


class LegalCorpusIngestor:
    def __init__(self, settings: Settings, store: ChromaVectorStore, ollama_client: OllamaClient) -> None:
        self.settings = settings
        self.store = store
        self.ollama_client = ollama_client

    def ingest(self, *, reset_index: bool = True, sources: list[SourceSeed] | None = None) -> dict[str, object]:
        active_sources = sources or DEFAULT_LEGAL_SOURCES
        if reset_index:
            self.store.reset()

        manifest_sources: list[dict[str, object]] = []
        failed_sources: list[dict[str, str]] = []
        total_chunks = 0

        for source in active_sources:
            try:
                document = self._fetch_document(source)
            except Exception as exc:  # noqa: BLE001
                failed_sources.append(
                    {
                        "slug": source.slug,
                        "title": source.title,
                        "url": source.url,
                        "error": str(exc),
                    }
                )
                continue

            raw_path = self.settings.documents_dir / f"{source.slug}.txt"
            raw_path.write_text(document.text, encoding="utf-8")

            chunks = chunk_text(
                source_slug=document.slug,
                title=document.title,
                source_url=document.source_url,
                text=document.text,
                tags=document.tags,
            )
            if chunks:
                embeddings = self.ollama_client.embed_sync([chunk.text for chunk in chunks])
                self.store.upsert(chunks, embeddings)

            total_chunks += len(chunks)
            manifest_sources.append(
                {
                    "slug": source.slug,
                    "title": source.title,
                    "url": source.url,
                    "chunk_count": len(chunks),
                    "saved_to": str(raw_path.relative_to(self.settings.documents_dir.parent.parent)),
                }
            )

        manifest = {
            "generated_at": datetime.now(timezone.utc).isoformat(),
            "source_count": len(manifest_sources),
            "failed_source_count": len(failed_sources),
            "chunk_count": total_chunks,
            "sources": manifest_sources,
            "failed_sources": failed_sources,
        }
        self.settings.manifest_path.write_text(json.dumps(manifest, indent=2), encoding="utf-8")
        return manifest

    def _fetch_document(self, source: SourceSeed) -> FetchedDocument:
        with httpx.Client(timeout=60, follow_redirects=True) as client:
            response = client.get(source.url)
            response.raise_for_status()

            content_type = response.headers.get("content-type", "")
            if source.source_type == "pdf" or "pdf" in content_type or source.url.lower().endswith(".pdf"):
                text = self._extract_pdf_text(response.content)
            else:
                text = self._extract_html_text(response.text)
                pdf_text = self._maybe_extract_linked_pdf(response.text, source.url, client)
                if pdf_text and len(pdf_text) > len(text):
                    text = pdf_text

        return FetchedDocument(
            slug=source.slug,
            title=source.title,
            source_url=source.url,
            text=text,
            tags=source.tags,
        )

    def _extract_html_text(self, html: str) -> str:
        extracted = trafilatura.extract(
            html,
            include_comments=False,
            include_links=True,
            favor_precision=True,
        )
        if extracted:
            return extracted
        soup = BeautifulSoup(html, "html.parser")
        return "\n".join(part.strip() for part in soup.get_text("\n").splitlines() if part.strip())

    def _maybe_extract_linked_pdf(self, html: str, base_url: str, client: httpx.Client) -> str | None:
        soup = BeautifulSoup(html, "html.parser")
        for link in soup.select("a[href]"):
            href = link.get("href", "")
            text = link.get_text(" ", strip=True).lower()
            if href.lower().endswith(".pdf") or "accessible version" in text or "download" in text:
                try:
                    pdf_url = urljoin(base_url, href)
                    response = client.get(pdf_url)
                    response.raise_for_status()
                except httpx.HTTPError:
                    continue
                content_type = response.headers.get("content-type", "")
                if "pdf" not in content_type and not pdf_url.lower().endswith(".pdf"):
                    continue
                return self._extract_pdf_text(response.content)
        return None

    def _extract_pdf_text(self, raw_bytes: bytes) -> str:
        temp_path = self.settings.documents_dir / "_temp_ingest.pdf"
        temp_path.write_bytes(raw_bytes)
        try:
            reader = PdfReader(str(temp_path))
            return "\n".join(page.extract_text() or "" for page in reader.pages)
        finally:
            temp_path.unlink(missing_ok=True)
