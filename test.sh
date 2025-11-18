#!/bin/bash

# Color codes for output
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
BLUE='\033[0;34m'
NC='\033[0m' # No Color

# Function to print colored output
print_info() {
    echo -e "${BLUE}[INFO]${NC} $1"
}

print_success() {
    echo -e "${GREEN}[SUCCESS]${NC} $1"
}

print_error() {
    echo -e "${RED}[ERROR]${NC} $1"
}

print_warning() {
    echo -e "${YELLOW}[WARNING]${NC} $1"
}

# Function to cleanup
cleanup() {
    print_info "Cleaning up..."

    # Stop dev container
    docker-compose -f docker-compose.dev.yml down > /dev/null 2>&1 || true

    # Remove copied tests from workspace
    if [ -d "workspace/tests" ]; then
        rm -rf workspace/tests
        print_info "Removed workspace/tests/"
    fi
}

# Set up trap to cleanup on exit
trap cleanup EXIT

# Check if Hurl is installed
if ! command -v hurl &> /dev/null; then
    print_error "Hurl is not installed. Please install it first."
    echo "Installation instructions: https://hurl.dev/docs/installation.html"
    exit 1
fi

print_info "Starting API testing workflow..."
echo ""

# Copy tests into workspace temporarily
print_info "Copying tests to workspace..."
cp -r tests workspace/tests

# Start dev container
print_info "Starting dev container..."
docker-compose -f docker-compose.dev.yml up -d
sleep 2

# Test results tracking
PYTHON_TEST_RESULT=0
JAVA_TEST_RESULT=0
JAVA_BUILD_SUCCESS=0
JAVA_PASS_RATE=0.0

# ============================================
# Test Python API
# ============================================
print_info "================================================"
print_info "Testing Python (Flask) API"
print_info "================================================"

print_info "Starting Python API on port 3000..."
docker-compose -f docker-compose.dev.yml exec -d dev bash -c "cd src && python app.py"

print_info "Waiting for Python API to be ready..."
sleep 3

print_info "Running Hurl tests against Python API..."
if hurl tests/api_test.hurl --test; then
    print_success "Python API tests passed!"
    PYTHON_TEST_RESULT=0
else
    print_error "Python API tests failed!"
    PYTHON_TEST_RESULT=1
fi

print_info "Stopping Python API..."
docker-compose -f docker-compose.dev.yml exec dev pkill -f "python app.py" > /dev/null 2>&1 || true

echo ""

# ============================================
# Test Java API
# ============================================
print_info "================================================"
print_info "Testing Java (Spring Boot) API"
print_info "================================================"

print_info "Building Java application..."
if docker-compose -f docker-compose.dev.yml exec dev bash -c "cd dst && mvn clean package -q"; then
    print_success "Java build succeeded!"
    JAVA_BUILD_SUCCESS=1
else
    print_error "Java build failed!"
    JAVA_BUILD_SUCCESS=0
fi

# Only run tests if build succeeded
if [ $JAVA_BUILD_SUCCESS -eq 1 ]; then
    print_info "Starting Java API on port 3000..."
    docker-compose -f docker-compose.dev.yml exec -d dev bash -c "cd dst && java -jar target/*.jar"

    print_info "Waiting for Java API to be ready..."
    sleep 8

    print_info "Running Hurl tests against Java API..."

    # Capture Hurl output to calculate pass rate
    HURL_OUTPUT=$(hurl tests/api_test.hurl --test 2>&1)
    HURL_EXIT_CODE=$?

    echo "$HURL_OUTPUT"

    # Parse test results to calculate pass rate
    if echo "$HURL_OUTPUT" | grep -q "Executed"; then
        # Extract total tests (macOS-compatible grep)
        TOTAL_TESTS=$(echo "$HURL_OUTPUT" | grep -o "Executed [0-9]*" | grep -o "[0-9]*$" | head -1)
        TOTAL_TESTS=${TOTAL_TESTS:-0}

        # Hurl output doesn't directly show passed count, so we infer from exit code and output
        # If exit code is 0, all tests passed
        if [ $HURL_EXIT_CODE -eq 0 ]; then
            PASSED_TESTS=$TOTAL_TESTS
        else
            # Try to count failures
            FAILED_TESTS=$(echo "$HURL_OUTPUT" | grep -c "error:" || echo "0")
            PASSED_TESTS=$((TOTAL_TESTS - FAILED_TESTS))
            # Ensure passed tests is not negative
            if [ $PASSED_TESTS -lt 0 ]; then
                PASSED_TESTS=0
            fi
        fi

        if [ $TOTAL_TESTS -gt 0 ]; then
            JAVA_PASS_RATE=$(awk "BEGIN {printf \"%.2f\", $PASSED_TESTS / $TOTAL_TESTS}")
        else
            JAVA_PASS_RATE=0.0
        fi
    else
        JAVA_PASS_RATE=0.0
    fi

    if [ $HURL_EXIT_CODE -eq 0 ]; then
        print_success "Java API tests passed!"
        JAVA_TEST_RESULT=0
    else
        print_error "Java API tests failed!"
        JAVA_TEST_RESULT=1
    fi
else
    print_warning "Skipping Java API tests due to build failure"
    JAVA_TEST_RESULT=1
    JAVA_PASS_RATE=0.0
fi

print_info "Stopping Java API..."
docker-compose -f docker-compose.dev.yml exec dev pkill -f "java -jar" > /dev/null 2>&1 || true

# ============================================
# Summary
# ============================================
echo ""
print_info "================================================"
print_info "Test Summary"
print_info "================================================"

if [ $PYTHON_TEST_RESULT -eq 0 ]; then
    print_success "Python API: PASSED ✓"
else
    print_error "Python API: FAILED ✗"
fi

if [ $JAVA_TEST_RESULT -eq 0 ]; then
    print_success "Java API: PASSED ✓"
else
    print_error "Java API: FAILED ✗"
fi

echo ""

# ============================================
# Metrics Output (for dst/Java app)
# ============================================
print_info "================================================"
print_info "Metrics (Java/dst app)"
print_info "================================================"
echo "Build Success: $JAVA_BUILD_SUCCESS"
echo "Pass Rate: $JAVA_PASS_RATE"
echo ""

# Exit with error if any tests failed
if [ $PYTHON_TEST_RESULT -ne 0 ] || [ $JAVA_TEST_RESULT -ne 0 ]; then
    print_error "Some tests failed!"
    exit 1
else
    print_success "All tests passed!"
    exit 0
fi
