from __future__ import annotations

import hashlib
import re
from dataclasses import dataclass


WHITESPACE_PATTERN = re.compile(r"\s+")


@dataclass(slots=True)
class TextChunk:
    chunk_id: str
    source_slug: str
    title: str
    source_url: str | None
    text: str
    tags: list[str]


def normalize_text(text: str) -> str:
    cleaned = text.replace("\x00", " ").replace("\u00a0", " ")
    cleaned = cleaned.replace("\r", "\n")
    cleaned = re.sub(r"\n{3,}", "\n\n", cleaned)
    cleaned = WHITESPACE_PATTERN.sub(" ", cleaned)
    return cleaned.strip()


def chunk_text(
    *,
    source_slug: str,
    title: str,
    source_url: str | None,
    text: str,
    tags: list[str],
    chunk_size: int = 1400,
    chunk_overlap: int = 250,
) -> list[TextChunk]:
    normalized = normalize_text(text)
    if not normalized:
        return []

    paragraphs = [part.strip() for part in normalized.split(". ") if part.strip()]
    chunks: list[TextChunk] = []
    buffer = ""

    for paragraph in paragraphs:
        candidate = f"{buffer}. {paragraph}".strip(". ").strip()
        if len(candidate) <= chunk_size:
            buffer = candidate
            continue

        if buffer:
            chunks.append(
                _build_chunk(
                    source_slug=source_slug,
                    title=title,
                    source_url=source_url,
                    text=buffer,
                    tags=tags,
                )
            )
            tail = buffer[-chunk_overlap:].strip()
            buffer = f"{tail}. {paragraph}".strip(". ").strip()
        else:
            chunks.append(
                _build_chunk(
                    source_slug=source_slug,
                    title=title,
                    source_url=source_url,
                    text=paragraph[:chunk_size],
                    tags=tags,
                )
            )
            buffer = paragraph[chunk_size - chunk_overlap :].strip()

    if buffer:
        chunks.append(
            _build_chunk(
                source_slug=source_slug,
                title=title,
                source_url=source_url,
                text=buffer,
                tags=tags,
            )
        )

    deduped: dict[str, TextChunk] = {}
    for chunk in chunks:
        deduped[chunk.chunk_id] = chunk
    return list(deduped.values())


def _build_chunk(
    *,
    source_slug: str,
    title: str,
    source_url: str | None,
    text: str,
    tags: list[str],
) -> TextChunk:
    digest = hashlib.md5(f"{source_slug}:{text}".encode("utf-8"), usedforsecurity=False).hexdigest()[:12]
    return TextChunk(
        chunk_id=f"{source_slug}-{digest}",
        source_slug=source_slug,
        title=title,
        source_url=source_url,
        text=text.strip(),
        tags=tags,
    )
