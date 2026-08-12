# Task Tracker

A full-stack learning project with a FastAPI backend and a static HTML/CSS/JavaScript Kanban frontend.

## Final Project

Branch reviewed: `final-project`

### What this submission demonstrates

- The existing Task Tracker still runs inside the intended course scope.
- GitHub Actions runs the pytest suite on push and pull request.
- The Docker image builds and runs with `/health` returning HTTP 200.
- AI review, security, verification, and ownership evidence is recorded in `docs/`.

### How to run locally

Backend:

```powershell
cd backend
python -m venv venv
.\venv\Scripts\Activate.ps1
pip install -r requirements.txt
pip install pytest httpx
python -m uvicorn app.main:app --reload --port 8000
```

The API is available at:

`http://127.0.0.1:8000`

Health endpoint:

`http://127.0.0.1:8000/health`

Frontend, from another terminal:

```powershell
cd frontend
python -m http.server 5500 --bind 127.0.0.1
```

Open:

`http://127.0.0.1:5500`

### How to run tests

From `backend/`:

```powershell
.\venv\Scripts\python.exe -m pytest -v
```

Current verified result: `50 passed`.

### How to run with Docker

From the repository root:

```powershell
docker build -t task-tracker:dev .
docker run --rm -d -p 8000:8000 --name tt-dev task-tracker:dev
curl.exe -i http://127.0.0.1:8000/health
docker exec tt-dev whoami
docker stop tt-dev
```

Expected health result: HTTP 200.

Expected container user: `app`.

### Storage limitation

Tasks are stored in memory. They are lost when the backend process or Docker container restarts.

### Evidence files

- `docs/release-evidence.md`
- `docs/final-ai-review.md`
- `docs/ai-playbook.md`

### AI assistance summary

AI was used during the course for planning, implementation support, debugging, testing, CI, Docker, documentation, code review, and security review.

I verified AI-assisted work by inspecting diffs, running the complete pytest suite, manually checking the frontend and API, reviewing GitHub Actions results, and testing the Docker image and `/health` endpoint.

One important AI output I corrected was a test-suite change that reduced the suite to 36 tests. I recovered and merged the missing coverage and restored the suite to 50 passing tests.
```
