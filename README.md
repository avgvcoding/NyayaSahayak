# NyayaSahayak

NyayaSahayak is a full-stack AI legal assistance chatbot for India built around local retrieval-augmented generation. It is designed for plain-language legal awareness, not case-specific legal representation.

**Disclaimer:** This chatbot provides general legal information and is not a substitute for a professional lawyer.

## Demo screenshots

### Homepage

![NyayaSahayak homepage](demo_images/homepage.png)

### Chat page

![NyayaSahayak chat page](demo_images/chat-page.png)

### About page

![NyayaSahayak about page](demo_images/about-page.png)

## What is included

- FastAPI backend for chat, retrieval, and health checks
- Local RAG pipeline with automated legal source ingestion, chunking, embeddings, and ChromaDB persistence
- Hybrid retrieval that combines dense vector search with BM25 keyword scoring
- Next.js + Tailwind frontend with a stronger legal-branded design, intentional image slots, and chat UX
- Drafting-oriented chat modes for FIR applications, complaint letters, and legal notices
- Source registry seeded with official Indian legal and public-policy URLs

## Model decisions

Research was refreshed on **March 22, 2026** before selecting defaults.

### Default local chat model

**Chosen:** `qwen2.5:1.5b`

Why it won:
- Ollama lists `qwen2.5:1.5b` at **986MB** with **Q4_K_M** quantization.
- The Ollama page also states Qwen2.5 has **multilingual support**, and the 1.5B variant is under **Apache 2.0**.
- In repeated local RAG tests on an RTX 3050 4GB, `qwen2.5:1.5b` completed cleanly without exposing reasoning text or crashing Ollama.
- That makes it the best practical default for this exact hardware target, even though larger models score higher on paper.

### Evaluated alternatives

- `qwen3:4b`
  - Official Ollama and Qwen pages describe Qwen 3 as a **thinking / non-thinking hybrid** model.
  - On this project's local RTX 3050 4GB setup, it was too slow, surfaced reasoning-style output, and frequently crashed Ollama during RAG requests.
- `qwen2.5:3b`
  - Cleaner than `qwen3:4b` for direct answers, but still unstable in repeated full RAG runs on this 4GB card.
- `mistralai/Ministral-3-3B-Instruct-2512-BF16`
  - Strong true open-source option under Apache 2.0.
  - Official card says it can fit in **less than 8GB** when quantized, which makes it a useful fallback, but still not ideal for a strict 4GB target.
- `meta-llama/Llama-3.2-3B-Instruct`
  - Usable, but slower than `qwen2.5:1.5b` in local tests and under the **Llama 3.2 Community License**.
- `microsoft/Phi-4-mini-instruct`
  - MIT licensed and compact, but less attractive for Hindi-first deployment than Qwen or Gemma.
- `gemma3:4b`
  - Official Ollama page highlights **140+ languages** and QAT variants with roughly **3x lower memory** than BF16, but Gemma is an open-weight model with custom terms rather than a straightforward open-source license.

### Default embedding model

**Chosen:** `nomic-embed-text-v2-moe`

Why:
- Multilingual retrieval is important for English and Hindi queries.
- Running embeddings through local Ollama keeps the backend simple and avoids adding a separate Torch runtime just for embeddings.
- If you need a lighter alternative, switch to `intfloat/multilingual-e5-small` by replacing the embedding client with a Sentence Transformers path.

## Project structure

```text
backend/
  app/
    api/
    core/
    services/
  scripts/
frontend/
  app/
  components/
  lib/
```

## Source coverage

The ingestion registry currently includes official or government-managed pages for topics such as:

- Constitution of India
- Indian Penal Code (legacy reference)
- Bharatiya Nyaya Sanhita, 2023
- Bharatiya Nagarik Suraksha Sanhita, 2023
- Information Technology Act, 2000
- Industrial Relations Code, 2020
- Tele-Law programme
- NALSA legal service reports
- Department of Consumer Affairs updates
- National Consumer Helpline app information
- National Cyber Crime Reporting Portal

