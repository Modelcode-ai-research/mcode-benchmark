#!/bin/bash
# Test script to verify the build and run process

echo "=== Testing Build Process ==="
cd /workspace/dst

echo "Step 1: Installing dependencies with pip install -r requirements.txt"
pip install -r requirements.txt > /tmp/pip_install.log 2>&1
if [ $? -eq 0 ]; then
    echo "✓ Dependencies installed successfully"
else
    echo "✗ Failed to install dependencies"
    cat /tmp/pip_install.log
    exit 1
fi

echo ""
echo "Step 2: Testing application startup with python app.py"
# Start the app in background
PORT=8888 python app.py > /tmp/app.log 2>&1 &
APP_PID=$!

# Wait for app to start
sleep 3

# Test if app is running
if kill -0 $APP_PID 2>/dev/null; then
    echo "✓ Application started successfully on port 8888"

    # Test health endpoint
    echo ""
    echo "Step 3: Testing API endpoints"
    HEALTH_RESPONSE=$(curl -s http://localhost:8888/health)
    if echo "$HEALTH_RESPONSE" | grep -q "healthy"; then
        echo "✓ Health check endpoint working"
    else
        echo "✗ Health check failed"
        kill $APP_PID
        exit 1
    fi

    # Test list tasks endpoint
    TASKS_RESPONSE=$(curl -s http://localhost:8888/api/v1/tasks)
    if echo "$TASKS_RESPONSE" | grep -q "tasks"; then
        echo "✓ List tasks endpoint working"
    else
        echo "✗ List tasks failed"
        kill $APP_PID
        exit 1
    fi

    # Stop the app
    kill $APP_PID
    echo ""
    echo "✓ All tests passed!"
    echo ""
    echo "Build verification complete. The application:"
    echo "  - Can be built with: pip install -r requirements.txt"
    echo "  - Can be run with: python app.py"
    echo "  - Reads the PORT environment variable"
    echo "  - Produces correct API responses"
else
    echo "✗ Application failed to start"
    cat /tmp/app.log
    exit 1
fi
