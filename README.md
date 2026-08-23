<!-- PROJECT SHIELDS -->
<div align="center">

[![Watch Video Demo](https://img.shields.io/badge/Video%20Demo-Watch%20on%20YouTube-FF0000?style=for-the-badge&logo=youtube&logoColor=white)](https://youtu.be/mNjyTaKX80g)

<br/>

![CI Pipeline](https://img.shields.io/github/actions/workflow/status/akashchandradas7/legal-ai-rag-system/ci.yml?branch=main&style=flat&logo=github)
![Python Version](https://img.shields.io/badge/python-3.11%20%7C%203.12-blue?style=flat&logo=python&logoColor=white)
![FastAPI](https://img.shields.io/badge/FastAPI-0.100%2B-009688?style=flat&logo=fastapi&logoColor=white)
![Pinecone](https://img.shields.io/badge/Vector%20DB-Pinecone-000000?style=flat)
![LLM Engine](https://img.shields.io/badge/LLM-Groq%20Llama--3.3--70B-F55036?style=flat)
![License](https://img.shields.io/badge/license-MIT-green?style=flat)

</div>

<div align="center">
  <h1>🏛️ Enterprise Legal AI RAG System</h1>
  <p><strong>Production-grade Retrieval-Augmented Generation platform engineered for law firms, legal research, and regulatory compliance with 6-Layer Anti-Hallucination Guardrails and Parent Document Retrieval.</strong></p>
  
  <p>
    <a href="https://youtu.be/mNjyTaKX80g"><strong>Watch Video Demo »</strong></a>
    ·
    <a href="docs/architecture.md"><strong>Architecture Specs »</strong></a>
    ·
    <a href="docs/api.md"><strong>API Reference »</strong></a>
  </p>
</div>

---

## 📺 Project Demo

Watch the complete walkthrough and live demonstration of the Enterprise Legal AI RAG System in action:

<div align="center">
  <a href="https://youtu.be/mNjyTaKX80g" target="_blank">
    <img src="https://img.youtube.com/vi/mNjyTaKX80g/maxresdefault.jpg" alt="Enterprise Legal AI RAG System Demo" width="720" style="border-radius: 8px; box-shadow: 0 4px 12px rgba(0,0,0,0.15);" />
  </a>
  <p><em>Click the image above to watch the full project demo on YouTube</em></p>
</div>

---

## 💡 Why This Project?

Legal research carries **zero tolerance for hallucinations**. A single fabricated case citation, misplaced settlement figure, or misquoted liability cap can lead to severe legal and financial repercussions. Standard off-the-shelf RAG pipelines frequently suffer from vector collisions, loss of parent context across fragmented chunks, and generic LLM drift.

> **Problem:** Generic RAG systems split legal contracts into disconnected chunks. When queries ask for settlement targets or specific clauses, vector searches often return partial snippets, leading LLMs to either hallucinate missing numbers or deliver incomplete answers.
>
> **Approach:** Built an enterprise Legal RAG pipeline featuring **Pinecone Serverless Vector Search** (`multilingual-e5-large`), **Hybrid Keyword & Case-ID Reranking**, **Parent Document Retrieval** (loading full multi-section context upon verified match), and **6-Layer Anti-Hallucination Guardrails** powered by Groq-hosted `llama-3.3-70b-versatile` at deterministic `temperature=0.0`.
>
> **Result:** Zero-hallucination legal query answers backed by direct document citations, exact settlement ranges, clause caps, and real-time confidence badges.

---

## ✨ Key Features

- 🛡️ **6-Layer Anti-Hallucination Framework:** Deterministic generation, strict legal prompt boundaries, hybrid case-reference reranking, full parent document loading, citation provenance mapping, and automated confidence scoring.
- 📑 **Parent Document Retrieval:** When an exact internal file match is confirmed, the full multi-section legal document (Facts, Strategy, Settlement Targets, Privileged Notes) is injected into the context window, eliminating multi-chunk factual truncation.
- ⚡ **Ultra-Fast LLM Inference:** Powered by Groq Cloud LPU inference running Meta's `llama-3.3-70b-versatile`, delivering responses in sub-second latency.
- 🌲 **Pinecone Cloud Vector Storage:** Dense 1,024-dimensional semantic embeddings generated via `multilingual-e5-large`.
- 💻 **Modern React + Tailwind Dashboard:** Professional law firm aesthetic with collapsible sources panel, direct relevance score indicators, and verified document badges.
- 🚀 **Full-Stack Production Ready:** FastAPI backend with OpenAPI specs, Docker containerization, and GitHub Actions CI pipeline.

---

## 🏗️ System Architecture

```mermaid
graph TB
    subgraph Ingestion Pipeline
        A[Legal PDF Case Files] --> B[PyMuPDF Text & Metadata Extraction]
        B --> C[Legal Recursive Chunker\nchunk_size=1000, overlap=150]
        C --> D[Pinecone Inference API\nmultilingual-e5-large 1024-dim]
        D --> E[(Pinecone Vector DB\nIndex: lawfirm-rag)]
    end

    subgraph Multi-Stage Retrieval
        F[User Legal Query] --> G[Query Classifier & Identifier Extraction]
        G --> H[Pinecone Dense Vector Search\nTop-K = 5 Chunks]
        H --> I[Hybrid Keyword & Ref-No Reranker]
        I --> J{Exact Case Ref Match?}
        J -- Yes --> K[Parent Document Context Loader\nLoads Complete 5 Sections]
        J -- No --> L[Top-Ranked Chunk Aggregator]
    end

    subgraph Generation & Guardrails
        K --> M[Context Compression & Prompt Builder]
        L --> M
        M --> N[Groq Llama-3.3-70B\nDeterministic Temperature = 0.0]
        N --> O[Citation & Source Matcher]
        O --> P[Confidence Badge Classifier\nHigh / Medium / Low]
        P --> Q[FastAPI Backend / React 19 Frontend]
    end
```

### How the Pipeline Operates
1. **Document Ingestion:** Legal PDFs are processed via PyMuPDF (`fitz`), partitioned using structure-aware chunking, embedded with `multilingual-e5-large`, and indexed into Pinecone.
2. **Hybrid Retrieval:** Dense vector similarity search is augmented with exact keyword and case reference matching (`HC-2024-INT-XXX`).
3. **Parent Document Loading:** Once a verified file is matched, the engine retrieves all 5 sections of the case file to preserve complete factual context.
4. **Deterministic Synthesis:** Llama-3.3-70B synthesizes the final response with strict citations, returning structured answers and source provenance metadata.

---

## 🛠️ Tech Stack

| Component | Technology | Purpose |
|---|---|---|
| **Language** | Python 3.11+ / JavaScript (React 19) | Core backend engine & frontend interface |
| **API Framework** | FastAPI + Uvicorn | High-performance asynchronous REST API |
| **Vector Database** | Pinecone Serverless | Cloud vector search (`lawfirm-rag` index) |
| **Embedding Model** | `multilingual-e5-large` (1,024 dim) | Multilingual legal semantic embeddings |
| **LLM Provider** | Groq Cloud (`llama-3.3-70b-versatile`) | High-throughput sub-second deterministic generation |
| **PDF Processing** | PyMuPDF (`fitz`) | High-fidelity legal document extraction |
| **Frontend UI** | React 19 + Vite + Tailwind CSS | Responsive legal research dashboard |
| **CI/CD & DevOps** | GitHub Actions + Docker + Compose | Automated testing & containerization |

---

## 🚀 Quick Start

### Prerequisites
- Python `3.10+` and Node.js `18+` (for frontend modifications)
- API Keys: [Groq Cloud Console](https://console.groq.com/keys) & [Pinecone Cloud](https://app.pinecone.io)

### 1. Clone & Setup

```bash
# Clone the repository
git clone https://github.com/akashchandradas7/legal-ai-rag-system.git
cd legal-ai-rag-system

# Create and activate virtual environment
python -m venv .venv
source .venv/bin/activate  # On Windows: .venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt
pip install pytest httpx ruff
```

### 2. Configure Environment Variables

```bash
cp .env.example .env
```

Edit `.env` and provide your API keys:
```env
GROQ_API_KEY=gsk_your_groq_api_key_here
PINECONE_API_KEY=pcsk_your_pinecone_api_key_here
PINECONE_INDEX_NAME=lawfirm-rag
```

### 3. Run the Application

```bash
# Start FastAPI backend server
python -m uvicorn app:app --host 0.0.0.0 --port 8000 --reload
```

Visit the dashboard at `http://localhost:8000` (or `http://localhost:5173` if running the Vite dev server).

---

## 🐳 Docker Deployment

```bash
# Build and start container
docker-compose up --build -d

# View logs
docker-compose logs -f
```

---

## 🧪 Testing & Code Quality

```bash
# Run pytest test suite
pytest tests/ -v

# Run linting check with Ruff
ruff check .
```

---

## 📂 Project Structure

```text
legal-ai-rag-system/
├── .github/
│   ├── workflows/
│   │   └── ci.yml               # GitHub Actions CI pipeline
│   └── ISSUE_TEMPLATE/
│       ├── bug_report.md        # Bug report template
│       └── feature_request.md   # Feature request template
├── data/                        # Sample legal case files (synthetic)
├── docs/
│   ├── architecture.md          # In-depth architectural specifications
│   └── api.md                   # REST API documentation
├── frontend/                    # React 19 + Tailwind CSS frontend
│   ├── src/
│   │   ├── App.jsx              # Main dashboard application
│   │   ├── ChatArea.jsx         # Conversation interface
│   │   ├── Sidebar.jsx          # Document explorer sidebar
│   │   └── SourcesPanel.jsx     # Citation & provenance panel
│   └── package.json
├── tests/
│   ├── conftest.py              # Test fixtures
│   ├── test_api.py              # FastAPI endpoint tests
│   └── test_rag.py              # RAG pipeline & retrieval tests
├── app.py                       # FastAPI application gateway
├── rag.py                       # RAG retrieval & anti-hallucination engine
├── ingest.py                    # PDF extraction & Pinecone ingestion
├── generate_100_internal_case_files.py # Synthetic legal case file generator
├── pyproject.toml               # Python project configuration
├── requirements.txt             # Core Python dependencies
├── Dockerfile                   # Docker container specification
├── docker-compose.yml           # Multi-container orchestration
├── Makefile                     # Make automation shortcuts
├── LICENSE                      # MIT License
├── AGENTS.md                    # Operational guide for AI coding assistants
├── CONTRIBUTING.md              # Contribution guidelines
└── README.md                    # Project documentation
```

---

## 🔒 Note on Client Confidentiality

> **Confidentiality Notice:** This repository is a sanitized, generalized architectural demonstration derived from production legal AI systems. All document titles, party names (e.g. *Apex Pharma Ltd*, *Global TechCorp Solutions*), case reference codes (`HC-2024-INT-XXX`), settlement amounts, and factual scenarios are **100% synthetic work products** created exclusively for benchmarking and demonstration purposes.

---

## 📄 License

Distributed under the **MIT License**. See [`LICENSE`](LICENSE) for details.

---

## 👨‍💻 Author & Contact

**Akash Chandra Das**  
*Building AI agents, automation & RAG System | Founder @ GrowthFlow*

- 🎬 **Video Demo:** [Watch on YouTube](https://youtu.be/mNjyTaKX80g)
- 💼 **LinkedIn:** [linkedin.com/in/akash-chandradas](https://www.linkedin.com/in/akash-chandradas/)
- 🐦 **X / Twitter:** [@akashcdas](https://x.com/akashcdas)
- 📧 **Email:** [akashcdasbd@gmail.com](mailto:akashcdasbd@gmail.com)
- 🐙 **GitHub:** [@akashchandradas7](https://github.com/akashchandradas7)
