# rag-demo

Local Retrieval-Augmented Generation (RAG) demo using:
- Ollama for embeddings and generation
- Qdrant for vector storage/search
- FastAPI + Python scripts for querying

## Documentation

- [Quickstart](/home/clyde/rag-demo/docs/Quickstart.md)
- [Architecture](/home/clyde/rag-demo/docs/Architecture.md)
- [Runbook](/home/clyde/rag-demo/docs/Runbook.md)
- [How-To-Run-and-Ingest-Docs](/home/clyde/rag-demo/docs/How-To-Run-and-Ingest-Docs.md)

## Project Layout

```text
rag-demo/
├── api.py
├── chat_cli.py
├── ingest.py
├── ingest_docs.py
├── query.py
├── query_docs.py
├── rag.py
├── requirements.txt
├── data/
├── docs/
└── full-stack/
```

## Quick Commands

```bash
cd /home/clyde/rag-demo
source .venv/bin/activate
python3 ingest_docs.py
python3 chat_cli.py
uvicorn api:app --host 0.0.0.0 --port 8000 --reload
```
