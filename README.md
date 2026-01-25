![CI](https://github.com/vturrojas/fastapi-notes-api/actions/workflows/tests.yml/badge.svg)

# FastAPI Notes API

A clean, testable FastAPI backend for managing notes.  
Built as a reference project demonstrating modern FastAPI structure, testing, linting, and CI.

## Features
- FastAPI + Pydantic v2
- Clean separation of API, services, and schemas
- Pytest-based test suite with coverage
- Ruff linting and formatting
- GitHub Actions CI
- FastAPI CLI (`fastapi dev`, `fastapi run`)
- Docker support

## Project Structure

```text
app/
├── api/        # Route handlers
├── services/   # Business logic
├── schemas/    # Pydantic models
├── db/         # Persistence layer (future)
└── main.py     # Application entrypoint
tests/
```

## Common Commands

```bash
make deps      # install runtime + dev dependencies
make dev       # run development server
make test      # run tests
make lint      # run ruff linting
make fmt       # run ruff formatting
make ci        # fmt-check + lint + coverage
```

## Setup

```bash
python3 -m venv .venv
source .venv/bin/activate
make deps
```

## Run

```bash
make dev
```

API documentation is available at:

http://127.0.0.1:8000/docs

## Test

```bash
make test
```

## CI

```bash
make ci
```

## Docker

Build the image:

```bash
docker build -t fastapi-notes-api .
```

Run the container:

```bash
docker run --rm -p 8000:8000 fastapi-notes-api
```

## License

MIT
