import requests
from qdrant_client import QdrantClient

client = QdrantClient(url="http://localhost:6333")

def embed(text):
    r = requests.post(
        "http://localhost:11434/api/embeddings",
        json={"model": "nomic-embed-text", "prompt": text},
        timeout=10
    )
    r.raise_for_status()
    return r.json()["embedding"]

def main():
    question = "What is this server used for?"
    qvec = embed(question)

    results = client.search(
        collection_name="docs",
        query_vector=qvec,
        limit=3
    )

    for r in results:
        print("-", r.payload["text"])


if __name__ == "__main__":
    try:
        main()
    except requests.RequestException as e:
        print(f"Network error while querying services: {e}")
    except Exception as e:
        print(f"Query failed: {e}")
