# 🤖 AGENTS.md — Developer & AI Assistant Operational Guide

> **Purpose:** Instructions for AI coding assistants (Google Antigravity, Claude Code, Cursor, Codex) working on the **Enterprise Legal AI RAG System**.

---

## 🛠️ Project Architecture & Conventions

### Key Components
1. **`rag.py`**: Core Retrieval-Augmented Generation engine.
   - Embeddings: Pinecone Inference API (`multilingual-e5-large`, 1024 dimensions).
   - Vector Store: Pinecone Cloud index (`lawfirm-rag`, cosine similarity metric).
   - Hybrid Reranker: Combines dense vector similarity scores with exact keyword/case-ref matching (`HC-2024-INT-XXX`).
   - Parent Document Retrieval: When an exact internal file match is confirmed, loads full multi-section PDF text to prevent multi-chunk factual truncation.
   - LLM: Groq Cloud `llama-3.3-70b-versatile` with `temperature=0.0`.
   - 6-Layer Anti-Hallucination Guardrails: Strict boundary enforcement, confidence scoring (High/Medium/Low), and missing context handling.

2. **`app.py`**: FastAPI backend API gateway.
   - `/api/chat` (POST): Processes user queries and returns verified answers + citations.
   - `/api/documents` (GET): Returns list of available case files.
   - `/api/upload` (POST): Accepts PDF uploads and triggers vector ingestion.
   - `/api/health` (GET): Lightweight keep-alive and health monitoring endpoint.

3. **`ingest.py` & `generate_100_internal_case_files.py`**:
   - Ingestion pipeline parsing legal PDFs with PyMuPDF (`fitz`), chunking via `RecursiveCharacterTextSplitter` (chunk_size=1000, chunk_overlap=150), and uploading to Pinecone.

4. **`frontend/`**:
   - React + Vite + Tailwind CSS dashboard with dark navy sidebar, live chat, responsive source citations, and real-time confidence badges.

---

## ⚡ Build, Run & Test Commands

```bash
# Setup virtualenv
python -m venv .venv
source .venv/bin/activate  # Windows: .venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt
pip install pytest httpx ruff

# Run backend API
python -m uvicorn app:app --host 0.0.0.0 --port 8000 --reload

# Run tests
pytest tests/ -v

# Run frontend build
python build_frontend.py
```

---

## 🔒 Security & Data Integrity Boundaries

- **Never commit `.env` files or hardcode API keys.**
- **Preserve Anti-Hallucination Layer Logic:** Any refactor to `rag.py` must maintain zero-temperature generation, citation matching, and the 6 anti-hallucination layers.
- **Never insert fabricated client data.** All sample documents must remain synthetic work products.
