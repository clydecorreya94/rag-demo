# Architecture

## Overview

`rag-demo` is a local Retrieval-Augmented Generation (RAG) system composed of:

- Ollama for embeddings (`nomic-embed-text`) and generation (`phi3:mini`)
- Qdrant for vector indexing and similarity search
- Python scripts for ingestion and querying
- FastAPI for HTTP access

## End-to-End Flow

1. User asks a question.
2. Question is converted to an embedding vector via Ollama `/api/embeddings`.
3. Qdrant performs nearest-neighbor search on collection `docs`.
4. Top retrieved chunks are concatenated as context.
5. Prompt is constructed with instruction + context + question.
6. Ollama `/api/generate` produces the final grounded answer.

## Components

### Ingestion Components

- `ingest.py`
  - Reads `notes.txt`
  - Splits by non-empty lines
  - Recreates `docs` collection and upserts points
- `ingest_docs.py`
  - Reads all `.txt`/`.md` files in `data/`
  - Chunks by fixed character window (`chunk_size=300`)
  - Recreates `docs` collection each run (idempotent rebuild)
  - Uses deterministic file order (`sorted(os.listdir(...))`)

### Retrieval / Query Components

- `query.py`: Retrieval-only smoke test (prints retrieved payload text)
- `query_docs.py`: Single-run retrieve + generate
- `rag.py`: Single-run end-to-end RAG example
- `chat_cli.py`: Interactive question loop

### API Components

- `api.py` (local mode)
  - `GET /health`: dependency checks + uptime
  - `GET /metrics`: service metadata
  - `POST /ask`: RAG endpoint
  - Returns `503` for embedding/search/generation dependency failures

- `full-stack/api/api.py` (container mode)
  - Same behavior as local API
  - Uses Docker-aware endpoints (`qdrant` service name and `host.docker.internal` for Ollama)

## Data Model

Qdrant collection:

- Name: `docs`
- Vector size: `768`
- Distance: `COSINE`

Point payload fields:

- `text`: chunk content
- `source`: file name (in `ingest_docs.py`)

## Deployment Modes

### Local Python Mode

- Run Qdrant + Ollama externally
- Execute scripts directly with Python
- Start API via `uvicorn api:app ...`

### Docker Compose Mode

- `full-stack/docker-compose.yml` starts:
  - `qdrant` container
  - `rag-api` container
- Ollama stays on host and is reached from container using `host.docker.internal`

## Failure Handling

- API `/ask` catches dependency failures and surfaces `503` with explicit details.
- CLI/query scripts include request timeouts and `raise_for_status()`.
- CLI wrappers print readable errors instead of full stack traces.

## Current Tradeoffs

- Chunking is naive fixed-size character splitting.
- No reranker or metadata filtering yet.
- Single collection (`docs`) for all sources.
- Ingestion rebuild strategy favors consistency over incremental updates.
