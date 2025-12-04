"""
Data models for the Task Management API
"""
from datetime import datetime
from typing import Optional, List
from enum import Enum


class TaskStatus(str, Enum):
    """Task status enumeration"""
    PENDING = "pending"
    IN_PROGRESS = "in_progress"
    COMPLETED = "completed"
    CANCELLED = "cancelled"
    ON_HOLD = "on_hold"

    def is_valid(self) -> bool:
        """Validate if the status is valid"""
        return self in TaskStatus

    @classmethod
    def from_string(cls, value: str) -> Optional['TaskStatus']:
        """Convert string to TaskStatus"""
        try:
            return cls(value)
        except ValueError:
            return None


class TaskPriority(str, Enum):
    """Task priority enumeration"""
    LOW = "low"
    MEDIUM = "medium"
    HIGH = "high"
    CRITICAL = "critical"

    def is_valid(self) -> bool:
        """Validate if the priority is valid"""
        return self in TaskPriority

    def get_value(self) -> int:
        """Get numeric value for priority sorting"""
        priority_values = {
            TaskPriority.LOW: 1,
            TaskPriority.MEDIUM: 2,
            TaskPriority.HIGH: 3,
            TaskPriority.CRITICAL: 4
        }
        return priority_values.get(self, 2)

    @classmethod
    def from_string(cls, value: str) -> Optional['TaskPriority']:
        """Convert string to TaskPriority"""
        try:
            return cls(value)
        except ValueError:
            return None


class SortOrder(str, Enum):
    """Sort order enumeration"""
    CREATED_AT_ASC = "created_at_asc"
    CREATED_AT_DESC = "created_at_desc"
    DUE_DATE_ASC = "due_date_asc"
    DUE_DATE_DESC = "due_date_desc"
    PRIORITY_ASC = "priority_asc"
    PRIORITY_DESC = "priority_desc"


class Task:
    """Task model"""
    def __init__(
        self,
        id: str,
        title: str,
        description: str = "",
        status: TaskStatus = TaskStatus.PENDING,
        priority: TaskPriority = TaskPriority.MEDIUM,
        tags: Optional[List[str]] = None,
        created_by: str = "system",
        assigned_to: Optional[str] = None,
        created_at: Optional[datetime] = None,
        updated_at: Optional[datetime] = None,
        due_date: Optional[datetime] = None,
        completed_at: Optional[datetime] = None
    ):
        self.id = id
        self.title = title
        self.description = description
        self.status = status
        self.priority = priority
        self.tags = tags if tags is not None else []
        self.created_by = created_by
        self.assigned_to = assigned_to
        self.created_at = created_at if created_at else datetime.now()
        self.updated_at = updated_at if updated_at else datetime.now()
        self.due_date = due_date
        self.completed_at = completed_at

    def to_dict(self) -> dict:
        """Convert task to dictionary for JSON serialization"""
        result = {
            "id": self.id,
            "title": self.title,
            "description": self.description,
            "status": self.status.value,
            "priority": self.priority.value,
            "tags": self.tags,
            "created_by": self.created_by,
            "created_at": self.created_at.isoformat() if self.created_at else None,
            "updated_at": self.updated_at.isoformat() if self.updated_at else None,
        }

        # Add optional fields only if they are not None
        if self.assigned_to is not None:
            result["assigned_to"] = self.assigned_to
        if self.due_date is not None:
            result["due_date"] = self.due_date.isoformat()
        if self.completed_at is not None:
            result["completed_at"] = self.completed_at.isoformat()

        return result


class CreateTaskRequest:
    """Request model for creating a task"""
    def __init__(
        self,
        title: str,
        description: str = "",
        priority: TaskPriority = TaskPriority.MEDIUM,
        tags: Optional[List[str]] = None,
        assigned_to: Optional[str] = None,
        due_date: Optional[datetime] = None
    ):
        self.title = title
        self.description = description
        self.priority = priority
        self.tags = tags if tags is not None else []
        self.assigned_to = assigned_to
        self.due_date = due_date

    @classmethod
    def from_dict(cls, data: dict) -> 'CreateTaskRequest':
        """Create instance from dictionary"""
        priority = TaskPriority.from_string(data.get("priority", "medium"))
        if priority is None:
            priority = TaskPriority.MEDIUM

        due_date = None
        if data.get("due_date"):
            try:
                due_date = datetime.fromisoformat(data["due_date"].replace("Z", "+00:00"))
            except (ValueError, AttributeError):
                pass

        return cls(
            title=data.get("title", ""),
            description=data.get("description", ""),
            priority=priority,
            tags=data.get("tags", []),
            assigned_to=data.get("assigned_to"),
            due_date=due_date
        )


