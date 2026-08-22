# 📡 API Reference — Enterprise Legal AI RAG

The Legal AI RAG backend exposes standard RESTful endpoints powered by FastAPI.

---

## Base URL
- **Local Development:** `http://localhost:8000`
- **Video Walkthrough:** [https://youtu.be/mNjyTaKX80g](https://youtu.be/mNjyTaKX80g)

---

## 1. Chat & Query Endpoint

### `POST /api/chat`
Submits a legal query and receives a grounded answer with citation provenance and source relevance scores.

#### Request Body
```json
{
  "query": "What is Harrison & Cole's recommended settlement range for Apex Pharma Ltd under case file HC-2024-INT-001?"
}
```

#### Response (`200 OK`)
```json
{
  "answer": "Under case file HC-2024-INT-001 for Apex Pharma Ltd, Harrison & Cole recommends a settlement range of $1.2M to $1.8M with an estimated probability of success of 78%. Liquidated damages liability is capped at $2.5 Million under Clause 14.2.",
  "sources": [
    {
      "name": "HC_CaseFile_001_Apex_Pharma_Ltd_Litigation_Strategy_Memo.pdf",
      "score": 98
    }
  ]
}
```

---

## 2. Document Management Endpoints

### `GET /api/documents`
Lists all legal case files currently stored in the repository.

#### Response (`200 OK`)
```json
{
  "documents": [
    {
      "name": "HC_CaseFile_001_Apex_Pharma_Ltd_Litigation_Strategy_Memo.pdf",
      "size": "24.5 KB",
      "mod_time": 1785659887000
    }
  ]
}
```

### `POST /api/upload`
Uploads a new PDF document, chunks its content, generates embeddings, and uploads vectors to Pinecone.

- **Content-Type:** `multipart/form-data`
- **Parameter:** `file` (Binary PDF)

#### Response (`200 OK`)
```json
{
  "message": "HC_CaseFile_101_Custom_Case.pdf uploaded and ingested successfully.",
  "success": true
}
```

---

## 3. Health & Keep-Alive Endpoint

### `GET /api/health`
Lightweight health check endpoint for uptime monitoring and serverless keep-alive cron jobs.

#### Response (`200 OK`)
```json
{
  "status": "ok",
  "service": "LawFirm AI RAG API"
}
```
