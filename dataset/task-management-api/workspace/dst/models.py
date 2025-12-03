from datetime import datetime
from typing import Optional, List
from enum import Enum
from dataclasses import dataclass, field, asdict


class TaskStatus(str, Enum):
    PENDING = "pending"
    IN_PROGRESS = "in_progress"
    COMPLETED = "completed"
    CANCELLED = "cancelled"
    ON_HOLD = "on_hold"

    def is_valid(self) -> bool:
        return self in TaskStatus


class TaskPriority(str, Enum):
    LOW = "low"
    MEDIUM = "medium"
    HIGH = "high"
    CRITICAL = "critical"

    def is_valid(self) -> bool:
        return self in TaskPriority

    def get_value(self) -> int:
        priority_map = {
            TaskPriority.LOW: 1,
            TaskPriority.MEDIUM: 2,
            TaskPriority.HIGH: 3,
            TaskPriority.CRITICAL: 4
        }
        return priority_map.get(self, 2)


class SortOrder(str, Enum):
    CREATED_AT_ASC = "created_at_asc"
    CREATED_AT_DESC = "created_at_desc"
    DUE_DATE_ASC = "due_date_asc"
    DUE_DATE_DESC = "due_date_desc"
    PRIORITY_ASC = "priority_asc"
    PRIORITY_DESC = "priority_desc"


@dataclass
class Task:
    id: str
    title: str
    description: str
    status: TaskStatus
    priority: TaskPriority
    tags: List[str]
    created_by: str
    assigned_to: Optional[str]
    created_at: datetime
    updated_at: datetime
    due_date: Optional[datetime]
    completed_at: Optional[datetime]

    def to_dict(self):
        result = {
            "id": self.id,
            "title": self.title,
            "description": self.description,
            "status": self.status.value,
            "priority": self.priority.value,
            "tags": self.tags,
            "created_by": self.created_by,
            "created_at": self.created_at.isoformat(),
            "updated_at": self.updated_at.isoformat(),
        }
        if self.assigned_to is not None:
            result["assigned_to"] = self.assigned_to
        if self.due_date is not None:
            result["due_date"] = self.due_date.isoformat()
        if self.completed_at is not None:
            result["completed_at"] = self.completed_at.isoformat()
        return result


@dataclass
class CreateTaskRequest:
    title: str
    description: str = ""
    priority: TaskPriority = TaskPriority.MEDIUM
    tags: List[str] = field(default_factory=list)
    assigned_to: Optional[str] = None
    due_date: Optional[datetime] = None


@dataclass
class UpdateTaskRequest:
    title: Optional[str] = None
    description: Optional[str] = None
    status: Optional[TaskStatus] = None
    priority: Optional[TaskPriority] = None
    tags: Optional[List[str]] = None
    assigned_to: Optional[str] = None
    due_date: Optional[datetime] = None


@dataclass
class UpdateTaskStatusRequest:
    status: TaskStatus


@dataclass
class ListTasksQuery:
    page_size: int = 20
    page_token: str = ""
    status: Optional[TaskStatus] = None
    assigned_to: str = ""
    tags: str = ""
    sort_order: Optional[SortOrder] = None


@dataclass
class ListTasksResponse:
    tasks: List[Task]
    next_page_token: str
    total_count: int

    def to_dict(self):
        result = {
            "tasks": [task.to_dict() for task in self.tasks],
            "total_count": self.total_count
        }
        if self.next_page_token:
            result["next_page_token"] = self.next_page_token
        return result


@dataclass
class ErrorDetail:
    code: str
    message: str
    details: Optional[dict] = None

    def to_dict(self):
        result = {
            "code": self.code,
            "message": self.message
        }
        if self.details is not None:
            result["details"] = self.details
        return result


@dataclass
class ErrorResponse:
    error: ErrorDetail

    def to_dict(self):
        return {
            "error": self.error.to_dict()
        }
