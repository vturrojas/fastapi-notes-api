.PHONY: dev run test cov lint fmt fmt-check ci

dev:
	fastapi dev app/main.py

run:
	fastapi run app/main.py

test:
	pytest -q

cov:
	pytest -q --cov=app --cov-report=term-missing --cov-fail-under=80

lint:
	ruff check .

fmt:
	ruff format .

fmt-check:
	ruff format --check .

ci: fmt-check lint cov

deps:
	pip install -r requirements.txt -r requirements-dev.txt
