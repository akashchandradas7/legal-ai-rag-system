.PHONY: help setup run test lint format clean docker-build docker-run

help: ## Show available commands
	@echo "Enterprise Legal AI RAG System - Make Commands"
	@echo "  make setup        Install Python dependencies and setup environment"
	@echo "  make run          Start FastAPI backend server (port 8000)"
	@echo "  make test         Run test suite with pytest"
	@echo "  make lint         Check code formatting with ruff"
	@echo "  make format       Auto-format code with ruff"
	@echo "  make docker-build Build Docker container image"
	@echo "  make docker-run   Run Docker container"
	@echo "  make clean        Remove temporary cache files"

setup: ## Install dependencies
	pip install -r requirements.txt
	pip install pytest httpx

run: ## Run backend server
	python -m uvicorn app:app --host 0.0.0.0 --port 8000 --reload

test: ## Run test suite
	pytest tests/ -v

lint: ## Lint codebase
	python -m ruff check .

format: ## Format code
	python -m ruff format .

clean: ## Clean cache files
	find . -type d -name __pycache__ -exec rm -rf {} + 2>/dev/null || true
	find . -type d -name .pytest_cache -exec rm -rf {} + 2>/dev/null || true

docker-build: ## Build docker image
	docker build -t legal-ai-rag-system:latest .

docker-run: ## Run container
	docker run -p 8000:8000 --env-file .env legal-ai-rag-system:latest
