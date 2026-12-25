# Forge

Forge is an AI multi-agent development platform that takes a requirement
from idea to delivery.

## Requirements

- Python 3.11+

## Quick start

```bash
python -m venv .venv
source .venv/bin/activate
pip install -e ".[dev]"
uvicorn app.main:app --reload
```

Then open http://127.0.0.1:8000/ or check the health endpoint at
http://127.0.0.1:8000/health.

## Tests

```bash
pytest
```

## Project layout

```
app/
  main.py       FastAPI application entry point
  metadata.py   Application name, version, and description
tests/
  test_app.py   Smoke tests for the root and health endpoints
```
