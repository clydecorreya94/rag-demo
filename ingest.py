import requests
from qdrant_client import QdrantClient
from qdrant_client.models import Distance, VectorParams

OLLAMA_URL = "http://localhost:11434/api/embeddings"
QDRANT_URL = "http://localhost:6333"

client = QdrantClient(url=QDRANT_URL)

COLLECTION = "docs"

client.recreate_collection(
    collection_name=COLLECTION,
    vectors_config=VectorParams(size=768, distance=Distance.COSINE),
)

def embed(text):
    r = requests.post(OLLAMA_URL, json={
        "model": "nomic-embed-text",
        "prompt": text
    }, timeout=10)
    r.raise_for_status()
    return r.json()["embedding"]

with open("notes.txt") as f:
    text = f.read()

chunks = [line for line in text.split("\n") if line.strip()]

points = []
for i, chunk in enumerate(chunks):
    vec = embed(chunk)
    points.append({
        "id": i,
        "vector": vec,
        "payload": {"text": chunk}
    })

client.upsert(collection_name=COLLECTION, points=points)

print("Ingested", len(points), "chunks")
