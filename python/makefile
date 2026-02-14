.PHONY: help venv activate-fish install test consumer publisher run

help:
	@echo "Targets disponíveis:"
	@echo "  make venv          - cria o ambiente virtual em .venv"
	@echo "  make activate-fish - mostra como ativar o venv no Fish"
	@echo "  make install       - instala dependências do projeto"
	@echo "  make test          - executa testes com pytest"
	@echo "  make consumer      - inicia o consumidor RabbitMQ"
	@echo "  make publisher     - publica uma mensagem de teste no RabbitMQ"
	@echo "  make pytest        - alias para test"
	@echo "  make run           - alias para consumer"

dev:
	uv run langgraph dev

venv:
	uv venv --python 3.13 .venv

activate-fish:
	@echo "Rode no seu terminal:"
	@echo "  source .venv/bin/activate.fish"

install:
	uv pip install -r requirements.txt

consumer:
	uv run run.py

publisher:
	uv run ./src/core/rabbitmq/publisher.py

db: ## Inicia apenas o PostgreSQL
	docker compose up -d postgres

api: ## Roda a API localmente (fora do Docker)
	uv run uvicorn whatsapp_langchain.server.main:app --reload --port 8000

worker: ## Roda o Worker localmente (fora do Docker)
	uv run python -m whatsapp_langchain.worker.main

##@ Docker
up: ## Inicia todos os serviços (API + Worker + DB)
	docker compose up -d

down: ## Para todos os serviços
	docker compose down

logs: ## Mostra logs de todos os serviços
	docker compose logs -f

##@ Testes
test: ## Roda todos os testes
	uv run pytest

test-x: ## Roda testes, para no primeiro erro
	uv run pytest -x

test-v: ## Roda testes com output verboso
	uv run pytest -v

##@ Limpeza
clean: ## Remove arquivos de cache do Python
	find . -type d -name __pycache__ -exec rm -rf {} +
	find . -type f -name "*.pyc" -delete

##@ Qualidade de Código
# Estes comandos verificam estilo e tipos, NÃO lógica.
# Para testar lógica, use: make test
#
# Fluxo típico:
#   make fix && make format   # Corrige e formata
#   make check                # Verifica se está tudo ok
#   git commit

lint: ## Encontra problemas (imports, sintaxe) — não altera arquivos
	uv run ruff check .

format: ## Formata código — ALTERA arquivos
	uv run ruff format .

format-check: ## Verifica se está formatado — não altera (para CI)
	uv run ruff format --check .

fix: ## Corrige problemas automaticamente — ALTERA arquivos
	uv run ruff check --fix .

typecheck: ## Verifica tipos estáticos (pyright) — não altera arquivos
	uv run pyright src/

check: ## Verifica tudo (lint + format + types) — não altera arquivos
	uv run ruff check . && uv run ruff format --check . && uv run pyright src/

ci: ## CI/CD: verifica tudo + roda testes — não altera arquivos
	uv run ruff check . && uv run ruff format --check . && uv run pyright src/ && uv run pytest

run: consumer
