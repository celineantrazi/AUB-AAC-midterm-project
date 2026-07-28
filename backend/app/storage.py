from datetime import datetime, timezone
from typing import Optional
from uuid import uuid4

from app.business_rules import apply_overdue_priority, is_task_overdue
from app.models import TaskCreate, TaskPriority, TaskResponse, TaskStatus, TaskUpdate

_tasks: dict[str, TaskResponse] = {}


def _serialize_task(task: TaskResponse) -> TaskResponse:
    priority = apply_overdue_priority(task)
    return TaskResponse(
        id=task.id,
        title=task.title,
        description=task.description,
        due_date=task.due_date,
        status=task.status,
        priority=priority,
        assignee=task.assignee,
        created_at=task.created_at,
        updated_at=task.updated_at,
        is_overdue=is_task_overdue(task.due_date, task.status),
    )


def add_task(payload: TaskCreate) -> TaskResponse:
    """Create and store a task.

    Args:
        payload: Validated values for the new task.

    Returns:
        TaskResponse: The stored task, including its generated UUID,
        timestamps, effective priority, and overdue flag.

    Raises:
        None.
    """
    now = datetime.now(timezone.utc)
    task_id = str(uuid4())
    priority = apply_overdue_priority(payload)
    task = TaskResponse(
        id=task_id,
        title=payload.title,
        description=payload.description or "",
        due_date=payload.due_date,
        status=payload.status,
        priority=priority,
        assignee=payload.assignee,
        created_at=now,
        updated_at=now,
        is_overdue=is_task_overdue(payload.due_date, payload.status),
    )
    _tasks[task_id] = task
    return _serialize_task(task)


def get_all_tasks(
    search: Optional[str] = None,
    status: Optional[TaskStatus] = None,
    priority: Optional[TaskPriority] = None,
    overdue: Optional[bool] = None,
) -> list[TaskResponse]:
    """Retrieve tasks matching the supplied filters.

    Args:
        search: Case-insensitive text matched against task titles,
            descriptions, and assignees.
        status: Status that returned tasks must have.
        priority: Effective priority that returned tasks must have.
        overdue: Overdue state that returned tasks must have.

    Returns:
        list[TaskResponse]: A list of serialized matching tasks in storage
        iteration order; the list is empty when no tasks match.

    Raises:
        None.
    """
    tasks = [_serialize_task(task) for task in _tasks.values()]
    normalized_search = search.strip().lower() if search is not None else ""
    if normalized_search:
        tasks = [
            task
            for task in tasks
            if any(
                normalized_search in (value or "").lower()
                for value in (task.title, task.description, task.assignee)
            )
        ]
    if status is not None:
        tasks = [t for t in tasks if t.status == status]
    if priority is not None:
        tasks = [t for t in tasks if t.priority == priority]
    if overdue is not None:
        tasks = [t for t in tasks if t.is_overdue == overdue]
    return tasks


def get_task_by_id(task_id: str) -> Optional[TaskResponse]:
    """Retrieve a task by its identifier.

    Args:
        task_id: UUID string assigned to the task.

    Returns:
        Optional[TaskResponse]: The serialized task when found; otherwise
        None.

    Raises:
        None.
    """
    task = _tasks.get(task_id)
    if task is None:
        return None
    return _serialize_task(task)


def update_task(task_id: str, payload: TaskUpdate) -> Optional[TaskResponse]:
    """Apply supplied updates to a stored task.

    Args:
        task_id: UUID string assigned to the task.
        payload: Validated fields to update.

    Returns:
        Optional[TaskResponse]: The serialized updated task when found;
        otherwise None. An empty update returns the existing serialized task.

    Raises:
        None.
    """
    task = _tasks.get(task_id)
    if task is None:
        return None

    updates = payload.model_dump(exclude_unset=True)
    if not updates:
        return _serialize_task(task)

    updated = task.model_copy(
        update={**updates, "updated_at": datetime.now(timezone.utc)}
    )
    updated = updated.model_copy(update={"priority": apply_overdue_priority(updated)})
    _tasks[task_id] = updated
    return _serialize_task(updated)


def delete_task(task_id: str) -> bool:
    """Delete a stored task.

    Args:
        task_id: UUID string assigned to the task.

    Returns:
        bool: True when a task was deleted; False when the identifier was
        not found.

    Raises:
        None.
    """
    if task_id in _tasks:
        del _tasks[task_id]
        return True
    return False


def _reset() -> None:
    _tasks.clear()
