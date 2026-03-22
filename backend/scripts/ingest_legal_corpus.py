from __future__ import annotations

import json
import sys
from pathlib import Path

BACKEND_DIR = Path(__file__).resolve().parents[1]
if str(BACKEND_DIR) not in sys.path:
    sys.path.append(str(BACKEND_DIR))

from app.config import get_settings
from app.services.ingestion import LegalCorpusIngestor
from app.services.ollama_client import OllamaClient
from app.services.vector_store import ChromaVectorStore


def main() -> None:
    settings = get_settings()
    store = ChromaVectorStore(settings)
    ollama_client = OllamaClient(settings)
    ingestor = LegalCorpusIngestor(settings, store, ollama_client)
    manifest = ingestor.ingest(reset_index=True)
    print(json.dumps(manifest, indent=2))


if __name__ == "__main__":
    main()
