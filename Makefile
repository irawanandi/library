dev:
	uv run uvicorn app.main:app --reload --port 1234

format:
	uv run ruff check --fix --unsafe-fixes

lint:
	uv run ruff check