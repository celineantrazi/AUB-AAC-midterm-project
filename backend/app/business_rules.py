from datetime import date
from fastapi import HTTPException, status
from app.models import TaskPriority, TaskStatus

VALID_TRANSITIONS: frozenset[tuple[TaskStatus, TaskStatus]] = frozenset({
    (TaskStatus.TODO, TaskStatus.IN_PROGRESS),
    (TaskStatus.IN_PROGRESS, TaskStatus.DONE),
    (TaskStatus.DONE, TaskStatus.IN_PROGRESS),
})


def is_task_overdue(due_date: date, status: TaskStatus) -> bool:
    return due_date < date.today() and status != TaskStatus.DONE


def apply_overdue_priority(task) -> TaskPriority:
    if is_task_overdue(task.due_date, task.status):
        return TaskPriority.HIGH
    return task.priority


def validate_status_transition(current: TaskStatus, new: TaskStatus) -> None:
    if (current, new) not in VALID_TRANSITIONS:
        allowed = sorted({f"{from_status.value}->{to_status.value}" for from_status, to_status in VALID_TRANSITIONS})
        raise HTTPException(
            status_code=status.HTTP_422_UNPROCESSABLE_ENTITY,
            detail=f"Invalid status transition from {current.value} to {new.value}. Allowed transitions: {allowed}",
        )
