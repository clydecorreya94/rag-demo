import os
import requests
from qdrant_client import QdrantClient
from qdrant_client.models import Distance, VectorParams

DATA_DIR = "data"
COLLECTION = "docs"

OLLAMA_URL = "http://localhost:11434/api/embeddings"
QDRANT_URL = "http://localhost:6333"

client = QdrantClient(url=QDRANT_URL)

# Rebuild collection on each run so re-ingestion is idempotent.
client.recreate_collection(
    collection_name=COLLECTION,
    vectors_config=VectorParams(size=768, distance=Distance.COSINE),
)

def embed(text):
    r = requests.post(
        OLLAMA_URL,
        json={"model": "nomic-embed-text", "prompt": text},
        timeout=10
    )
    r.raise_for_status()
    return r.json()["embedding"]

def chunk_text(text, chunk_size=300):
    chunks = []
    for i in range(0, len(text), chunk_size):
        chunks.append(text[i:i+chunk_size])
    return chunks

point_id = 0

for filename in sorted(os.listdir(DATA_DIR)):
    filepath = os.path.join(DATA_DIR, filename)

    if not filename.endswith((".txt", ".md")):
        continue

    with open(filepath, "r", encoding="utf-8") as f:
        text = f.read()

    chunks = chunk_text(text)

    for chunk in chunks:
        vector = embed(chunk)

        client.upsert(
            collection_name=COLLECTION,
            points=[{
                "id": point_id,
                "vector": vector,
                "payload": {
                    "text": chunk,
                    "source": filename
                }
            }]
        )

        point_id += 1

print("Documents ingested successfully.")
