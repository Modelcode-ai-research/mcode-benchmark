"""
Task service for managing task operations
"""
import uuid
import threading
from datetime import datetime
from typing import Dict, List, Optional

from models import (
    Task, TaskStatus, TaskPriority, SortOrder,
    CreateTaskRequest, UpdateTaskRequest,
    ListTasksQuery, ListTasksResponse
)


class TaskService:
    """Service for task management operations"""

    def __init__(self):
        self.tasks: Dict[str, Task] = {}
        self.lock = threading.RLock()
        self.initialize_sample_data()

    def initialize_sample_data(self):
        """Create sample tasks for testing"""
        sample_tasks = [
            CreateTaskRequest(
                title="Implement Go REST API",
                description="Create REST API with Gin framework",
                priority=TaskPriority.HIGH,
                tags=["go", "rest", "api"]
            ),
            CreateTaskRequest(
                title="Add gRPC support",
                description="Implement gRPC server with native Go support",
                priority=TaskPriority.MEDIUM,
                tags=["go", "grpc", "protobuf"]
            )
        ]

        for req in sample_tasks:
            self.create_task(req)

    def list_tasks(self, query: ListTasksQuery) -> ListTasksResponse:
        """List tasks with filtering, sorting, and pagination"""
        with self.lock:
            # Convert map to list for filtering and sorting
            tasks = list(self.tasks.values())

            # Apply filters
            tasks = self._filter_tasks(tasks, query)

            # Apply sorting
            self._sort_tasks(tasks, query.sort_order)

            # Apply pagination
            total_count = len(tasks)
            page_size = query.page_size
            if page_size <= 0:
                page_size = 20
            if page_size > 100:
                page_size = 100

            start_index = 0
            if query.page_token:
                try:
                    start_index = int(query.page_token)
                except ValueError:
                    start_index = 0

            end_index = start_index + page_size
            if end_index > total_count:
                end_index = total_count

            paginated_tasks = []
            if start_index < total_count:
                paginated_tasks = tasks[start_index:end_index]

            next_page_token = ""
            if end_index < total_count:
                next_page_token = str(end_index)

            return ListTasksResponse(
                tasks=paginated_tasks,
                next_page_token=next_page_token,
                total_count=total_count
            )

    def get_task(self, task_id: str) -> Optional[Task]:
        """Retrieve a task by ID"""
        with self.lock:
            return self.tasks.get(task_id)

    def create_task(self, req: CreateTaskRequest) -> Task:
        """Create a new task"""
        with self.lock:
            now = datetime.now()
            task = Task(
                id=str(uuid.uuid4()),
                title=req.title,
                description=req.description,
                status=TaskStatus.PENDING,
                priority=req.priority if req.priority else TaskPriority.MEDIUM,
                tags=req.tags if req.tags else [],
                created_by="system",
                assigned_to=req.assigned_to,
                created_at=now,
                updated_at=now,
                due_date=req.due_date
            )

            # Set default priority if not specified
            if not task.priority:
                task.priority = TaskPriority.MEDIUM

            # Validate priority
            if not task.priority.is_valid():
                raise ValueError(f"invalid priority: {task.priority}")

            # Initialize empty tags if None
            if task.tags is None:
                task.tags = []

            self.tasks[task.id] = task
            return task

    def update_task(self, task_id: str, req: UpdateTaskRequest) -> Optional[Task]:
        """Update an existing task"""
        with self.lock:
            task = self.tasks.get(task_id)
            if not task:
                raise ValueError(f"task with ID {task_id} not found")

            # Update fields if provided
            if req.title is not None:
                task.title = req.title
            if req.description is not None:
                task.description = req.description
            if req.status is not None:
                if not req.status.is_valid():
                    raise ValueError(f"invalid status: {req.status}")
                task.status = req.status

                # Set completed time if status changes to completed
                if task.status == TaskStatus.COMPLETED and task.completed_at is None:
                    task.completed_at = datetime.now()

            if req.priority is not None:
                if not req.priority.is_valid():
                    raise ValueError(f"invalid priority: {req.priority}")
                task.priority = req.priority

            if req.tags is not None:
                task.tags = req.tags

            if req.assigned_to is not None:
                task.assigned_to = req.assigned_to

            if req.due_date is not None:
                task.due_date = req.due_date

            task.updated_at = datetime.now()
            return task

    def update_task_status(self, task_id: str, status: TaskStatus) -> Optional[Task]:
        """Update the status of a task"""
        return self.update_task(task_id, UpdateTaskRequest(status=status))

    def delete_task(self, task_id: str) -> bool:
        """Delete a task by ID"""
        with self.lock:
            if task_id not in self.tasks:
                raise ValueError(f"task with ID {task_id} not found")
            del self.tasks[task_id]
            return True

    def _filter_tasks(self, tasks: List[Task], query: ListTasksQuery) -> List[Task]:
        """Apply filters to the task list"""
        filtered = []

        for task in tasks:
            # Filter by status
            if query.status and task.status != query.status:
                continue

            # Filter by assigned user
            if query.assigned_to:
                if task.assigned_to is None or task.assigned_to != query.assigned_to:
                    continue

            # Filter by tags
            if query.tags:
                tags = [tag.strip() for tag in query.tags.split(",")]
                has_all_tags = True
                for tag in tags:
                    if tag not in task.tags:
                        has_all_tags = False
                        break
                if not has_all_tags:
                    continue

            filtered.append(task)

        return filtered

    def _sort_tasks(self, tasks: List[Task], order: Optional[SortOrder]):
        """Sort tasks based on the specified order"""
        if order == SortOrder.CREATED_AT_ASC:
            tasks.sort(key=lambda t: t.created_at)
        elif order == SortOrder.CREATED_AT_DESC:
            tasks.sort(key=lambda t: t.created_at, reverse=True)
        elif order == SortOrder.DUE_DATE_ASC:
            tasks.sort(key=lambda t: (t.due_date is None, t.due_date))
        elif order == SortOrder.DUE_DATE_DESC:
            tasks.sort(key=lambda t: (t.due_date is None, t.due_date), reverse=True)
        elif order == SortOrder.PRIORITY_ASC:
            tasks.sort(key=lambda t: t.priority.get_value())
        elif order == SortOrder.PRIORITY_DESC:
            tasks.sort(key=lambda t: t.priority.get_value(), reverse=True)
