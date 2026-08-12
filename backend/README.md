For final-project setup, CI, Docker, and submission evidence, see the repository-level `README.md`.
# Task Tracker API — Module 1

A learning-project REST API built with **Python**, **FastAPI**, and **Pydantic**.

This is Module 1 of the Task Tracker project. The API includes task CRUD,
due-date and overdue rules, search, and combined filters:

1. **Due dates + overdue filter**
2. **Search + combined filters**

## Code Documentation

Public functions and API route handlers in `app/` use Google-style docstrings.
Each docstring documents:

- The function's purpose
- Every parameter under `Args`
- The return type and response shape under `Returns`
- Actual exceptions or HTTP status codes under `Raises`
- A request example under `Example` for API route handlers

Private helper functions whose names begin with an underscore are intentionally
excluded from this requirement.

## Project Structure
backend/
├── app/
│ ├── main.py # FastAPI app instance and router registration
│ ├── api/routes/ # API route definitions (health check for now)
│ ├── schemas/ # Pydantic request/response models (reserved)
│ ├── services/ # Task use-case logic (reserved)
│ ├── repository/ # Task CRUD / data access (reserved)
│ ├── business_rules.py # Due date, overdue, priority rules (reserved)
│ └── storage.py # In-memory task storage and CRUD operations
├── data/ # Reserved for possible future persistent storage
├── tests/ # Test suite
├── requirements.txt
├── .env.example
└── .gitignore

## Current Scope

Included:
- FastAPI application and `GET /health` endpoint
- Task create, read, update, and delete endpoints
- Required due dates and overdue-task rules
- Search and combined task filters
- In-memory task storage

Not included:
- Persistent JSON or database storage
- Authentication or user accounts
- Cloud deployment
- Notifications or real-time updates

## Task Storage

Tasks are intentionally stored in memory in a Python dictionary while the API
process is running. They are not written to a JSON file or database.

This means:

- Tasks remain available across browser refreshes as long as the same backend
  process continues running.
- All tasks are lost when the backend stops, restarts, or reloads.
- Running Uvicorn with `--reload` can clear tasks whenever a source-file change
  causes the application process to reload.

This behavior is suitable for the current learning-project scope. Persistent
storage can be added later without changing the API contract.

## Setup

### 1. Create and activate a virtual environment

**Linux / macOS:**
```bash
cd backend
python3 -m venv venv
source venv/bin/activate
```

**Windows (PowerShell):**
```powershell
cd backend
python -m venv venv
venv\Scripts\Activate.ps1
```

### 2. Install dependencies

```bash
pip install -r requirements.txt
```

### 3. Configure environment variables

**Linux / macOS:**
```bash
cp .env.example .env
```

**Windows (PowerShell):**
```powershell
Copy-Item .env.example .env
```

## Running the Server

From the `backend/` directory, with the virtual environment activated:

```bash
uvicorn app.main:app --reload --port 8000
```

The server will start at `http://127.0.0.1:8000`.

## Testing the Health Endpoint

**Linux / macOS:**
```bash
curl http://127.0.0.1:8000/health
```

**Windows (PowerShell):**
```powershell
Invoke-RestMethod http://127.0.0.1:8000/health
```

Expected response:
```json
{
  "status": "ok",
  "timestamp": "2026-07-22T12:00:00.000000+00:00"
}
```

## Interactive API Docs (Swagger)

With the server running, open in your browser:
http://127.0.0.1:8000/docs
