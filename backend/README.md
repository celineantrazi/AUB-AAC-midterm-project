# Task Tracker API — Module 1

A learning-project REST API built with **Python**, **FastAPI**, and **Pydantic**.

This is Module 1 of the Task Tracker project. The current skeleton includes a
runnable FastAPI app with a health check endpoint, plus the layered folder
structure needed for two planned features described in ADR-001:

1. **Due dates + overdue filter**
2. **Search + combined filters**

These features are architecturally scoped (folder structure and reserved
modules exist) but **not yet implemented** — no task CRUD endpoints, business
rules, or storage logic have been written yet.

## Project Structure
backend/
├── app/
│ ├── main.py # FastAPI app instance and router registration
│ ├── api/routes/ # API route definitions (health check for now)
│ ├── schemas/ # Pydantic request/response models (reserved)
│ ├── services/ # Task use-case logic (reserved)
│ ├── repository/ # Task CRUD / data access (reserved)
│ ├── business_rules.py # Due date, overdue, priority rules (reserved)
│ └── storage.py # JSON file load/save logic (reserved)
├── data/ # Local JSON data file will live here
├── tests/ # Test suite
├── requirements.txt
├── .env.example
└── .gitignore

## Scope of This Skeleton

Included:
- FastAPI application instance
- A single `GET /health` endpoint
- Reserved, empty modules matching the ADR-001 architecture

Not included yet (by design, for this stage):
- Task CRUD endpoints
- Due date / overdue logic
- Search / filter logic
- Authentication or user accounts
- Database implementation
- Docker or cloud deployment
- Notifications or real-time updates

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