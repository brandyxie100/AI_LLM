.PHONY: install lint test dev backend frontend

install:
	cd backend && python3 -m pip install -e ".[dev]"
	cd frontend && npm install

lint:
	cd backend && python3 -m ruff check app tests
	cd backend && python3 -m mypy app
	cd frontend && npm run lint
	cd frontend && npm run type-check

test:
	cd backend && python3 -m pytest --cov=app --cov-report=term-missing --cov-fail-under=80
	cd frontend && npm test -- --passWithNoTests

dev:
	@echo "Run backend: make backend"
	@echo "Run frontend: make frontend"

backend:
	cd backend && uvicorn app.main:app --reload --host 0.0.0.0 --port 8000

frontend:
	cd frontend && npm run dev

seed:
	cd backend && python3 -m scripts.seed_demo
