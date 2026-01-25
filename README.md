![CI](https://github.com/vturrojas/fastapi-notes-api/actions/workflows/tests.yml/badge.svg)

# FastAPI Notes API

A clean, testable FastAPI backend for managing notes.
Built as a reference project for modern FastAPI structure, testing, and CI.

## Features
- FastAPI + Pydantic v2
- Clean service / schema / API separation
- Pytest-based test suite
- GitHub Actions CI
- FastAPI CLI (`fastapi dev`, `fastapi run`)
- Dockerfile for containerized runs

## Project Structure
```text
app/
├── api/        # Route handlers
├── services/   # Business logic
├── schemas/    # Pydantic models
├── db/         # Persistence layer (future)
└── main.py     # App entrypoint
tests/

## Common Commands

```bash
make dev     # run dev server
make test    # run tests
make lint    # ruff lint
make fmt     # ruff format
make ci      # fmt-check + lint + coverage
