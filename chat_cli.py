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

print("🔹 RAG CLI ready. Type 'exit' to quit.\n")

while True:
    question = input("You > ")
    if question.lower() in ("exit", "quit"):
        break

    try:
        qvec = embed(question)

        results = client.search(
            collection_name="docs",
            query_vector=qvec,
            limit=3
        )

        context = "\n".join([r.payload["text"] for r in results])

        prompt = f"""
Answer ONLY using the context below.
If the answer is not present, say "I don't know".

Context:
{context}

Question:
{question}
"""

        answer = llm(prompt)
        print("\nAI >", answer, "\n")
    except requests.RequestException as e:
        print(f"\nNetwork error while querying services: {e}\n")
    except Exception as e:
        print(f"\nQuery failed: {e}\n")
