from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
import requests
import time
from qdrant_client import QdrantClient

app = FastAPI()

OLLAMA_BASE = "http://host.docker.internal:11434"
QDRANT_URL = "http://qdrant:6333"

qdrant = QdrantClient(url=QDRANT_URL)
start_time = time.time()

class Question(BaseModel):
    question: str

def embed(text: str):
    r = requests.post(
        f"{OLLAMA_BASE}/api/embeddings",
        json={"model": "nomic-embed-text", "prompt": text},
        timeout=10
    )
    return r.json()["embedding"]

def llm(prompt: str):
    r = requests.post(
        f"{OLLAMA_BASE}/api/generate",
        json={
            "model": "phi3:mini",
            "prompt": prompt,
            "stream": False
        },
        timeout=30
    )
    return r.json()["response"]

@app.get("/health")
def health():
    status = {
        "status": "ok",
        "ollama": False,
        "qdrant": False,
        "uptime_seconds": int(time.time() - start_time)
    }

    # Check Ollama
    try:
        r = requests.get(f"{OLLAMA_BASE}", timeout=3)
        status["ollama"] = r.status_code == 200
    except Exception:
        status["ollama"] = False

    # Check Qdrant
    try:
        r = requests.get(QDRANT_URL, timeout=3)
        status["qdrant"] = r.status_code == 200
    except Exception:
        status["qdrant"] = False

    if not status["ollama"] or not status["qdrant"]:
        status["status"] = "degraded"

    return status

@app.get("/metrics")
def metrics():
    return {
        "service": "rag-api",
        "uptime_seconds": int(time.time() - start_time),
        "dependencies": {
            "ollama": OLLAMA_BASE,
            "qdrant": QDRANT_URL
        }
    }

@app.post("/ask")
def ask(q: Question):
    try:
        qvec = embed(q.question)
    except Exception as e:
        raise HTTPException(status_code=503, detail=f"Embedding service unavailable: {e}")

    try:
        results = qdrant.search(
            collection_name="docs",
            query_vector=qvec,
            limit=3
        )
    except Exception as e:
        raise HTTPException(status_code=503, detail=f"Vector search unavailable: {e}")

    context = "\n".join([r.payload["text"] for r in results])

    final_prompt = f"""
You are an assistant.
Answer ONLY using the context below.

Context:
{context}

Question:
{q.question}
"""

    try:
        answer = llm(final_prompt)
    except Exception as e:
        raise HTTPException(status_code=503, detail=f"LLM generation unavailable: {e}")

    return {"answer": answer}
