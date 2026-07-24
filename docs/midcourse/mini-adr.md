**Feature 1: Due Dates and Overdue Tasks**

**Decision:**
I added a required due_date field to tasks and implemented overdue logic in the backend. A task is considered overdue when its due date is before the current date and its status is not Done. Overdue tasks automatically receive High priority, while completed tasks are not marked overdue even if their due date has passed.
The backend remains the source of truth for this business logic and returns an is_overdue value to the frontend. The frontend displays the due date and an overdue badge based on the backend response.

**Alternatives AI Suggested:**
AI suggested alternatives such as calculating overdue status entirely in the frontend or introducing scheduled/background processing to update overdue tasks automatically.

**What I rejected:**
I rejected these approaches because frontend-only calculation could duplicate business rules and create inconsistencies between the API and UI. Background jobs or scheduled processing would also add unnecessary complexity for a small in-memory application. Computing the overdue state through the existing backend logic was simpler and more appropriate for the project scope.


**Feature 2: Search and Combined Filters**

**Decision:**
I extended GET /tasks to support search, status, priority, and overdue query parameters. Search is case-insensitive and supports partial matching across title, description, and assignee. Searchable fields use OR logic, while different filter categories combine using AND logic.
The frontend sends active filters to the backend and refreshes the Kanban board using a shared task-fetching flow. The backend remains the source of truth instead of performing separate local filtering in JavaScript.

**Alternatives AI Suggested:**
AI suggested possible alternatives such as implementing filtering entirely in the frontend, introducing a dedicated search service, or using a database/search engine for more advanced querying.

**What I rejected:**
I rejected these alternatives as too complex or unnecessary for the current project. Client-side filtering could cause the frontend and backend to behave differently, while a separate search service or database-based search would be excessive for a lightweight in-memory Task Tracker.

==========================================================================================================================================

# ADR-001: Use Local JSON Storage for Task Tracker Feature Extension

## Status

Accepted

## Context

The Task Tracker application is a learning project built with a Python/FastAPI backend and a simple separate web frontend.

The project is being extended with two features:

1. **Due dates + overdue filter**
2. **Search + combined filters**

The existing backend already follows a lightweight layered structure:

```text
backend/app/
├── api/
├── repository/
├── schemas/
├── services/
├── business_rules.py
├── main.py
├── models.py
└── storage.py
```

The project constraints are:

* Use the existing FastAPI backend.
* Use the existing simple frontend.
* Keep the tech stack simple and easy to run locally.
* Use Python, FastAPI, and Pydantic validation.
* Keep a REST API backend separate from the frontend.
* Do not add authentication, multi-tenancy, Docker, cloud deployment, microservices, or production database setup.

Two architecture options were considered:

* **Option A:** FastAPI backend with local JSON file storage.
* **Option B:** FastAPI backend with SQLite local database storage.

## Decision

The project will use **Option A: FastAPI backend with local JSON file storage**.

Task data will continue to be stored in a local JSON file, such as:

```text
backend/data/tasks.json
```

The project will keep the existing layered architecture:

```text
api/routes/         FastAPI route handlers
schemas/           Pydantic request and response models
services/          Task use-case logic
repository/        Task CRUD operations
business_rules.py  Due date, overdue, priority, and status rules
storage.py         JSON file loading and saving
```

The routes should not directly read from or write to the JSON file. File storage should remain isolated in `storage.py` and the repository layer.

## Reasoning

Option A is more aligned with the previously mentioned constraints because this is a learning project, not production software.

The main learning goals are:

* Practice FastAPI route design.
* Use Pydantic for request validation.
* Implement REST API behavior.
* Keep business rules clear and testable.
* Connect a simple frontend to the backend.
* Keep the app easy to run locally.
* Avoid unnecessary database setup.

SQLite would make filtering and persistence more realistic, but it would also introduce extra concepts such as database setup, sessions, table models, query building, and test database configuration.

For the current module, JSON storage is enough because the dataset is small and the new features can be implemented clearly in Python.

---

# Implementation of Feature 1: Due Dates + Overdue Filter

## Requirement Summary

The due date feature adds the following behavior:

* Every task must have a required `due_date`.
* A task cannot be created without a due date.
* Invalid due date formats are rejected by the backend.
* Existing tasks can have their due date updated.
* A due date cannot be removed or saved as empty.
* A task is overdue when:

```text
due_date < today AND status != Done
```

* Done tasks are not considered overdue, even if their due date is in the past.
* Overdue tasks are returned with a clear `is_overdue` value.
* Overdue tasks automatically become `High` priority.
* The task list can be filtered using:

```text
GET /tasks?overdue=true
```

## Backend Implementation

The Pydantic task schema was extended with a required `due_date` field:

```python
from datetime import date
from pydantic import BaseModel, Field


class TaskCreate(BaseModel):
    title: str = Field(..., min_length=1)
    description: str | None = None
    status: str
    priority: str
    assignee: str
    due_date: date
```

Because `due_date` uses the `date` type, Pydantic automatically rejects invalid date formats.

Example valid format:

```json
{
  "due_date": "2026-07-26"
}
```

Example invalid format:

