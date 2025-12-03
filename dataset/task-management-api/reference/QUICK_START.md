# Quick Start Guide

## Installation

```bash
cd /workspace/dst
pip install -r requirements.txt
```

## Running the Server

```bash
# Default port (8080)
python app.py

# Custom port
PORT=3000 python app.py
```

## Testing the API

```bash
# Health check
curl http://localhost:8080/health

# List all tasks
curl http://localhost:8080/api/v1/tasks

# Create a task
curl -X POST http://localhost:8080/api/v1/tasks \
  -H "Content-Type: application/json" \
  -d '{"title": "My Task", "description": "Task description", "priority": "high"}'

# Get a specific task
curl http://localhost:8080/api/v1/tasks/{task_id}

# Update a task
curl -X PUT http://localhost:8080/api/v1/tasks/{task_id} \
  -H "Content-Type: application/json" \
  -d '{"title": "Updated Title", "priority": "critical"}'

# Update task status
curl -X PATCH http://localhost:8080/api/v1/tasks/{task_id}/status \
  -H "Content-Type: application/json" \
  -d '{"status": "completed"}'

# Delete a task
curl -X DELETE http://localhost:8080/api/v1/tasks/{task_id}
```

## Query Parameters

```bash
# Pagination
curl "http://localhost:8080/api/v1/tasks?page_size=10&page_token=0"

# Filter by status
curl "http://localhost:8080/api/v1/tasks?status=pending"

# Filter by tags
curl "http://localhost:8080/api/v1/tasks?tags=go,api"

# Sort by priority
curl "http://localhost:8080/api/v1/tasks?sort_order=priority_desc"
```

## Files Structure

```
app.py           - Main application entry point
models.py        - Data models and types
task_service.py  - Business logic
handlers.py      - HTTP request handlers
requirements.txt - Python dependencies
```

## Requirements Met

✓ Buildable with: `pip install -r requirements.txt`
✓ Runnable with: `python app.py`
✓ Reads PORT from environment variable
✓ Produces identical outputs to Go version
✓ Build succeeds without errors
