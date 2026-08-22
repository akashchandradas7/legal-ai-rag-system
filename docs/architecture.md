# 🏛️ Architecture & System Design — Enterprise Legal AI RAG

## 1. High-Level Architecture Overview

The **Enterprise Legal AI RAG System** is engineered specifically for legal professionals, compliance auditors, and litigation teams. Unlike generic RAG implementations, this system incorporates multi-stage retrieval, hybrid reranking, parent document context loading, and 6 specialized anti-hallucination guardrails.

```mermaid
graph TD
    subgraph Data Ingestion Pipeline
        A[Legal PDF Case Files] --> B[PyMuPDF Text & Metadata Extraction]
        B --> C[Legal Recursive Chunker\nchunk_size=1000, overlap=150]
        C --> D[Pinecone Inference API\nmultilingual-e5-large 1024-dim]
        D --> E[(Pinecone Vector DB\nIndex: lawfirm-rag)]
    end

    subgraph Query & Multi-Stage Retrieval
        F[User Query / Case Question] --> G[Query Classifier & Identifier Extraction]
        G --> H[Dense Vector Search\nTop-K = 5 Chunks]
        H --> I[Hybrid Keyword & Ref-No Reranker]
        I --> J{Exact Case Ref / File Match?}
        J -- Yes --> K[Parent Document Loader\nFull Multi-Section Context]
        J -- No --> L[Top-Ranked Chunk Aggregator]
    end

    subgraph Generation & Anti-Hallucination Guardrails
        K --> M[Context Compression & Formatting]
        L --> M
        M --> N[Groq Llama-3.3-70B Versatile\nTemperature = 0.0]
        N --> O[Citation & Source Verification Engine]
        O --> P[Confidence Badge Classifier\nHigh / Medium / Low]
        P --> Q[FastAPI JSON & React Frontend UI]
    end
```

---

## 2. The 6-Layer Anti-Hallucination Framework

Legal research carries zero tolerance for fabricated legal citations, altered damages caps, or non-existent settlement ranges. The system enforces six distinct guardrail layers:

| Layer | Component | Mechanism |
|---|---|---|
| **Layer 1: Deterministic Temperature** | `temperature=0.0` | Eliminates stochastic randomness; enforces deterministic text completion. |
| **Layer 2: Grounded System Prompt** | Strict Legal Boundary Prompt | Instructs LLM to answer *exclusively* using verified context. If information is missing, explicitly states: *"তথ্যটি ডকুমেন্টে নেই"*. |
| **Layer 3: Hybrid Keyword Reranker** | Exact Reference Matching | Matches client names and case reference codes (`HC-2024-INT-XXX`) to eliminate vector collision across similarly phrased legal memos. |
| **Layer 4: Parent Document Retrieval** | Full Context Loader | Retrieves complete multi-section legal files (Facts, Strategy, Settlement Ranges, Privileged Notes) when a verified source is identified, preventing single-chunk truncation. |
| **Layer 5: Citation & Source Matcher** | Source Provenance Mapping | Returns verified source filenames with cosine similarity relevance scores. |
| **Layer 6: Confidence Scoring** | Direct Match Classifier | Displays visual trust badges: 🟢 High Confidence (Direct Source Match), 🟡 Medium Confidence, 🔴 Low / Insufficient Context. |

---

## 3. Storage & Embedding Specifications

- **Embedding Model:** `multilingual-e5-large` (Pinecone Inference API)
- **Vector Dimensions:** 1,024
- **Similarity Metric:** Cosine Similarity
- **Index Engine:** Pinecone Serverless Cloud Vector Database (`lawfirm-rag`)
- **LLM Engine:** Groq Cloud `llama-3.3-70b-versatile` (Sub-second token streaming)
- **Backend Framework:** FastAPI / Python 3.11+
- **Frontend Dashboard:** React 19 + Vite + Tailwind CSS + Lucide Icons