```json
{
  "due_date": "26/07/2026"
}
```

The update schema allows partial updates, but the service layer prevents removing the due date:

```python
class TaskUpdate(BaseModel):
    title: str | None = None
    description: str | None = None
    status: str | None = None
    priority: str | None = None
    assignee: str | None = None
    due_date: date | None = None
```

The overdue logic was placed in the backend business rules layer:

```python
from datetime import date


def is_overdue(due_date: date, status: str) -> bool:
    return due_date < date.today() and status != "Done"
```

The automatic priority rule was also handled in backend logic:

```python
def apply_overdue_priority(task: dict) -> dict:
    if is_overdue(task["due_date"], task["status"]):
        task["priority"] = "High"

    return task
```

This means that if a task is created or updated with a past due date and its status is not `Done`, the backend saves it as `High` priority.

The API response includes `is_overdue`, but this value is calculated instead of permanently stored in the JSON file.

```python
class TaskRead(BaseModel):
    id: int
    title: str
    description: str | None
    status: str
    priority: str
    assignee: str
    due_date: date
    is_overdue: bool
```

## Frontend Implementation

The frontend task form was updated to include a due date input.

Example:

```html
<input type="date" id="dueDate" required />
```

When displaying tasks, the frontend uses the backend’s `is_overdue` value to show an overdue indicator.

Example display logic:

```text
If task.is_overdue is true:
    show "Overdue" pill
```

The frontend also supports the overdue filter by calling:

```text
GET /tasks?overdue=true
```

---

# Implementation of Feature 2: Search + Combined Filters

## Requirement Summary

The search and filter feature adds the following behavior:

* Users can search tasks by title, description, or assignee.
* Search is case-insensitive.
* Users can filter by status.
* Users can filter by priority.
* Users can filter by overdue state.
* Search and filters can be combined.
* The backend returns tasks matching all active criteria.

Example:

```text
GET /tasks?search=Celine&status=ToDo&priority=High&overdue=true
```

This should return only tasks that:

```text
contain "Celine" in title, description, or assignee
AND status is ToDo
AND priority is High
AND are overdue
```

## Backend Implementation

The `GET /tasks` endpoint was extended to accept optional query parameters:

```text
search
status
priority
overdue
```

Example route shape:

```python
@router.get("/tasks")
def get_tasks(
    search: str | None = None,
    status: str | None = None,
    priority: str | None = None,
    overdue: bool | None = None
):
    ...
```

Filtering is handled in the service layer, not directly in the route file.

Case-insensitive search was implemented by normalizing both the search term and task fields to lowercase:

```python
def matches_search(task: dict, search: str) -> bool:
    search = search.lower()

    return (
        search in task["title"].lower()
        or search in (task.get("description") or "").lower()
        or search in task["assignee"].lower()
    )
```

Combined filters are applied together using AND logic:

```python
def filter_tasks(tasks, search=None, status=None, priority=None, overdue=None):
    filtered_tasks = []

    for task in tasks:
        if search and not matches_search(task, search):
            continue

        if status and task["status"] != status:
            continue

        if priority and task["priority"] != priority:
            continue

        if overdue is True and not task["is_overdue"]:
            continue

        filtered_tasks.append(task)

    return filtered_tasks
```

This keeps the behavior simple and readable for a learning project.

## Frontend Implementation

The frontend was updated with a compact search and filter bar above the task list or task board.

The filter bar includes:

```text
Search input
Status filter
Priority filter
Overdue filter
Apply/Clear controls
```

When the user applies filters, the frontend builds a query string and calls the backend.

Example:

```text
/tasks?search=Celine&priority=High
```

Clearing the search term does not automatically clear the selected filters unless the user clears them separately.

Empty results are handled by showing a clear empty-state message instead of hiding the whole task board.

---

# Consequences

## Positive Consequences

* The project remains simple and easy to run locally.
* The architecture fits the existing folder structure.
* No database setup is required.
* The JSON file can be opened and inspected directly.
* Pydantic handles required fields and invalid date formats.
* Business rules are centralized and easier to explain.
* The frontend remains simple and separate from the backend.
* The project stays aligned with Module 1 learning goals.

## Negative Consequences

* JSON storage is less realistic than SQLite.
* Search and filtering must be manually implemented in Python.
* File read/write logic must be handled carefully to avoid corrupting the JSON file.
* Tests must use temporary JSON data to avoid modifying real project data.
* This approach is not suitable for production or concurrent multi-user usage.
* If the project grows, the repository layer may need to be replaced with SQLite later.

## Alternatives Considered

## Option B: SQLite Local Database

SQLite was considered because it would make filtering and querying more realistic.

It would support search and combined filters more naturally through database queries.

However, SQLite was not selected because it would add extra complexity:

* Database setup
* Table models
* Sessions
* Query building
* Test database configuration

For this module, those concepts are not necessary to meet the requirements.

## Final Decision Summary

The project will use **FastAPI + Pydantic + local JSON file storage**.

This decision keeps the project aligned with the learning goals and existing constraints while still supporting the two new features:

1. **Due dates + overdue filter**
2. **Search + combined filters**