The fetcher first extracts HTML content, then tries linked PDFs when a page exposes an accessible version or download.

## Prerequisites

- Windows, Linux, or macOS
- Python 3.11+
- Node.js 20+
- Ollama installed locally

If Windows reports that `python` is unavailable because of App Installer aliases, either disable those aliases or invoke your installed Python interpreter directly.

## Setup

### 1. Copy environment variables

```bash
cp .env.example .env
```

On Windows PowerShell:

```powershell
Copy-Item .env.example .env
```

### 2. Pull local models with Ollama

```bash
ollama pull qwen2.5:1.5b
ollama pull nomic-embed-text-v2-moe
```

Optional alternatives:

```bash
ollama pull qwen2.5:3b
ollama pull llama3.2:3b
ollama pull qwen3:4b
```

### 3. Install backend dependencies

```bash
python -m venv .venv
. .venv/bin/activate
pip install -r backend/requirements.txt
```

On Windows PowerShell:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r backend\requirements.txt
```

### 4. Install frontend dependencies

```bash
cd frontend
npm install
cd ..
```

## Ingest the legal corpus

Run this after Ollama is up and the embedding model is pulled:

```bash
python backend/scripts/ingest_legal_corpus.py
```

This will:
- Fetch the registered legal/public-policy sources
- Save extracted text into `backend/data/documents`
- Chunk and embed the corpus
- Persist the index into `backend/data/chroma`
- Write a manifest to `backend/data/ingested_manifest.json`

## Run the app

### Backend

```bash
uvicorn app.main:app --app-dir backend --reload --host 0.0.0.0 --port 8000
```

### Frontend

```bash
cd frontend
npm run dev
```

Open [http://localhost:3000](http://localhost:3000).

## API endpoints

- `GET /api/health`
- `POST /api/chat`
- `POST /api/retrieval/search`

## Notes on safety

- The backend appends the legal disclaimer if the model forgets it.
- The chatbot is instructed to avoid final legal advice.
- A small guardrail layer blocks obviously harmful requests like evidence tampering, fake complaints, and cyber abuse instructions.

## Verification status

Runtime validation was refreshed on **March 22, 2026** in the local workspace with Ollama running:

1. `POST /api/chat` succeeded through the FastAPI app for a greeting and a follow-up legal question.
2. Direct repeated RAG calls with `qwen2.5:1.5b` completed reliably on the RTX 3050 4GB target.
3. `qwen2.5:3b` and `qwen3:4b` were both tested and rejected as defaults because they were unstable on this GPU when combined with local embeddings.

You should still run the full app on your machine and verify:

1. `ollama list`
2. `python backend/scripts/ingest_legal_corpus.py`
3. `uvicorn app.main:app --app-dir backend --reload`
4. `cd frontend && npm run dev`

## Research links

- Qwen 2.5 1.5B on Ollama: [https://ollama.com/library/qwen2.5:1.5b](https://ollama.com/library/qwen2.5:1.5b)
- Qwen 3 on Ollama: [https://ollama.com/library/qwen3:4b](https://ollama.com/library/qwen3:4b)
- Qwen 3 official announcement: [https://qwenlm.github.io/blog/qwen3/](https://qwenlm.github.io/blog/qwen3/)
- Phi-4-mini-instruct: [https://huggingface.co/microsoft/Phi-4-mini-instruct](https://huggingface.co/microsoft/Phi-4-mini-instruct)
- Llama 3.2 3B Instruct: [https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct](https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct)
- Ministral 3 3B Instruct: [https://huggingface.co/mistralai/Ministral-3-3B-Instruct-2512-BF16](https://huggingface.co/mistralai/Ministral-3-3B-Instruct-2512-BF16)
- Gemma 3 on Ollama: [https://ollama.com/library/gemma3:4b-cloud](https://ollama.com/library/gemma3:4b-cloud)
- `multilingual-e5-small`: [https://huggingface.co/intfloat/multilingual-e5-small](https://huggingface.co/intfloat/multilingual-e5-small)
