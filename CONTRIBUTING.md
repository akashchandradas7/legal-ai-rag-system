# Contributing to Legal AI RAG System

Thank you for your interest in contributing to the **Enterprise Legal AI RAG System**! We welcome improvements, bug reports, and suggestions from developers and legal tech enthusiasts.

---

## 🚀 How to Contribute

1. **Fork the Repository** on GitHub.
2. **Clone your fork locally**:
   ```bash
   git clone https://github.com/your-username/legal-ai-rag-system.git
   cd legal-ai-rag-system
   ```
3. **Create a Feature Branch**:
   ```bash
   git checkout -b feature/your-feature-name
   ```
4. **Set Up Development Environment**:
   ```bash
   python -m venv .venv
   source .venv/bin/activate  # On Windows: .venv\Scripts\activate
   pip install -r requirements.txt
   pip install pytest ruff httpx
   cp .env.example .env
   ```
5. **Make Changes and Test**:
   ```bash
   pytest tests/ -v
   python -m ruff check .
   ```
6. **Commit with Conventional Commit Messages**:
   - `feat:` for new features (e.g. `feat: add hybrid dense-sparse reranker`)
   - `fix:` for bug fixes (e.g. `fix: resolve bounding box truncation in PDF loader`)
   - `docs:` for documentation updates
   - `test:` for test additions or updates
7. **Push to Your Fork and Open a Pull Request**.

---

## ⚖️ Strict Confidentiality & Data Policy

- **NEVER** commit real client documents, actual litigation files, or confidential law firm data.
- All test fixtures and sample case files must use **100% synthetic/fictitious** names, entities, and amounts.
- Never commit `.env` files or real API keys (`GROQ_API_KEY`, `PINECONE_API_KEY`, etc.).

---

## 📜 Code Style Guidelines

- Python: Follow PEP 8 style guide.
- Type hints on all public function and method signatures.
- Descriptive docstrings explaining inputs, outputs, and anti-hallucination guarantees.