class UpdateTaskRequest:
    """Request model for updating a task"""
    def __init__(
        self,
        title: Optional[str] = None,
        description: Optional[str] = None,
        status: Optional[TaskStatus] = None,
        priority: Optional[TaskPriority] = None,
        tags: Optional[List[str]] = None,
        assigned_to: Optional[str] = None,
        due_date: Optional[datetime] = None
    ):
        self.title = title
        self.description = description
        self.status = status
        self.priority = priority
        self.tags = tags
        self.assigned_to = assigned_to
        self.due_date = due_date

    @classmethod
    def from_dict(cls, data: dict) -> 'UpdateTaskRequest':
        """Create instance from dictionary"""
        status = None
        if "status" in data:
            status = TaskStatus.from_string(data["status"])

        priority = None
        if "priority" in data:
            priority = TaskPriority.from_string(data["priority"])

        due_date = None
        if "due_date" in data and data["due_date"]:
            try:
                due_date = datetime.fromisoformat(data["due_date"].replace("Z", "+00:00"))
            except (ValueError, AttributeError):
                pass

        return cls(
            title=data.get("title"),
            description=data.get("description"),
            status=status,
            priority=priority,
            tags=data.get("tags"),
            assigned_to=data.get("assigned_to"),
            due_date=due_date
        )


class UpdateTaskStatusRequest:
    """Request model for updating task status"""
    def __init__(self, status: TaskStatus):
        self.status = status

    @classmethod
    def from_dict(cls, data: dict) -> 'UpdateTaskStatusRequest':
        """Create instance from dictionary"""
        status = TaskStatus.from_string(data.get("status", ""))
        if status is None:
            raise ValueError("Invalid or missing status")
        return cls(status=status)


class ListTasksQuery:
    """Query parameters for listing tasks"""
    def __init__(
        self,
        page_size: int = 20,
        page_token: str = "",
        status: Optional[TaskStatus] = None,
        assigned_to: str = "",
        tags: str = "",
        sort_order: Optional[SortOrder] = None
    ):
        self.page_size = max(1, min(page_size, 100))  # Clamp between 1 and 100
        self.page_token = page_token
        self.status = status
        self.assigned_to = assigned_to
        self.tags = tags
        self.sort_order = sort_order

    @classmethod
    def from_request(cls, args: dict) -> 'ListTasksQuery':
        """Create instance from request arguments"""
        page_size = int(args.get("page_size", 20))
        page_token = args.get("page_token", "")

        status = None
        if args.get("status"):
            status = TaskStatus.from_string(args["status"])

        assigned_to = args.get("assigned_to", "")
        tags = args.get("tags", "")

        sort_order = None
        if args.get("sort_order"):
            try:
                sort_order = SortOrder(args["sort_order"])
            except ValueError:
                pass

        return cls(
            page_size=page_size,
            page_token=page_token,
            status=status,
            assigned_to=assigned_to,
            tags=tags,
            sort_order=sort_order
        )


class ListTasksResponse:
    """Response model for listing tasks"""
    def __init__(
        self,
        tasks: List[Task],
        next_page_token: str = "",
        total_count: int = 0
    ):
        self.tasks = tasks
        self.next_page_token = next_page_token
        self.total_count = total_count

    def to_dict(self) -> dict:
        """Convert to dictionary for JSON serialization"""
        result = {
            "tasks": [task.to_dict() for task in self.tasks],
            "total_count": self.total_count
        }
        if self.next_page_token:
            result["next_page_token"] = self.next_page_token
        return result


class ErrorDetail:
    """Error detail model"""
    def __init__(self, code: str, message: str, details=None):
        self.code = code
        self.message = message
        self.details = details

    def to_dict(self) -> dict:
        """Convert to dictionary for JSON serialization"""
        result = {
            "code": self.code,
            "message": self.message
        }
        if self.details is not None:
            result["details"] = self.details
        return result


class ErrorResponse:
    """Error response model"""
    def __init__(self, error: ErrorDetail):
        self.error = error

    def to_dict(self) -> dict:
        """Convert to dictionary for JSON serialization"""
        return {
            "error": self.error.to_dict()
        }
