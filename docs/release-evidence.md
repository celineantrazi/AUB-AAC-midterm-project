# Release Evidence

## Baseline

- Branch: `final-project`
- Date: 2026-08-12
- Backend run command: `python -m uvicorn app.main:app --reload --port 8000`
- Health result: `GET /health` returned HTTP 200.
- Frontend check: Opened with `python -m http.server 5500 --bind 127.0.0.1`. The Kanban board and create/edit task flow remained visible and working.
- Test command: `.\venv\Scripts\python.exe -m pytest -v`
- Test result: `50 passed`.

**Health Check**
curl.exe -i http://127.0.0.1:8000/health
HTTP/1.1 200 OK

==========================================================================================================================

## Backend Baseline
cd backend
.\venv\Scripts\Activate.ps1
python -m uvicorn app.main:app --reload --port 8000
INFO:     127.0.0.1:57964 - "GET /health HTTP/1.1" 200 OK

==========================================================================================================================

## Frontend Baseline
I opened the frontend by navigating to the frontend folder, running python -m http.server 5500 --bind 127.0.0.1, and opening http://127.0.0.1:5500 in the browser. The Kanban board was visible, and the task create and edit flows remained accessible and working.

==========================================================================================================================

## Test Baseline
.\venv\Scripts\python.exe -m pytest -v
=================== test session starts ====================
platform win32 -- Python 3.12.1, pytest-9.1.1, pluggy-1.6.0 -- C:\Users\celin\Downloads\AUB AI Assisted Coding\Task Tracker\task-tracker\backend\venv\Scripts\python.exe
cachedir: .pytest_cache
rootdir: C:\Users\celin\Downloads\AUB AI Assisted Coding\Task Tracker\task-tracker\backend
plugins: anyio-4.14.1
collected 50 items                                          

tests/test_tasks.py::test_create_task_missing_title_returns_422 PASSED [  2%]
tests/test_tasks.py::test_create_task_blank_title_returns_422 PASSED [  4%]
tests/test_tasks.py::test_create_task_invalid_priority_returns_422 PASSED [  6%]
tests/test_tasks.py::test_create_task_unknown_field_returns_422 PASSED [  8%]
tests/test_tasks.py::test_create_task_missing_due_date_returns_422 PASSED [ 10%]
tests/test_tasks.py::test_create_task_invalid_due_date_format_returns_422 PASSED [ 12%]
tests/test_tasks.py::test_create_task_valid_with_due_date_returns_201 PASSED [ 14%]
tests/test_tasks.py::test_create_task_past_due_non_done_escalates_priority_to_high PASSED [ 16%]
tests/test_tasks.py::test_create_task_past_due_done_is_not_overdue PASSED [ 18%]
tests/test_tasks.py::test_list_tasks_empty_returns_200_and_empty_list PASSED [ 20%]
tests/test_tasks.py::test_list_tasks_filter_by_status_no_match_returns_200_and_empty_list PASSED [ 22%]
tests/test_tasks.py::test_list_tasks_overdue_true_returns_only_overdue_tasks PASSED [ 24%]
tests/test_tasks.py::test_list_tasks_overdue_true_no_match_returns_200_and_empty_list PASSED [ 26%]
tests/test_tasks.py::test_list_tasks_status_filter_still_works_with_due_date PASSED [ 28%]
tests/test_tasks.py::test_list_tasks_priority_filter_still_works_with_due_date PASSED [ 30%]
tests/test_tasks.py::test_list_tasks_overdue_filter_works_with_status_and_priority PASSED [ 32%]
tests/test_tasks.py::test_search_matches_title_case_insensitively_and_partially PASSED [ 34%]
tests/test_tasks.py::test_search_matches_description PASSED [ 36%]
tests/test_tasks.py::test_search_matches_assignee PASSED [ 38%]
tests/test_tasks.py::test_search_uses_or_semantics_across_searchable_fields PASSED [ 40%]
tests/test_tasks.py::test_search_returns_empty_list_when_no_match PASSED [ 42%]
tests/test_tasks.py::test_search_ignores_surrounding_whitespace PASSED [ 44%]
tests/test_tasks.py::test_empty_and_whitespace_only_search_match_unfiltered_list PASSED [ 46%]
tests/test_tasks.py::test_search_safely_handles_empty_optional_fields PASSED [ 48%]
tests/test_tasks.py::test_search_combines_with_status PASSED[ 50%]
tests/test_tasks.py::test_search_combines_with_priority PASSED [ 52%]
tests/test_tasks.py::test_search_combines_with_overdue PASSED [ 54%]
tests/test_tasks.py::test_status_and_priority_filters_combine PASSED [ 56%]
tests/test_tasks.py::test_status_and_overdue_filters_combinePASSED [ 58%]
tests/test_tasks.py::test_priority_and_overdue_filters_combine PASSED [ 60%]
tests/test_tasks.py::test_search_combines_with_status_priority_and_overdue_filters PASSED [ 62%]
tests/test_tasks.py::test_status_and_priority_filters_still_combine_with_overdue PASSED [ 64%]
tests/test_tasks.py::test_patch_due_date_valid_change_returns_200 PASSED [ 66%]
tests/test_tasks.py::test_patch_due_date_to_past_non_done_escalates_priority_to_high PASSED [ 68%]
tests/test_tasks.py::test_patch_due_date_null_returns_422 PASSED [ 70%]
tests/test_tasks.py::test_patch_due_date_invalid_format_returns_422 PASSED [ 72%]
tests/test_tasks.py::test_patch_keeps_existing_due_date_when_not_provided PASSED [ 74%]
tests/test_tasks.py::test_patch_allows_todo_to_in_progress_transition PASSED [ 76%]
tests/test_tasks.py::test_patch_allows_in_progress_to_done_transition PASSED [ 78%]
tests/test_tasks.py::test_patch_allows_done_to_in_progress_transition PASSED [ 80%]
tests/test_tasks.py::test_patch_rejects_done_to_todo_transition PASSED [ 82%]
tests/test_tasks.py::test_get_task_by_id_not_found_returns_404_with_detail PASSED [ 84%]
tests/test_tasks.py::test_patch_partial_update_keeps_other_fields PASSED [ 86%]
tests/test_tasks.py::test_patch_not_found_returns_404 PASSED[ 88%]
tests/test_tasks.py::test_patch_invalid_transition_todo_to_done_returns_422 PASSED [ 90%]
tests/test_tasks.py::test_patch_same_status_returns_422 PASSED [ 92%]
tests/test_tasks.py::test_patch_invalid_status_value_returns_422 PASSED [ 94%]
tests/test_tasks.py::test_delete_existing_returns_204_no_body PASSED [ 96%]
tests/test_tasks.py::test_delete_missing_returns_404 PASSED [ 98%]
tests/test_tasks.py::test_get_task_by_id_includes_due_date_and_is_overdue PASSED [100%]

