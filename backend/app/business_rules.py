from datetime import date
from fastapi import HTTPException, status
from app.models import TaskPriority, TaskStatus

VALID_TRANSITIONS: frozenset[tuple[TaskStatus, TaskStatus]] = frozenset({
    (TaskStatus.TODO, TaskStatus.IN_PROGRESS),
    (TaskStatus.IN_PROGRESS, TaskStatus.DONE),
    (TaskStatus.DONE, TaskStatus.IN_PROGRESS),
})


def is_task_overdue(due_date: date, status: TaskStatus) -> bool:
    """Determine whether a task is overdue.

    Args:
        due_date: Calendar date by which the task is due.
        status: Current task workflow status.

    Returns:
        bool: True when the due date is before today and the task is not
        completed; otherwise False.

    Raises:
        None.
    """
    return due_date < date.today() and status != TaskStatus.DONE


def apply_overdue_priority(task) -> TaskPriority:
    """Determine the effective priority of a task.

    Args:
        task: Task-like object containing ``due_date``, ``status``, and
            ``priority`` attributes.

    Returns:
        TaskPriority: ``TaskPriority.HIGH`` when the task is overdue;
        otherwise the task's current priority.

    Raises:
        None.
    """
    if is_task_overdue(task.due_date, task.status):
        return TaskPriority.HIGH
    return task.priority


def validate_status_transition(current: TaskStatus, new: TaskStatus) -> None:
    """Validate a requested task status transition.

    Args:
        current: Current task status.
        new: Requested task status.

    Returns:
        None: The function returns no value when the transition is valid.

    Raises:
        HTTPException: Status code 422 when the transition is not included
            in ``VALID_TRANSITIONS``.
    """
    if (current, new) not in VALID_TRANSITIONS:
        allowed = sorted({f"{from_status.value}->{to_status.value}" for from_status, to_status in VALID_TRANSITIONS})
        raise HTTPException(
            status_code=status.HTTP_422_UNPROCESSABLE_ENTITY,
            detail=f"Invalid status transition from {current.value} to {new.value}. Allowed transitions: {allowed}",
        )
