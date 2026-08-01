![CI](https://github.com/vturrojas/fastapi-notes-api/actions/workflows/tests.yml/badge.svg)

# FastAPI Notes API

## Project Status

This repository is preserved as an early backend engineering exercise. Active work has moved to more advanced projects.

It is no longer under active development. Dependencies, deployment assumptions, and security posture should be reviewed before reuse in any active environment.

Designed to emphasize correctness, clarity, and safe evolution over premature optimization.

A FastAPI backend exercise demonstrating clean API design, data lifecycle management, pagination, soft deletion, and schema migrations with modern Python tooling, with an emphasis on architecture, correctness, and maintainability.

This project focuses on **architecture, correctness, and maintainability**, not framework shortcuts.

---

**Tech stack:** FastAPI · SQLAlchemy 2.0 · Alembic · SQLite · Pytest · Docker · Ruff

---

## What This Project Demonstrates

- RESTful API design with FastAPI and explicit SQLAlchemy 2.0 session management
- SQLite persistence for local development with versioned schema migrations
- Pagination with metadata (items, offset, limit, total)
- Soft deletes using a deleted_at column
- Alembic migrations for schema evolution
- Async API testing at the HTTP boundary using pytest and httpx
- Enforced linting and formatting with Ruff and pre-commit

---

## Why It Matters

This repository reflects how production backend services are designed, tested, and evolved incrementally.
The emphasis is on predictable behavior, safe evolution, and clear failure modes.

- API behavior is tested at the HTTP layer
- Database schema changes are reproducible via migrations
- Business logic is separated from routing concerns
- Records are not hard-deleted, preserving data history via soft deletes
- Pagination supports real frontend consumption patterns

The codebase is intentionally structured to scale as requirements evolve.

---

## Non-Goals

This project intentionally does not include:
- Authentication or authorization (intentionally out of scope)
- Frontend UI or templates
- Async ORM patterns (sync SQLAlchemy chosen for clarity and testability)

The focus is on API correctness, data lifecycle management, and maintainable backend structure.

---

## Design Tradeoffs

- Sync SQLAlchemy over async ORM to simplify transactions and testing
- Offset/limit pagination for clarity over cursor-based pagination
- Soft deletes instead of hard deletes to preserve auditability

These choices prioritize clarity and testability over maximum throughput or scale.

---

## Possible Extensions

- Cursor-based pagination for large datasets
- Role-based access control
- Postgres-backed deployment with read replicas

---

## Project Structure

```text
app/
├── api/        # HTTP routing and status handling
├── services/   # Business logic and DB access
├── schemas/    # Pydantic request/response models
├── db/         # ORM models, sessions, base
└── main.py     # Application entrypoint

tests/
└── API-level tests validating observable behavior
```

---

## Run Locally

```bash
# from the repo root
python3 -m venv .venv
source .venv/bin/activate

# install dependencies
make deps

# apply database migrations (SQLite by default)
alembic upgrade head

# run development server
make dev
```

Interactive API documentation will be available at:

http://127.0.0.1:8000/docs

---

## Run Tests

```bash
make test

# run formatting, linting, and tests with the enforced 80% coverage gate
make ci
```

Tests exercise the API via async HTTP clients to ensure refactors do not break behavior.

---

## License

MIT
