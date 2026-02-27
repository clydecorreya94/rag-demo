# Quickstart

Fastest path to run `rag-demo` locally.

## Prerequisites

- Python 3.10+
- Ollama running on `http://localhost:11434`
- Qdrant running on `http://localhost:6333`

Pull required Ollama models:

```bash
ollama pull nomic-embed-text
ollama pull phi3:mini
```

Start Ollama:

```bash
ollama serve
```

Start Qdrant (quick local Docker option):

```bash
docker run -d --name qdrant -p 6333:6333 qdrant/qdrant
```

## Local Setup

```bash
cd /home/clyde/rag-demo
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

## Ingest Documents

Put `.txt` and `.md` files under `data/`, then run:

```bash
python3 ingest_docs.py
```

## Query

Interactive CLI:

```bash
python3 chat_cli.py
```

API mode:

```bash
uvicorn api:app --host 0.0.0.0 --port 8000 --reload
```

Health check:

```bash
curl http://localhost:8000/health
```

Ask:

```bash
curl -X POST http://localhost:8000/ask \
  -H "Content-Type: application/json" \
  -d '{"question":"What is this server used for?"}'
```

## Docker Compose Mode

Run API + Qdrant:

```bash
cd /home/clyde/rag-demo/full-stack
docker compose up --build -d
```

Stop:

```bash
docker compose down
```

Note: Ollama still runs on host in Docker mode.
