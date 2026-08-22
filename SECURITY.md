# 🔒 Security Policy — Enterprise Legal AI RAG System

The **Enterprise Legal AI RAG System** is designed with enterprise-grade data privacy, confidentiality, and anti-hallucination guardrails suitable for law firms and regulatory environments. We take all security vulnerabilities seriously and appreciate responsible disclosure.

---

## 📋 Supported Versions

We provide security updates and patches for the following versions:

| Version | Supported | Release Date | Status |
|---|---|---|---|
| **1.0.x** | :white_check_mark: Supported | August 2026 | Active Security & Maintenance |
| **< 1.0** | :x: Not Supported | — | End of Life |

---

## 🛡️ Reporting a Vulnerability

If you discover a security vulnerability, data leakage issue, or compliance concern within this project, please **do NOT create a public GitHub issue**.

### Reporting Process

1. **Email Us Privately:**  
   Send a detailed vulnerability report to: **[akashcdasbd@gmail.com](mailto:akashcdasbd@gmail.com)** with the subject line:  
   `[SECURITY VULNERABILITY] Legal AI RAG - <Brief Description>`

2. **Information to Include:**
   - Detailed description of the vulnerability.
   - Steps to reproduce the issue (including sample payloads or API requests, if applicable).
   - Potential impact on legal data privacy or system integrity.
   - Any suggested mitigations or patches.

3. **Response Timeline:**
   - **Initial Acknowledgement:** Within **24–48 hours**.
   - **Triage & Assessment:** Within **3–5 business days**.
   - **Fix & Disclosure:** We will coordinate a patched release and acknowledge your contribution (if desired).

---

## ⚖️ Legal AI & Compliance Guardrails

This project enforces strict operational security boundaries:

- **Client Data Sanitization:** All sample case files (`HC-2024-INT-XXX`), entity names, settlement figures, and legal opinions in this repository are **100% synthetic work products**.
- **Zero API Key Leakage:** API credentials (`GROQ_API_KEY`, `PINECONE_API_KEY`) must strictly be supplied via environment variables or secret managers—never committed to source control.
- **Deterministic Inference:** The LLM generation layer enforces `temperature=0.0` to eliminate stochastic randomness and hallucinations in legal advice.
- **Parent Document Context Integrity:** Access control boundaries ensure retrieval results preserve full provenance citations without cross-tenant vector contamination.

---

## 🔐 Best Practices for Production Deployment

1. **Secure Environment Variables:** Always use secret management tools (e.g. AWS Secrets Manager, Vercel Environment Secrets) in production.
2. **Enforce HTTPS/TLS:** Ensure all REST API communication (`/api/chat`, `/api/upload`) runs over TLS 1.3.
3. **API Rate Limiting:** Implement rate limiting on `/api/chat` and `/api/upload` endpoints to prevent denial-of-service (DoS) attacks.
4. **Regular Dependency Audits:** Periodically run `pip audit` and `npm audit` to identify and patch vulnerable dependencies.
