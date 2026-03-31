.PHONY: dev test lint format install db-up db-down migrate migrate-create setup

install:
	uv sync

setup:
	cp -n .env.example .env || true
	uv sync
	docker compose up -d
	@echo "Waiting for DB to be ready..."
	@sleep 2
	uv run alembic upgrade head
	@echo "Setup complete! Run 'make dev' to start the server."

dev:
	uv run uvicorn app.main:app --reload

test:
	uv run pytest -v

lint:
	uv run ruff check app/ tests/

format:
	uv run ruff format app/ tests/

db-up:
	docker compose up -d

db-down:
	docker compose down

migrate:
	uv run alembic upgrade head

migrate-create:
	uv run alembic revision --autogenerate -m "$(msg)"
