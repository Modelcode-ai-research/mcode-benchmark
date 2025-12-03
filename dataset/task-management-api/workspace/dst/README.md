# Task Management REST API - Python Flask Implementation

This is a Python Flask translation of the Go Gin-based Task Management REST API.

## Directory Structure

```
.
├── app.py              # Main Flask application with routes and handlers
├── models.py           # Data models and types
├── task_service.py     # Business logic and task management
├── requirements.txt    # Python dependencies
└── README.md          # This file
```

## Prerequisites

- Python 3.7 or higher
- pip package manager

## Installation

```bash
pip install -r requirements.txt
```

## Running the Server

```bash
python app.py
```

**Port Configuration:**
The server reads the port from the `PORT` environment variable. If not set, it defaults to `8080`.

```bash
# Run on custom port
PORT=3000 python app.py
```

## API Endpoints

### Health Check
- `GET /health` - Server health status

### Tasks
- `GET /api/v1/tasks` - List all tasks
  - Query params: `page_size`, `page_token`, `status`, `assigned_to`, `tags`, `sort_order`
- `GET /api/v1/tasks/:id` - Get a specific task
- `POST /api/v1/tasks` - Create a new task
- `PUT /api/v1/tasks/:id` - Update a task
- `PATCH /api/v1/tasks/:id/status` - Update task status only
- `DELETE /api/v1/tasks/:id` - Delete a task

## Task Model

### Task Statuses
- `pending` - Task is pending
- `in_progress` - Task is being worked on
- `completed` - Task is completed
- `cancelled` - Task is cancelled
- `on_hold` - Task is on hold

### Task Priorities
- `low` - Low priority
- `medium` - Medium priority
- `high` - High priority
- `critical` - Critical priority

### Task Fields
```json
{
  "id": "uuid",
  "title": "string (required, 1-200 chars)",
  "description": "string",
  "status": "TaskStatus",
  "priority": "TaskPriority",
  "tags": ["string"],
  "created_by": "string",
  "assigned_to": "string (optional)",
  "created_at": "timestamp",
  "updated_at": "timestamp",
  "due_date": "timestamp (optional)",
  "completed_at": "timestamp (optional)"
}
```

## Example Usage

### Create a Task
```bash
curl -X POST http://localhost:8080/api/v1/tasks \
  -H "Content-Type: application/json" \
  -d '{
    "title": "Learn Python",
    "description": "Complete the Python Flask tutorial",
    "priority": "high",
    "tags": ["learning", "python"]
  }'
```

### List Tasks
```bash
# All tasks
curl http://localhost:8080/api/v1/tasks

# Filtered by status
curl http://localhost:8080/api/v1/tasks?status=pending

# With pagination
curl http://localhost:8080/api/v1/tasks?page_size=10&sort_order=priority_desc
```

### Update Task Status
```bash
curl -X PATCH http://localhost:8080/api/v1/tasks/{id}/status \
  -H "Content-Type: application/json" \
  -d '{"status": "in_progress"}'
```

### Delete a Task
```bash
curl -X DELETE http://localhost:8080/api/v1/tasks/{id}
```

## Features

- **Flask Framework** - Lightweight WSGI web application framework
- **In-memory Storage** - Task data stored in memory (no database required)
- **Validation** - Request validation with error handling
- **Error Handling** - Consistent error responses with status codes
- **CORS Support** - Cross-origin resource sharing enabled
- **Pagination** - Page-based pagination with tokens
- **Filtering & Sorting** - Query by status, assignee, tags; sort by various fields
- **UUID-based IDs** - Unique identifiers for all tasks
- **Thread-safe** - Uses RLock for thread-safe operations

## HTTP Status Codes

- `200 OK` - Successful GET/PUT/PATCH request
- `201 Created` - Successful POST request
- `204 No Content` - Successful DELETE request
- `400 Bad Request` - Validation error or invalid input
- `404 Not Found` - Resource not found
- `500 Internal Server Error` - Server error

## Error Response Format

```json
{
  "error": {
    "code": "ERROR_CODE",
    "message": "Human readable error message"
  }
}
```

Common error codes:
- `VALIDATION_ERROR` - Invalid input data
- `NOT_FOUND` - Resource not found
- `INTERNAL_ERROR` - Server error

## Implementation Notes

This Python Flask implementation produces identical outputs to the Go Gin version for the same inputs. Key translations include:

1. **Models** - Go structs translated to Python dataclasses with enums
2. **Service Layer** - Go's sync.RWMutex translated to Python's threading.RLock
3. **Handlers** - Gin handlers translated to Flask route decorators
4. **Error Handling** - Go error returns translated to Python exceptions
5. **JSON Serialization** - Custom to_dict() methods for proper JSON output
6. **Time Handling** - Go time.Time translated to Python datetime with UTC

## Dependencies

- **Flask 3.0.0** - Web framework
- **flask-cors 4.0.0** - CORS support
