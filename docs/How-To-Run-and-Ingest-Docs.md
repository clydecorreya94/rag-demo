# 📘 How to Add, Ingest, and Query New Documents (RAG Guide)

This document is a hands-on guide to help you:
- Add new documents
- Ingest them into the vector database (Qdrant)
- Query them interactively using your local RAG setup

Use this anytime you forget the flow or want to rebuild.

---

## 🧠 High-Level Flow

Add Docs → Chunk → Embed → Store (Qdrant) → Query → LLM Answer

---

## 📂 Folder Structure

rag-demo/
├─ data/               ← put your documents here
│  ├─ ai_notes.md
│  ├─ go_basics.txt
│  └─ any_doc.md
├─ ingest_docs.py
├─ chat_cli.py
├─ api/
└─ docs

---

## ✍️ Step 1: Add New Documents

cd ~/rag-demo/data

Create or copy files:
nano my_notes.md

Example content:
Go is a statically typed programming language.
Goroutines are lightweight threads.

Supported formats:
- .txt
- .md

---

## 📥 Step 2: Ingest Documents

cd ~/rag-demo
source .venv/bin/activate
python ingest_docs.py

Expected:
Documents ingested successfully.

---

## 🔁 Re-ingesting

Re-run ingestion whenever docs change.

Optional (advanced):
client.delete_collection("docs")

---

## 🔎 Step 3: Query (Interactive)

python chat_cli.py

Example:
You > What are goroutines?
AI  > Goroutines are lightweight threads used in Go.

---

## ⚠️ Notes

- Always ingest before querying
- Ollama and Qdrant must be running
- Use small models for 8GB RAM

---

## 🏆 Interview Value

You can explain:
- Document ingestion
- Vector search
- Prompt grounding
- RAG vs fine-tuning

---

## ✅ Checklist

- Ollama running
- Qdrant running
- Docs added
- Ingestion done
- CLI/API running

---
