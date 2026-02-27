import requests
from qdrant_client import QdrantClient

OLLAMA_BASE = "http://localhost:11434"
client = QdrantClient(url="http://localhost:6333")

def embed(text):
    r = requests.post(
        f"{OLLAMA_BASE}/api/embeddings",
        json={"model": "nomic-embed-text", "prompt": text},
        timeout=10
    )
    r.raise_for_status()
    return r.json()["embedding"]

def llm(prompt):
    r = requests.post(
        f"{OLLAMA_BASE}/api/generate",
        json={
            "model": "phi3:mini",
            "prompt": prompt,
            "stream": False
        },
        timeout=30
    )
    r.raise_for_status()
    return r.json()["response"]

def main():
    question = "Explain what this server is used for."

    qvec = embed(question)

    results = client.search(
        collection_name="docs",
        query_vector=qvec,
        limit=3
    )

    context = "\n".join([r.payload["text"] for r in results])

    final_prompt = f"""
You are an assistant. Answer ONLY using the context below.

Context:
{context}

Question:
{question}
"""

    print(llm(final_prompt))


if __name__ == "__main__":
    try:
        main()
    except requests.RequestException as e:
        print(f"Network error while querying services: {e}")
    except Exception as e:
        print(f"RAG run failed: {e}")
