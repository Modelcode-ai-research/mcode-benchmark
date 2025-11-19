# Task Management API Test Suite
# Matches the bash script test coverage

# ============================================
# Test 1: Health Check
# ============================================
GET http://localhost:{{port}}/health
HTTP 200
[Asserts]
header "Content-Type" contains "application/json"
jsonpath "$.status" == "healthy"

# ============================================
# Test 2: Create Task
# ============================================
POST http://localhost:{{port}}/api/v1/tasks
Content-Type: application/json
{
    "title": "Test Task",
    "description": "Test Description",
    "priority": "high",
    "tags": ["test", "api"]
}
HTTP 201
[Captures]
task_id: jsonpath "$.id"
[Asserts]
jsonpath "$.id" exists
jsonpath "$.title" == "Test Task"

# ============================================
# Test 3: List Tasks
# ============================================
GET http://localhost:{{port}}/api/v1/tasks
HTTP 200
[Asserts]
jsonpath "$.tasks" isCollection
jsonpath "$.tasks" count >= 1

# ============================================
# Test 4: Get Single Task
# ============================================
GET http://localhost:{{port}}/api/v1/tasks/{{task_id}}
HTTP 200
[Asserts]
jsonpath "$.id" == "{{task_id}}"

# ============================================
# Test 5: Update Task
# ============================================
PUT http://localhost:{{port}}/api/v1/tasks/{{task_id}}
Content-Type: application/json
{
    "title": "Updated Task",
    "status": "in_progress"
}
HTTP 200
[Asserts]
jsonpath "$.title" == "Updated Task"
jsonpath "$.status" == "in_progress"

# ============================================
# Test 6: Update Task Status
# ============================================
PATCH http://localhost:{{port}}/api/v1/tasks/{{task_id}}/status
Content-Type: application/json
{
    "status": "completed"
}
HTTP 200
[Asserts]
jsonpath "$.status" == "completed"

# ============================================
# Test 7: Delete Task
# ============================================
DELETE http://localhost:{{port}}/api/v1/tasks/{{task_id}}
HTTP 204

# ============================================
# Test 8: Query Parameters (Create + Filter)
# ============================================
# Create a pending task
POST http://localhost:{{port}}/api/v1/tasks
Content-Type: application/json
{
    "title": "Pending Task"
}
HTTP 201

# Filter by status
GET http://localhost:{{port}}/api/v1/tasks?status=pending
HTTP 200
[Asserts]
jsonpath "$.tasks" isCollection

# ============================================
# Test 9: Error Handling - 404 Not Found
# ============================================
GET http://localhost:{{port}}/api/v1/tasks/nonexistent-id
HTTP 404

# ============================================
# Test 10: Error Handling - 400 Validation Error
# ============================================
POST http://localhost:{{port}}/api/v1/tasks
Content-Type: application/json
{}
HTTP 400
