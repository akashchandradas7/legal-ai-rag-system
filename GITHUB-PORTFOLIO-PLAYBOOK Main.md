# 🚀 AI Project → GitHub Portfolio — Master Deployment Instruction

> **Purpose:** A complete, step-by-step instruction file for AI coding agents (Claude Code, OpenAI Codex, Google Antigravity, Cursor, Gemini CLI, etc.). Paste this file into any AI harness alongside an existing project, and the agent will restructure, sanitize, document, and deploy that project to GitHub as a professional, portfolio-ready repository — safe to link from Upwork, Fiverr, and LinkedIn.
>
> **Scope:** One project, one run. Repeat this whole process separately for each project (Hermes, RAG system, email automation agent, etc.) — never batch multiple projects into one pass, since each has different sensitive data to handle.

---

## 📋 TABLE OF CONTENTS

0. [Ground Rules](#0-ground-rules)
1. [Pre-Deployment Checklist](#1-pre-deployment-checklist)
2. [Discovery — Understand the Project](#2-discovery--understand-the-project)
3. [Sanitization Gate — Client & Sensitive Data](#3-sanitization-gate--client--sensitive-data-mandatory)
4. [Project File Structure Templates](#4-project-file-structure-templates)
5. [Create README.md](#5-create-readmemd)
6. [Create Supporting Files](#6-create-supporting-files)
7. [AGENTS.md — Instructions for Future AI Agents](#7-agentsmd--instructions-for-future-ai-agents)
8. [GitHub Deployment via Terminal](#8-github-deployment-via-terminal)
9. [Post-Deployment Polish](#9-post-deployment-polish)
10. [Final Quality Checklist](#10-final-quality-checklist)

---

## 0. GROUND RULES

These apply throughout — not just in one section:

1. **One project, one run.** Don't mix multiple projects in a single pass.
2. **Never publish client-identifying information.** This is a hard rule, not a style preference — legal and reputational risk. If unsure whether something is safe to publish, stop and ask rather than guess. Full rules in Section 3.
3. **Confirm repo visibility before creating it.** Do not default to `--public` silently. Client-derived projects should be confirmed with the user before going public, even if the code is fully sanitized — some clients' contracts restrict even sanitized derivatives.
4. **Don't alter core application logic.** Allowed changes: sanitizing sensitive data (replacing with placeholders), adding documentation/structure, creating supporting files (`.env.example`, `Dockerfile`, CI configs, etc.). Never change what the code actually does.
5. **No fabricated metrics, ever.** If a performance number, accuracy score, or benchmark isn't verified from actual test/eval output, do not put a specific number in the README — not even as a "placeholder to replace later." A fabricated-looking real number reads as a real claim to anyone viewing the repo, including clients checking it before hiring. Use qualitative language instead ("optimized for sub-second retrieval on typical document sets") until real numbers exist, or omit the section entirely.
6. **Every big step gets a visible summary.** After discovery, after sanitization, after structuring, after push — a short status update so the user can follow along and catch problems early.

---

## 1. PRE-DEPLOYMENT CHECKLIST

Before touching the project, verify:

```text
□ Source code files exist and are functional
□ Git is installed: run `git --version`
□ GitHub CLI is installed: run `gh --version`
□ GitHub CLI is authenticated: run `gh auth status`
□ Target repo visibility (public/private) confirmed with the user
```

### If GitHub CLI is not installed

```bash
# Windows (winget)
winget install GitHub.cli

# macOS (Homebrew)
brew install gh

# Linux (apt)
sudo apt install gh
```

### Authenticate GitHub CLI

```bash
# Option 1: login with a token via stdin
echo "ghp_your_personal_access_token" | gh auth login --with-token

# Option 2: environment variable
export GH_TOKEN="ghp_your_personal_access_token"   # Linux/macOS
# $env:GH_TOKEN = "ghp_your_personal_access_token"  # Windows PowerShell

gh auth status
```

> **Token scopes required:** `repo`, `workflow`, `read:org` — generate at https://github.com/settings/tokens
>
> **Never paste a raw token into a file that gets committed.** Pass it via environment variable or `gh auth login` interactively. If a token is ever pasted into a chat or file by accident, treat it as compromised and rotate it immediately at the link above.

---

## 2. DISCOVERY — UNDERSTAND THE PROJECT

Before restructuring anything, explore and build context:

- [ ] List the root directory and get a sense of the existing layout.
- [ ] Find the entry point (`main.py`, `index.js`, `app.py`, `agent.py`, etc.).
- [ ] Identify the tech stack from actual imports and dependency files (`requirements.txt`, `package.json`, `pyproject.toml`) — do not assume a stack; read it from the code.
- [ ] Identify project type: `email-automation`, `rag-system`, `chatbot`, `ai-saas`, `ai-agent`, or other — this determines which structure template in Section 4 applies.
- [ ] Check for existing `.env`, config files, or anything secret-like.
- [ ] Check for existing README/docs — use as raw material, but rewrite to the standard in Section 5 rather than copying as-is.
- [ ] State in one line what problem this project solves and for whom — this becomes the README's opening hook, and it must be something you can point to in the actual code, not an assumption.

If the project's core purpose can't be stated confidently after exploring, ask the user one clarifying question rather than guessing.

---

## 3. SANITIZATION GATE — CLIENT & SENSITIVE DATA (MANDATORY)

**This section runs before Section 4.** Structuring a repo around unsanitized client data just organizes the leak. Sanitize first, then structure.

Most of these projects are derived from real client work (e.g., a RAG system built for a US law firm). Before any file is written or any commit is made, the agent must complete this gate.

### 3.1 What must be removed or replaced

| Category | Examples | Action |
|---|---|---|
| Client identity | Company/firm name, domain, logo, branding | Replace with a generic reference — e.g. "a US-based law firm client" |
| Real data | Client documents, case files, emails, DB dumps, real Q&A samples | Remove. Replace with fully synthetic/dummy sample data, clearly labeled as synthetic |
| Credentials/secrets | API keys, DB connection strings, webhook URLs, bearer tokens, real `.env` values | Remove entirely; only key names + placeholders survive in `.env.example` |
| Internal infra details | Client server hostnames, internal IPs, client-specific DB schema, deployment URLs | Remove or replace with a generic placeholder |
| PII | Names, emails, phone numbers of client staff/customers in any log or sample | Remove completely, no exceptions |
| Business info | Pricing, margins, specific performance numbers that may be contractually confidential | Remove, or keep only generic/aggregate figures the user has explicitly confirmed as shareable |

### 3.2 How to do it

1. **File edits alone aren't enough — check Git history.** If the project already has a `.git` folder, old commits may contain secrets or client data that current files don't show.
   - **Default and safest approach:** start a fresh, clean history. Remove the existing `.git` folder, run `git init`, and create a single clean initial commit from already-sanitized code.
   - If preserving history matters, scan it first (`git log -p | grep -i` for known client names, key patterns) and use `git filter-repo` to strip anything found before pushing. Default to fresh history — it's simpler and safer.
2. Grep every file for known client identifiers, email domains, and common key prefixes (`sk-`, `AIza`, `xox[bp]-`, etc.).
3. Confirm `.gitignore` covers: `.env`, `.env.*` (except `.env.example`), `*.key`, `*.pem`, `credentials.json`-style names, and any local data dumps.
4. If a file has client-specific business logic hardcoded so deeply that sanitizing it would break its meaning, **generalize** the logic — replace the specific rule with an example/placeholder rule, and note in the README that this is a generalized version of production logic.
5. Do a final read-through of sanitized files specifically looking for anything missed — don't rely on a single grep pass.

### 3.3 Hard gate before writing any commit

- [ ] No `.env`, key, or credential file is staged
- [ ] Grep scan found no known client identifier/keyword
- [ ] `.gitignore` is correctly configured
- [ ] No fabricated/placeholder metrics were written into README (see Ground Rule 5)

If uncertain about any item — stop and ask the user. Do not push on a guess.

---

## 4. PROJECT FILE STRUCTURE TEMPLATES

Pick the template matching the project type identified in Discovery. Reorganize existing files into this structure and create what's missing — don't force-rename working code just to match the template exactly; adapt the template to reality, not the reverse.

### 4A. Email Automation / AI Agent

```text
{{PROJECT_NAME}}/
├── .github/
│   ├── workflows/
│   │   ├── ci.yml
│   │   └── docker-publish.yml
│   └── ISSUE_TEMPLATE/
│       ├── bug_report.md
│       └── feature_request.md
├── src/
│   ├── agents/
│   │   ├── __init__.py
│   │   ├── email_classifier.py
│   │   ├── reply_drafter.py
│   │   └── triage_agent.py
│   ├── tools/
│   │   ├── __init__.py
│   │   ├── email_reader.py
│   │   ├── email_sender.py
│   │   └── calendar_tool.py
│   ├── prompts/
│   │   ├── classifier_prompt.txt
│   │   └── drafter_prompt.txt
│   ├── config/
│   │   ├── __init__.py
│   │   └── settings.py
│   ├── utils/
│   │   ├── __init__.py
│   │   └── logger.py
│   └── main.py
├── tests/
│   ├── __init__.py
│   ├── test_classifier.py
│   ├── test_drafter.py
│   └── conftest.py
├── docs/
│   ├── architecture.md
│   └── api.md
├── screenshots/
│   └── .gitkeep
├── .env.example
├── .gitignore
├── .dockerignore
├── Dockerfile
├── docker-compose.yml
├── Makefile
├── pyproject.toml
├── LICENSE
├── AGENTS.md
├── CONTRIBUTING.md
└── README.md
```

### 4B. RAG System (Law Firm, Healthcare, Enterprise)

```text
{{PROJECT_NAME}}/
├── .github/
│   ├── workflows/
│   │   ├── ci.yml
│   │   └── docker-publish.yml
│   └── ISSUE_TEMPLATE/
│       ├── bug_report.md
│       └── feature_request.md
├── src/
│   ├── ingestion/
│   │   ├── __init__.py
│   │   ├── document_loader.py
│   │   ├── chunker.py
│   │   └── preprocessor.py
│   ├── embeddings/
│   │   ├── __init__.py
│   │   └── embedding_service.py
│   ├── vector_store/
│   │   ├── __init__.py
│   │   ├── store.py
│   │   └── index_manager.py
│   ├── retrieval/
│   │   ├── __init__.py
│   │   ├── retriever.py
│   │   ├── reranker.py
│   │   └── query_router.py
│   ├── generation/
│   │   ├── __init__.py
│   │   ├── generator.py
│   │   └── prompt_templates.py
│   ├── api/
│   │   ├── __init__.py
│   │   ├── routes.py
│   │   └── schemas.py
│   ├── config/
│   │   ├── __init__.py
│   │   └── settings.py
│   ├── utils/
│   │   ├── __init__.py
│   │   └── logger.py
│   └── main.py
├── evaluation/
│   ├── eval_dataset.json       # ⚠️ must be fully synthetic — see Section 3
│   ├── run_eval.py
│   └── results/
│       └── .gitkeep
├── configs/
│   ├── chunking_config.yaml
│   ├── retrieval_config.yaml
│   └── model_config.yaml
├── tests/
│   ├── __init__.py
│   ├── test_ingestion.py
│   ├── test_retrieval.py
│   ├── test_generation.py
│   └── conftest.py
├── docs/
│   ├── architecture.md
│   └── api.md
├── screenshots/
│   └── .gitkeep
├── .env.example
├── .gitignore
├── .dockerignore
├── Dockerfile
├── docker-compose.yml
├── Makefile
├── pyproject.toml
├── LICENSE
├── AGENTS.md
├── CONTRIBUTING.md
└── README.md
```

### 4C. Chatbot / Conversational AI

```text
{{PROJECT_NAME}}/
├── .github/
│   ├── workflows/
│   │   ├── ci.yml
│   │   └── docker-publish.yml
│   └── ISSUE_TEMPLATE/
│       ├── bug_report.md
│       └── feature_request.md
├── src/
│   ├── bot/
│   │   ├── __init__.py
│   │   ├── conversation_manager.py
│   │   ├── intent_handler.py
│   │   └── response_generator.py
│   ├── integrations/
│   │   ├── __init__.py
│   │   ├── slack_bot.py
│   │   ├── discord_bot.py
│   │   ├── whatsapp_bot.py
│   │   └── web_widget.py
│   ├── knowledge_base/
│   │   ├── __init__.py
│   │   ├── kb_manager.py
│   │   └── search.py
│   ├── memory/
│   │   ├── __init__.py
│   │   ├── short_term.py
│   │   └── long_term.py
│   ├── api/
│   │   ├── __init__.py
│   │   ├── routes.py
│   │   └── schemas.py
│   ├── config/
│   │   ├── __init__.py
│   │   └── settings.py
│   ├── utils/
│   │   ├── __init__.py
│   │   └── logger.py
│   └── main.py
├── frontend/                   # optional — chat UI
│   ├── index.html
│   ├── styles.css
│   └── chat.js
├── tests/
│   ├── __init__.py
│   ├── test_conversation.py
│   ├── test_integrations.py
│   └── conftest.py
├── docs/
│   ├── architecture.md
│   └── api.md
├── screenshots/
│   └── .gitkeep
├── .env.example
├── .gitignore
├── .dockerignore
├── Dockerfile
├── docker-compose.yml
├── Makefile
├── pyproject.toml
├── LICENSE
├── AGENTS.md
├── CONTRIBUTING.md
└── README.md
```

### 4D. Full-Stack AI SaaS (Next.js + Python backend)

```text
{{PROJECT_NAME}}/
├── .github/
│   ├── workflows/
│   │   ├── ci-frontend.yml
│   │   ├── ci-backend.yml
│   │   └── docker-publish.yml
│   └── ISSUE_TEMPLATE/
│       ├── bug_report.md
│       └── feature_request.md
├── frontend/
│   ├── src/
│   │   ├── app/
│   │   │   ├── layout.tsx
│   │   │   ├── page.tsx
│   │   │   └── api/
│   │   ├── components/
│   │   │   ├── ui/
│   │   │   └── features/
│   │   ├── hooks/
│   │   ├── lib/
│   │   └── styles/
│   ├── public/
│   │   └── images/
│   ├── package.json
│   ├── tsconfig.json
│   ├── tailwind.config.ts
│   └── next.config.js
├── backend/
│   ├── src/
│   │   ├── api/
│   │   │   ├── __init__.py
│   │   │   ├── routes.py
│   │   │   └── schemas.py
│   │   ├── services/
│   │   │   ├── __init__.py
│   │   │   ├── ai_service.py
│   │   │   └── data_service.py
│   │   ├── models/
│   │   │   ├── __init__.py
│   │   │   └── db_models.py
│   │   ├── config/
│   │   │   └── settings.py
│   │   └── main.py
│   ├── tests/
│   │   └── test_api.py
│   ├── pyproject.toml
│   └── Dockerfile
├── docs/
│   ├── architecture.md
│   └── api.md
├── screenshots/
│   └── .gitkeep
├── .env.example
├── .gitignore
├── .dockerignore
├── docker-compose.yml
├── Makefile
├── LICENSE
├── AGENTS.md
├── CONTRIBUTING.md
└── README.md
```

**Structure rules:**
- `README.md` and `AGENTS.md` both live at the repo root — different audiences, different content (Sections 5 and 7).
- Skip folders not relevant to the specific project. Not every project needs `frontend/`, `evaluation/`, or Redis in `docker-compose.yml`.
- For a monorepo or multi-agent system, sub-modules can have their own small README, but the root README stays the primary entry point.

---

## 5. CREATE README.md

The README is the single biggest factor in how a prospect judges this repo in the first 30 seconds. It must be accurate, scannable, and honest — polished doesn't mean embellished.

```markdown
<!-- PROJECT SHIELDS — only badges that reflect something real -->
<div align="center">

![Build Status](https://img.shields.io/github/actions/workflow/status/{{GITHUB_USERNAME}}/{{PROJECT_NAME}}/ci.yml?branch=main&style=flat&logo=github)
![Python Version](https://img.shields.io/badge/python-{{PYTHON_VERSION}}-blue?style=flat&logo=python&logoColor=white)
![License](https://img.shields.io/badge/license-{{LICENSE_TYPE}}-green?style=flat)

</div>

<!-- Keep to 3–4 functional badges. Skip stars/forks/last-commit badges on a
     freshly-created repo — they read as empty vanity badges with no history yet. -->

<div align="center">
  <h1>{{PROJECT_TITLE}}</h1>
  <p><strong>{{PROJECT_DESCRIPTION}}</strong></p>
</div>

---

## Why This Project?

<!-- 2–3 sentences on the business problem. Every claim here must be traceable
     to the actual code or to something the user has explicitly confirmed —
     never invent a business outcome. -->

> **Problem:** [the real business pain point]
>
> **Approach:** [how this system solves it — actual architecture, not marketing]
>
> **Result:** [what was verifiably achieved — omit this line entirely if nothing is verified yet]

---

## Features

<!-- 4–6 bullets. Real capabilities only — no feature that isn't in the code. -->

- **[Feature 1]** — brief description
- **[Feature 2]** — brief description
- **[Feature 3]** — brief description
- **[Feature 4]** — brief description

---

## Demo

<!-- See Section 5A for the full demo/screenshot policy for client-derived projects. -->

If a sanitized demo (screenshot/GIF using synthetic data) exists, embed it here.
Otherwise, use the architecture diagram below as the primary visual — that's a
complete README, not a placeholder one.

---

## Architecture

<!-- Generate a Mermaid diagram reflecting the ACTUAL data flow in the code —
     read the source before drawing this, don't use a generic template flow. -->

```mermaid
graph TB
    A[Input Source] --> B[Processing Layer]
    B --> C{Decision / Routing}
    C -->|Path 1| D[Action 1]
    C -->|Path 2| E[Action 2]
    D --> F[Output]
    E --> F
```

### How It Works

1. **[Step 1]** — one to two sentences, grounded in the real pipeline
2. **[Step 2]** — ...
3. **[Step 3]** — ...

---

## Tech Stack

<!-- Table built from actual imports and dependency files — not assumed. -->

| Category | Technology |
|----------|-----------|
| Language | Python {{PYTHON_VERSION}} |
| AI/ML Framework | [read from actual imports] |
| Backend | [read from actual imports] |
| Vector Store / DB | [read from actual imports] |

---

## Quick Start

### Prerequisites

- [Runtime]{{PYTHON_VERSION}}+ or Node {{NODE_VERSION}}+
- API keys for: [list only the services actually used]

### Installation

```bash
git clone https://github.com/{{GITHUB_USERNAME}}/{{PROJECT_NAME}}.git
cd {{PROJECT_NAME}}
python -m venv .venv && source .venv/bin/activate
pip install -e .
cp .env.example .env    # fill in your own keys
python -m src.main
```

### Docker

```bash
docker-compose up --build
```

### Using Make

```bash
make setup   # install deps + create .env
make run     # start the app
make test    # run tests
make lint    # run linter
```

---

## Project Structure

<!-- Reflect the actual final structure — generate from the real tree, not
     copy-pasted from the template above. -->

```text
{{PROJECT_NAME}}/
├── src/            # core application code
├── tests/          # test suite
├── docs/           # architecture and API docs
├── .github/        # CI/CD workflows
├── Dockerfile
└── README.md
```

---

## Testing

```bash
pytest
pytest --cov=src --cov-report=html
```

---

## Configuration

<!-- List only variables that actually exist in .env.example. -->

| Variable | Required | Description |
|----------|----------|-------------|
| `OPENAI_API_KEY` | ✅ | LLM provider key |
| `LOG_LEVEL` | ❌ | Logging verbosity (default: INFO) |

---

## Note on Client Confidentiality

<!-- Required for any client-derived project. -->

> This is a sanitized, generalized version of a project originally built for a client. All client-identifying data, credentials, and proprietary business logic have been removed or replaced with synthetic examples.

---

## Contributing

See [CONTRIBUTING.md](CONTRIBUTING.md).

---

## License

Licensed under {{LICENSE_TYPE}} — see [LICENSE](LICENSE).

---

## Author

**[Your Name]**
- Portfolio: [your-portfolio.com](https://your-portfolio.com)
- LinkedIn: [linkedin.com/in/your-profile](https://linkedin.com/in/your-profile)
- Upwork: [your Upwork profile]
```

### 5A. Demo / Screenshot Policy (client-derived projects)

Real client UI/data is off-limits. In order of preference:

1. **Sanitized demo** — a short GIF (under 5MB) or 2–3 screenshots of the sanitized version run locally, using fully synthetic data. Only use this if you're certain zero real client names/data appear.
2. **Architecture diagram** — the Mermaid diagram above, used as the primary visual. This is zero-risk and often communicates more to a technical reviewer than a UI screenshot would.
3. **Never:** any screenshot of a real client dashboard, real data, or anything showing the client's name/logo/domain.

The agent decides per-project whether a sanitized screenshot is safely achievable. If not, the architecture diagram alone is a complete answer — not a gap to apologize for.

### 5B. What NOT to put in the README

- Detailed build/test commands and coding conventions meant for an agent — those belong in `AGENTS.md` (Section 7).
- Any specific metric, percentage, or benchmark number that hasn't been verified from actual output (Ground Rule 5). Qualitative descriptions are fine; invented numbers are not.
- Marketing superlatives without evidence ("revolutionary," "10x faster") — write in plain technical language instead.

---

## 6. CREATE SUPPORTING FILES

Adapt content to the actual `{{TECH_STACK}}` — remove services/sections that don't apply rather than leaving unused boilerplate.

### 6A. `.gitignore`

```text
# ===== Python =====
__pycache__/
*.py[cod]
*.so
.Python
build/
dist/
*.egg-info/
.venv/
venv/

# ===== Node.js =====
node_modules/
.next/
out/
*.tsbuildinfo

# ===== Environment =====
.env
.env.local
.env.*.local

# ===== IDE =====
.vscode/
.idea/
.DS_Store
Thumbs.db

# ===== AI/ML =====
*.safetensors
*.ckpt
*.pkl
*.pt
*.pth
models/
datasets/
data/
wandb/

# ===== Testing =====
htmlcov/
.coverage
.pytest_cache/

# ===== Logs & secrets =====
*.log
logs/
credentials.json
*.key
*.pem
```

### 6B. `.env.example`

```bash
# ============================================================
# {{PROJECT_TITLE}} — Environment Variables
# Copy this file to .env and fill in your own values:
#   cp .env.example .env
# ============================================================

# ----- LLM Provider -----
OPENAI_API_KEY=sk-your-openai-api-key-here
# ANTHROPIC_API_KEY=sk-ant-your-key-here

# ----- Vector Database (if used) -----
# PINECONE_API_KEY=your-pinecone-api-key-here
# QDRANT_URL=http://localhost:6333

# ----- Database (if used) -----
DATABASE_URL=postgresql://user:password@localhost:5432/dbname

# ----- Application -----
APP_ENV=development
APP_PORT=8000
LOG_LEVEL=INFO
```

> **Agent note:** customize this based on actual imports and API calls found in the source — remove unused variables, and triple-check no real value from the original `.env` leaked in here (see Section 3).

### 6C. `Dockerfile`

```dockerfile
FROM python:{{PYTHON_VERSION}}-slim AS builder
WORKDIR /app
RUN apt-get update && apt-get install -y --no-install-recommends build-essential curl \
    && rm -rf /var/lib/apt/lists/*
COPY pyproject.toml ./
RUN pip install --no-cache-dir --upgrade pip && pip install --no-cache-dir .

FROM python:{{PYTHON_VERSION}}-slim AS runtime
WORKDIR /app
COPY --from=builder /usr/local/lib/python{{PYTHON_VERSION}}/site-packages /usr/local/lib/python{{PYTHON_VERSION}}/site-packages
COPY --from=builder /usr/local/bin /usr/local/bin
COPY src/ ./src/
RUN useradd --create-home appuser
USER appuser
EXPOSE 8000
HEALTHCHECK --interval=30s --timeout=10s --start-period=5s --retries=3 \
    CMD curl -f http://localhost:8000/health || exit 1
CMD ["python", "-m", "src.main"]
```

### 6D. `docker-compose.yml`

```yaml
version: '3.9'

services:
  app:
    build: .
    container_name: {{PROJECT_NAME}}
    ports:
      - "${APP_PORT:-8000}:8000"
    env_file:
      - .env
    restart: unless-stopped

# Add db/redis/vector-store services only if the project actually uses them.
# An unused service in docker-compose.yml signals the repo wasn't reviewed
# before publishing — remove anything not in the dependency list.
```

### 6E. `Makefile`

```makefile
.PHONY: help setup run test lint format docker clean

help: ## Show this help message
	@grep -E '^[a-zA-Z_-]+:.*?## .*$$' $(MAKEFILE_LIST) | sort | \
		awk 'BEGIN {FS = ":.*?## "}; {printf "\033[36m%-20s\033[0m %s\n", $$1, $$2}'

setup: ## Install dependencies and setup environment
	python -m venv .venv
	. .venv/bin/activate && pip install -e ".[dev]"
	@[ -f .env ] || cp .env.example .env

run: ## Start the application
	python -m src.main

test: ## Run tests with pytest
	pytest tests/ -v --tb=short

lint: ## Run linting
	ruff check src/ tests/
	ruff format --check src/ tests/

format: ## Auto-format code
	ruff format src/ tests/
	ruff check --fix src/ tests/

clean: ## Remove build artifacts and caches
	find . -type d -name __pycache__ -exec rm -rf {} +
	rm -rf .coverage .ruff_cache dist build *.egg-info
```

### 6F. `pyproject.toml`

```toml
[build-system]
requires = ["setuptools>=68.0", "wheel"]
build-backend = "setuptools.build_meta"

[project]
name = "{{PROJECT_NAME}}"
version = "1.0.0"
description = "{{PROJECT_DESCRIPTION}}"
readme = "README.md"
license = {text = "{{LICENSE_TYPE}}"}
requires-python = ">={{PYTHON_VERSION}}"

dependencies = [
    # Agent note: read actual imports in src/ and list real dependencies —
    # do not paste a generic dependency list without verifying against the code.
]

[project.optional-dependencies]
dev = ["pytest>=8.0.0", "pytest-cov>=5.0.0", "ruff>=0.5.0"]

[tool.ruff]
target-version = "py311"
line-length = 120

[tool.pytest.ini_options]
testpaths = ["tests"]
```

### 6G. `LICENSE` (MIT default)

```text
MIT License

Copyright (c) {{YEAR}} {{AUTHOR_NAME}}

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, subject to the following conditions:

The above copyright notice and this permission notice shall be included in
all copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT.
```

> Confirm with the user before assuming MIT — some client contracts restrict how derivative/portfolio code may be licensed, even after sanitization.

### 6H. `CONTRIBUTING.md`

```markdown
# Contributing to {{PROJECT_TITLE}}

1. Fork the repository
2. Create a feature branch: `git checkout -b feature/your-feature-name`
3. Set up: `make setup`
4. Make changes, add tests, run `make test` and `make lint`
5. Commit with conventional commit messages (`feat:`, `fix:`, `docs:`, `test:`, `refactor:`)
6. Push and open a Pull Request

## Code Standards
- PEP 8, enforced by Ruff
- Type hints on all function signatures
- Docstrings on public functions/classes
```

### 6I. `.github/workflows/ci.yml`

```yaml
name: CI

on:
  push:
    branches: [main]
  pull_request:
    branches: [main]

permissions:
  contents: read

jobs:
  lint-and-test:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - uses: actions/setup-python@v5
        with:
          python-version: "{{PYTHON_VERSION}}"
      - name: Install dependencies
        run: |
          python -m pip install --upgrade pip
          pip install -e ".[dev]"
      - name: Lint
        run: |
          ruff check src/ tests/
          ruff format --check src/ tests/
      - name: Test
        run: pytest tests/ --cov=src -v
        env:
          OPENAI_API_KEY: ${{ secrets.OPENAI_API_KEY }}
```

> Only add a secret to this workflow if it's actually used by the tests. An unused secret reference is a sign the CI file was copied without review.

### 6J. `.github/ISSUE_TEMPLATE/bug_report.md` and `feature_request.md`

Standard GitHub issue templates — bug report (steps to reproduce, expected behavior, environment) and feature request (problem statement, proposed solution, alternatives considered). Keep these short; skip if the repo isn't accepting external contributions.

---

## 7. AGENTS.md — INSTRUCTIONS FOR FUTURE AI AGENTS

README is for humans. `AGENTS.md` is for the next AI agent (human or automated) that opens this repo to extend it — natively read by Claude Code, Codex, Cursor, and most 2026-era harnesses.

**Include:**
- Exact setup/build/run/test commands
- Architectural conventions (e.g. "new LangGraph nodes go in `nodes/`, update the state schema")
- Data/security boundaries — explicitly repeat: never hardcode client data or credentials in this repo
- Project-specific conventions not obvious from the code alone

**Exclude:** README content, marketing copy, one-off task instructions.

Create a `CLAUDE.md` symlink pointing to `AGENTS.md` (`ln -s AGENTS.md CLAUDE.md`) so both conventions resolve to one source file.

---

## 8. GITHUB DEPLOYMENT VIA TERMINAL

### Step 1: Verify authentication

```bash
gh auth status
```

### Step 2: Initialize a fresh Git repository

```bash
cd {{PROJECT_NAME}}
rm -rf .git          # start clean — see Section 3.2 on why
git init -b main
```

### Step 3: Stage and commit

```bash
git add .
git commit -m "feat: initial project setup with professional structure

- Add core application source code
- Add README with architecture diagram
- Add Docker and docker-compose configuration
- Add CI/CD workflows
- Add tests, AGENTS.md, and contributing guidelines"
```

### Step 4: Create the GitHub repository — visibility confirmed, not assumed

```bash
# Confirm visibility with the user before running this.
gh repo create {{PROJECT_NAME}} \
    --public \
    --description "{{PROJECT_DESCRIPTION}}" \
    --source=. \
    --push

# For client-derived projects where visibility hasn't been explicitly
# confirmed as public, use --private instead and ask before flipping it.
```

### Step 5: Add topics

```bash
gh repo edit --add-topic "ai" --add-topic "python" --add-topic "automation"
# Add project-type-specific topics, e.g.:
# --add-topic "rag" --add-topic "retrieval-augmented-generation"   (RAG projects)
# --add-topic "email-automation" --add-topic "ai-agent"            (email agents)
```

### Step 6: Set repository secrets for CI (only if actually used)

```bash
echo "$OPENAI_API_KEY" | gh secret set OPENAI_API_KEY
```

### Step 7: Create the initial release

```bash
gh release create v1.0.0 --title "v1.0.0 — Initial Release" --generate-notes
```

### Step 8: Verify

```bash
gh repo view --web
gh run list --limit 3
```

---

## 9. POST-DEPLOYMENT POLISH

- **Verify all files landed:** `gh api repos/{{GITHUB_USERNAME}}/{{PROJECT_NAME}}/git/trees/main?recursive=1 --jq '.tree[].path'`
- **Check CI status:** `gh run list --limit 1` — if failed, `gh run view --log`
- **Update README links** with the real repo URL once known.
- **Social preview image** (manual step) — tell the user: Settings → Social preview → upload a 1280×640 image with project name, key tech, and a one-line tagline.

---

## 10. FINAL QUALITY CHECKLIST

### Sanitization (run before everything else — Section 3)
- [ ] No real client name/logo/domain anywhere in files or commit messages
- [ ] No real API key/credential/token anywhere, including git history
- [ ] `.gitignore` correctly configured
- [ ] `.env.example` has placeholders only
- [ ] No fabricated metrics or benchmark numbers in the README

### Files & structure
- [ ] Source code organized under the correct template from Section 4
- [ ] `README.md` complete, no unfilled `{{VARIABLES}}` remaining
- [ ] `AGENTS.md` (+ `CLAUDE.md` symlink) present
- [ ] `.env.example`, `.gitignore`, `Dockerfile`, `LICENSE`, `CONTRIBUTING.md` present
- [ ] `tests/` has at least one real test
- [ ] `docs/architecture.md` present

### README quality
- [ ] Badges reflect real, existing things (no empty star/fork badges on a brand-new repo)
- [ ] Architecture diagram matches the actual code flow, not a generic template
- [ ] Install instructions verified to actually work, not assumed
- [ ] Client confidentiality note present (if client-derived)
- [ ] Author/contact section present

### GitHub
- [ ] Repo visibility confirmed with the user (not defaulted to public)
- [ ] Description and topics set
- [ ] CI workflow runs without errors, or errors are documented
- [ ] Initial release created

---

> **Repeat for each project.** Run the full sequence — Discovery → Sanitize → Structure → README → AGENTS.md → Deploy — separately per project. Never reuse one project's sanitization findings for another; each client's sensitive data is different.