==================== 50 passed in 0.97s ====================

https://github.com/celineantrazi/AUB-AAC-midterm-project/actions/runs/30382955967/job/90355070793

==========================================================================================================================

## CI evidence

- Workflow file: `.github/workflows/ci.yml`
- Triggered on: `push` and `pull_request`
- Python version: 3.11
- Dependency installation:
  - `pip install -r requirements.txt`
  - `pip install pytest httpx`
- Test command used by CI: `python -m pytest -v`
- Latest successful run: Prepare final project baseline and documentation
- Branch: `final-project`
- Result: Successful
- Test result: 50 tests passed
- Latest run link: https://github.com/celineantrazi/AUB-AAC-midterm-project/actions/runs/30762335213
- Shortcut check:
  - No `continue-on-error`
  - No `|| true`
  - Pytest is not skipped
  - Dependency installation is present
  - Python version is explicitly set to 3.11

==========================================================================================================================

## Docker evidence

- Build command: `docker build -t task-tracker:dev .`
- Build result: Successful.
- Run command: `docker run --rm -d -p 8000:8000 --name tt-dev task-tracker:dev`
- Container: `tt-dev`
- Port mapping: `8000:8000`
- Health command: `curl.exe -i http://127.0.0.1:8000/health`
- Health result: HTTP 200.
- Non-root command: `docker exec tt-dev whoami`
- Non-root result: `app`.
- Runtime command: `uvicorn app.main:app --host 0.0.0.0 --port 8000`
- No-baked-secrets check: `.dockerignore` excludes `.env`, Git metadata, virtual environments, caches, and local editor files.

## Documentation claim-vs-reality log

| Claim checked | Evidence used | Result | Change made, if any |
|---|---|---|---|
| The backend starts with `python -m uvicorn app.main:app --reload --port 8000`. | Ran the command locally and requested `/health`. | Verified: `/health` returned HTTP 200. | None. |
| The full test suite runs with `python -m pytest -v`. | Local pytest output and GitHub Actions. | Verified: 50 tests passed. | None. |
| The Docker image runs the API on port 8000. | Built `task-tracker:dev`, ran `tt-dev`, and requested `/health`. | Verified: HTTP 200. | None. |
| The Docker container runs without root privileges. | `docker exec tt-dev whoami` | Verified: returned `app`. | None. |
