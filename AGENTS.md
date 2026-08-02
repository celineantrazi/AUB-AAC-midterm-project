# Repository Guidelines

## Project Structure & Module Organization

This repository contains a small full-stack task tracker:

- `backend/app/` holds the FastAPI application. API routes are registered in `main.py`, validation models live in `models.py`, task persistence is in `storage.py`, and workflow rules are in `business_rules.py`.
- `backend/tests/` contains the pytest suite and shared fixtures.
- `backend/data/` is reserved for local application data; do not commit generated or sensitive data.
- `frontend/index.html` contains the browser UI, styling, and JavaScript in one file. `frontend/body.json` is a supporting frontend artifact.
- `docs/midcourse/` records user stories, architecture decisions, verification, reflection, and prompt history.

## Build, Test, and Development Commands

Run backend commands from `backend/`:

```powershell
python -m venv venv
venv\Scripts\Activate.ps1
pip install -r requirements.txt
uvicorn app.main:app --reload --port 8000
python -m pytest
```

The first three commands create the environment and install runtime dependencies. Uvicorn serves the API and Swagger UI at `http://127.0.0.1:8000/docs`. Pytest runs all backend tests. If test packages are absent, install `pytest` and `httpx` in the virtual environment.

Serve the static frontend separately from `frontend/`, for example with `python -m http.server 5500`, then open `http://127.0.0.1:5500`.

## Coding Style & Naming Conventions

Use four-space indentation and PEP 8 conventions for Python. Add type hints to public functions and prefer small, single-purpose modules. Name Python functions and files with `snake_case`, classes and Pydantic models with `PascalCase`, and constants with `UPPER_SNAKE_CASE`. In frontend JavaScript, follow the existing `camelCase` style. No formatter or linter is currently configured; keep edits consistent with surrounding code.

## Testing Guidelines

Use pytest and FastAPI's `TestClient`. Name files `test_*.py` and tests `test_<behavior>`. Reuse fixtures from `tests/conftest.py`; storage is reset automatically around each test. Cover successful requests, validation failures, missing resources, filtering, and status-transition rules. Run the full suite before submitting changes.

## Commit & Pull Request Guidelines

Recent commits use short, imperative summaries such as `Complete mid-course Task Tracker project` and `Ignore temporary test backup`. Keep each commit focused. Pull requests should explain the change, list verification commands, link relevant issues or user stories, and include screenshots for visible frontend changes. Call out API contract or business-rule changes explicitly.

## Read-First Guardrails

Before changing code, read `README.md`, the relevant files under `docs/`, the existing tests, and the surrounding implementation. Preserve the existing Task Tracker behavior and do not add new product features during final-project work. Changes to `backend/app/` or `frontend/` must be limited to a confirmed small bug, security issue, or documentation-supported correction. Do not remove, replace, skip, or weaken existing tests, and always inspect the diff and run the full test suite before committing.