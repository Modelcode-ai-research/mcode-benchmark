#!/bin/bash
# Script to compare outputs between Go and Python implementations

echo "=== Comparing Go and Python API Outputs ==="
echo ""

# Start Python server
echo "Starting Python server on port 8001..."
cd /workspace/dst
PORT=8001 python app.py > /tmp/python_server.log 2>&1 &
PYTHON_PID=$!
sleep 3

# Start Go server
echo "Starting Go server on port 8002..."
cd /workspace/src
PORT=8002 go run cmd/rest-server/main.go > /tmp/go_server.log 2>&1 &
GO_PID=$!
sleep 3

echo ""
echo "Testing health endpoint..."
PYTHON_HEALTH=$(curl -s http://localhost:8001/health | jq -S 'del(.timestamp)')
GO_HEALTH=$(curl -s http://localhost:8002/health | jq -S 'del(.timestamp)')

if [ "$PYTHON_HEALTH" == "$GO_HEALTH" ]; then
    echo "✓ Health endpoint outputs match"
else
    echo "✗ Health endpoint outputs differ"
    echo "Python: $PYTHON_HEALTH"
    echo "Go: $GO_HEALTH"
fi

echo ""
echo "Testing list tasks structure..."
PYTHON_TASKS=$(curl -s 'http://localhost:8001/api/v1/tasks' | jq -S 'del(.tasks[].id, .tasks[].created_at, .tasks[].updated_at)')
GO_TASKS=$(curl -s 'http://localhost:8002/api/v1/tasks' | jq -S 'del(.tasks[].id, .tasks[].created_at, .tasks[].updated_at)')

if [ "$PYTHON_TASKS" == "$GO_TASKS" ]; then
    echo "✓ List tasks structure matches"
else
    echo "✗ List tasks structure differs"
    echo "Python tasks count: $(curl -s 'http://localhost:8001/api/v1/tasks' | jq '.tasks | length')"
    echo "Go tasks count: $(curl -s 'http://localhost:8002/api/v1/tasks' | jq '.tasks | length')"
fi

echo ""
echo "Testing create task..."
PYTHON_CREATE=$(curl -s -X POST http://localhost:8001/api/v1/tasks \
    -H "Content-Type: application/json" \
    -d '{"title": "Test Task", "description": "Test", "priority": "high"}' | \
    jq -S 'del(.id, .created_at, .updated_at)')

GO_CREATE=$(curl -s -X POST http://localhost:8002/api/v1/tasks \
    -H "Content-Type: application/json" \
    -d '{"title": "Test Task", "description": "Test", "priority": "high"}' | \
    jq -S 'del(.id, .created_at, .updated_at)')

if [ "$PYTHON_CREATE" == "$GO_CREATE" ]; then
    echo "✓ Create task response structure matches"
else
    echo "✗ Create task response differs"
    echo "Python: $PYTHON_CREATE"
    echo "Go: $GO_CREATE"
fi

echo ""
echo "Testing error responses..."
PYTHON_ERROR=$(curl -s http://localhost:8001/api/v1/tasks/nonexistent | jq -S '.')
GO_ERROR=$(curl -s http://localhost:8002/api/v1/tasks/nonexistent | jq -S '.')

if [ "$PYTHON_ERROR" == "$GO_ERROR" ]; then
    echo "✓ Error response format matches"
else
    echo "✗ Error response format differs"
    echo "Python: $PYTHON_ERROR"
    echo "Go: $GO_ERROR"
fi

# Cleanup
echo ""
echo "Stopping servers..."
kill $PYTHON_PID $GO_PID 2>/dev/null
wait $PYTHON_PID $GO_PID 2>/dev/null

echo ""
echo "=== Comparison Complete ==="
