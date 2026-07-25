# Module 4 Task Tracker Guidelines

## 1. Tech Stack

- Python 3.11
- FastAPI
- Pydantic v2
- Uvicorn
- pytest
- httpx
- Vanilla HTML, CSS, and JavaScript frontend in `frontend/index.html`

FastAPI, Uvicorn, and Pydantic are pinned in
`backend/requirements.txt`. The course test suite uses pytest and httpx through
FastAPI's `TestClient`, but pytest and httpx are not currently listed in
`requirements.txt`; do not invent package versions for them.

## 2. Run Command

Run the API from the `backend/` directory using the exact course command:

```powershell
uvicorn app.main:app --reload --port 8000
```

The API is available at `http://127.0.0.1:8000`, with Swagger UI at
`http://127.0.0.1:8000/docs`.

## 3. Test Command

Run tests from the `backend/` directory using the exact course command:

```powershell
pytest -v
```

## 4. Architecture Summary

- `backend/app/main.py` creates the FastAPI application, configures CORS,
  registers the health router, and defines the task CRUD and filtering
  endpoints.
- `backend/app/models.py` defines the Pydantic request and response models,
  task status and priority enums, and field validation.
- `backend/app/storage.py` provides in-memory task storage, CRUD operations,
  search, and filtering. Tasks are not persisted to JSON or a database and are
  lost when the backend process restarts or reloads.
- `backend/app/business_rules.py` contains overdue calculation, automatic
  overdue priority, and task status-transition rules.
- `backend/app/api/routes/health.py` contains the health-check route.
- `backend/tests/test_tasks.py` contains API and business-behavior tests.
- `backend/tests/conftest.py` contains shared pytest fixtures and resets
  in-memory storage around tests.
- `frontend/index.html` contains the frontend markup, styling, and vanilla
  JavaScript behavior in one file.
- `frontend/body.json` is a supporting frontend artifact.
- `docs/midcourse/` contains course documentation such as user stories,
  architecture decisions, verification notes, reflection, and prompt history.

## 5. Business Rules

The implemented task status values are:

- `ToDo`
- `InProgress`
- `Done`

The only allowed status transitions are:

- `ToDo` → `InProgress`
- `InProgress` → `Done`
- `Done` → `InProgress`

Every other transition is rejected with HTTP 422, including `ToDo` → `Done`,
`Done` → `ToDo`, and same-status updates submitted through the `status` field.

A task is overdue when its due date is before the current date and its status
is not `Done`. An overdue task is assigned `High` priority by the backend.

## 6. UI States and CORS

The frontend implements these board states:

- `loading`: displays a task-loading message.
- `empty`: displays `No tasks yet.` or `No overdue tasks.`.
- `ready`: displays the populated Kanban board.
- `error`: displays an error message and can provide a retry action.

The frontend also displays field-level and form-level save errors and restores
the previous task state when a drag-and-drop status update fails.

The backend uses FastAPI's `CORSMiddleware`. Allowed origins are:

- `http://localhost:5500`
- `http://127.0.0.1:5500`
- `http://localhost:5173`
- `null`, supporting the frontend when opened directly as a local file

All HTTP methods and headers are allowed, and credentials are disabled.

## 7. Do-Not Rules

- Do not add authentication or user-account features without asking first.
- Do not replace in-memory storage with JSON persistence, a database, or
  another persistence layer without asking first.
- Do not add deployment, hosting, Docker, or cloud setup without asking first.
- Do not make major UI, layout, framework, or design changes without asking
  first.
- Do not change task status values or transition rules unless the requested
  work explicitly requires it.
