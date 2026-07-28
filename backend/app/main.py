from fastapi import FastAPI, HTTPException, status
from fastapi.middleware.cors import CORSMiddleware

from app import storage
from app.api.routes.health import router as health_router
from app.business_rules import validate_status_transition
from app.models import TaskCreate, TaskPriority, TaskResponse, TaskStatus, TaskUpdate

app = FastAPI(
    title="Task Tracker API",
    description="Module 1 learning project: Task Tracker REST API built with FastAPI.",
    version="0.1.0",
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:5500",
        "http://127.0.0.1:5500",
        "http://localhost:5173",
        "null",
    ],
    allow_methods=["*"],
    allow_headers=["*"],
    allow_credentials=False,
)

app.include_router(health_router)


@app.get("/tasks", response_model=list[TaskResponse], tags=["tasks"])
def list_tasks(
    search: str | None = None,
    status: TaskStatus | None = None,
    priority: TaskPriority | None = None,
    overdue: bool | None = None,
) -> list[TaskResponse]:
    """List tasks matching optional query filters.

    Args:
        search: Case-insensitive text matched against titles, descriptions,
            and assignees.
        status: Status that returned tasks must have.
        priority: Effective priority that returned tasks must have.
        overdue: Overdue state that returned tasks must have.

    Returns:
        list[TaskResponse]: JSON array of matching task objects; the array is
        empty when no tasks match.

    Raises:
        None.

    Example:
        ``GET /tasks?status=ToDo&priority=High`` lists high-priority tasks
        whose status is ``ToDo``.
    """
    return storage.get_all_tasks(
        search=search,
        status=status,
        priority=priority,
        overdue=overdue,
    )


@app.post("/tasks", response_model=TaskResponse, status_code=status.HTTP_201_CREATED, tags=["tasks"])
def create_task(payload: TaskCreate) -> TaskResponse:
    """Create a task.

    Args:
        payload: Validated task creation request body.

    Returns:
        TaskResponse: JSON task object containing the generated identifier,
        normalized values, timestamps, effective priority, and overdue flag.

    Raises:
        None.

    Example:
        ``POST /tasks`` with
        ``{"title": "Review report", "due_date": "2026-08-01"}``
        creates and returns a task with HTTP status 201.
    """
    return storage.add_task(payload)


@app.get("/tasks/{task_id}", response_model=TaskResponse, tags=["tasks"])
def get_task(task_id: str) -> TaskResponse:
    """Retrieve a task by identifier.

    Args:
        task_id: UUID string assigned to the task.

    Returns:
        TaskResponse: JSON object for the requested task.

    Raises:
        HTTPException: Status code 404 when no task has the supplied
            identifier.

    Example:
        ``GET /tasks/123e4567-e89b-12d3-a456-426614174000`` retrieves the
        corresponding task.
    """
    task = storage.get_task_by_id(task_id)
    if task is None:
        raise HTTPException(status_code=404, detail=f"Task with id {task_id} not found")
    return task


@app.patch("/tasks/{task_id}", response_model=TaskResponse, tags=["tasks"])
def update_task(task_id: str, payload: TaskUpdate) -> TaskResponse:
    """Update fields on an existing task.

    Args:
        task_id: UUID string assigned to the task.
        payload: Validated task fields to update.

    Returns:
        TaskResponse: JSON object containing the resulting task state.

    Raises:
        HTTPException: Status code 404 when no task has the supplied
            identifier; status code 422 when a requested status transition
            is not allowed.

    Example:
        ``PATCH /tasks/123e4567-e89b-12d3-a456-426614174000`` with
        ``{"status": "InProgress"}`` updates the task status when the
        transition is allowed.
    """
    if payload.status is not None:
        existing_task = storage.get_task_by_id(task_id)
        if existing_task is None:
            raise HTTPException(status_code=404, detail=f"Task with id {task_id} not found")
        validate_status_transition(existing_task.status, payload.status)

    task = storage.update_task(task_id, payload)
    if task is None:
        raise HTTPException(status_code=404, detail=f"Task with id {task_id} not found")
    return task


@app.delete("/tasks/{task_id}", status_code=status.HTTP_204_NO_CONTENT, tags=["tasks"])
def delete_task(task_id: str) -> None:
    """Delete a task by identifier.

    Args:
        task_id: UUID string assigned to the task.

    Returns:
        None: Empty response body with HTTP status 204 when deletion
        succeeds.

    Raises:
        HTTPException: Status code 404 when no task has the supplied
            identifier.

    Example:
        ``DELETE /tasks/123e4567-e89b-12d3-a456-426614174000`` deletes the
        corresponding task and returns HTTP status 204.
    """
    if storage.delete_task(task_id):
        return None
    raise HTTPException(status_code=404, detail=f"Task with id {task_id} not found")
