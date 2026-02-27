# Runbook

Operational guide for running, validating, and troubleshooting `rag-demo`.

## Service Endpoints

- Ollama: `http://localhost:11434`
- Qdrant: `http://localhost:6333`
- API: `http://localhost:8000`

## Standard Startup (Local)

1. Start Ollama:
```bash
ollama serve
```
2. Verify models exist:
```bash
ollama pull nomic-embed-text
ollama pull phi3:mini
```
3. Start Qdrant:
```bash
docker run -d --name qdrant -p 6333:6333 qdrant/qdrant
```
4. Activate project env:
```bash
cd /home/clyde/rag-demo
source .venv/bin/activate
```
5. Ingest docs:
```bash
python3 ingest_docs.py
```
6. Start API:
```bash
uvicorn api:app --host 0.0.0.0 --port 8000
```

## Standard Startup (Docker Compose)

1. Ensure Ollama is running on host.
2. Start stack:
```bash
cd /home/clyde/rag-demo/full-stack
docker compose up --build -d
```
3. Verify:
```bash
docker compose ps
curl http://localhost:8000/health
```

## Validation Checks

### Dependency checks

```bash
curl http://localhost:11434
curl http://localhost:6333
```

### API checks

```bash
curl http://localhost:8000/health
curl http://localhost:8000/metrics
curl -X POST http://localhost:8000/ask \
  -H "Content-Type: application/json" \
  -d '{"question":"Who is Clyde?"}'
```

### Retrieval checks

```bash
python3 query.py
python3 query_docs.py
python3 rag.py
python3 chat_cli.py
```

## Routine Operations

### Re-ingest after document changes

1. Add/edit files under `data/`
2. Re-run:
```bash
python3 ingest_docs.py
```
3. Re-test:
```bash
python3 query.py
```

### Restart API after code updates

Local:
```bash
pkill -f "uvicorn api:app" || true
uvicorn api:app --host 0.0.0.0 --port 8000
```

Docker:
```bash
cd /home/clyde/rag-demo/full-stack
docker compose up --build -d
```

## Incident Playbooks

### Symptom: `/health` is `degraded`

Possible causes:
- Ollama down
- Qdrant down
- Network path broken

Actions:
1. `curl` both dependencies directly.
2. If Qdrant unreachable, restart container.
3. If Ollama unreachable, restart `ollama serve`.
4. Re-test `/health`.

### Symptom: `Embedding service unavailable` or network errors

Actions:
1. Confirm Ollama running on `11434`.
2. Verify models are pulled.
3. Retry query script/API request.

### Symptom: `Vector search unavailable`

Actions:
1. Confirm Qdrant on `6333`.
2. Recreate collection by rerunning ingestion:
```bash
python3 ingest_docs.py
```
3. Retry `/ask`.

### Symptom: Answers are wrong or empty

Actions:
1. Run `python3 query.py` to inspect retrieved chunks.
2. Improve source document quality/coverage in `data/`.
3. Re-ingest and test again.

## Shutdown

Local Qdrant container:
```bash
docker stop qdrant
docker rm qdrant
```

Docker Compose stack:
```bash
cd /home/clyde/rag-demo/full-stack
docker compose down
```

## Notes

- Ingestion currently rebuilds collection `docs` each run.
- This is safe and deterministic, but not incremental.
