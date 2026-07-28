from datetime import date, datetime
from enum import Enum
from typing import Optional

from pydantic import BaseModel, ConfigDict, field_validator, model_validator


class TaskStatus(str, Enum):
    TODO = "ToDo"
    IN_PROGRESS = "InProgress"
    DONE = "Done"


class TaskPriority(str, Enum):
    LOW = "Low"
    MEDIUM = "Medium"
    HIGH = "High"


def _validate_title(value: str) -> str:
    stripped = value.strip()
    if not stripped:
        raise ValueError("title must not be blank")
    if len(stripped) > 200:
        raise ValueError("title must be at most 200 characters")
    return stripped


class TaskCreate(BaseModel):
    model_config = ConfigDict(extra="forbid")

    title: str
    description: Optional[str] = ""
    due_date: date
    status: TaskStatus = TaskStatus.TODO
    priority: TaskPriority = TaskPriority.MEDIUM
    assignee: Optional[str] = None

    @field_validator("title")
    @classmethod
    def validate_title(cls, value: str) -> str:
        """Validate and normalize a task title.

        Args:
            cls: Model class performing the validation.
            value: Title supplied for the task.

        Returns:
            str: The title with surrounding whitespace removed.

        Raises:
            ValueError: If the title is blank or exceeds 200 characters
                after surrounding whitespace is removed.
        """
        return _validate_title(value)


class TaskUpdate(BaseModel):
    model_config = ConfigDict(extra="forbid")

    title: Optional[str] = None
    description: Optional[str] = None
    due_date: Optional[date] = None
    status: Optional[TaskStatus] = None
    priority: Optional[TaskPriority] = None
    assignee: Optional[str] = None

    @field_validator("title")
    @classmethod
    def validate_title(cls, value: Optional[str]) -> Optional[str]:
        """Validate and normalize an optional task title.

        Args:
            cls: Model class performing the validation.
            value: Updated title, or None when no title value is supplied.

        Returns:
            Optional[str]: None when the input is None; otherwise the title
            with surrounding whitespace removed.

        Raises:
            ValueError: If a supplied title is blank or exceeds 200
                characters after surrounding whitespace is removed.
        """
        if value is None:
            return value
        return _validate_title(value)

    @model_validator(mode="after")
    def validate_due_date_not_null(self) -> "TaskUpdate":
        """Reject an explicitly null due date.

        Args:
            self: Task update model being validated.

        Returns:
            TaskUpdate: The validated task update model.

        Raises:
            ValueError: If ``due_date`` was explicitly supplied as None.
        """
        if "due_date" in self.model_fields_set and self.due_date is None:
            raise ValueError("due_date cannot be null")
        return self


class TaskResponse(BaseModel):
    model_config = ConfigDict(extra="forbid")

    id: str
    title: str
    description: str
    due_date: date
    status: TaskStatus
    priority: TaskPriority
    assignee: Optional[str]
    created_at: datetime
    updated_at: datetime
    is_overdue: bool
