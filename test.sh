#!/bin/bash

# Color codes for output
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
BLUE='\033[0;34m'
NC='\033[0m' # No Color

# Exit on error
set -e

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

# Function to cleanup containers
cleanup_container() {
    local container_name=$1
    if docker ps -a --format '{{.Names}}' | grep -q "^${container_name}$"; then
        print_info "Stopping and removing container: ${container_name}"
        docker stop ${container_name} > /dev/null 2>&1 || true
        docker rm ${container_name} > /dev/null 2>&1 || true
    fi
}

# Check if Hurl is installed
if ! command -v hurl &> /dev/null; then
    print_error "Hurl is not installed. Please install it first."
    echo "Installation instructions: https://hurl.dev/docs/installation.html"
    exit 1
fi

print_info "Starting API testing workflow..."
echo ""

# Cleanup any existing containers
cleanup_container "py-api"
cleanup_container "java-api"

# Test results tracking
PYTHON_TEST_RESULT=0
JAVA_TEST_RESULT=0

# ============================================
# Test Python API
# ============================================
print_info "================================================"
print_info "Testing Python (Flask) API"
print_info "================================================"

print_info "Building Python Docker image..."
docker build -t py-api -f workspace/python_api/Dockerfile workspace/python_api

print_info "Starting Python API container on port 3000..."
docker run -p 3000:3000 --name py-api -d py-api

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

print_info "Stopping Python API container..."
cleanup_container "py-api"

echo ""

# ============================================
# Test Java API
# ============================================
print_info "================================================"
print_info "Testing Java (Spring Boot) API"
print_info "================================================"

print_info "Building Java Docker image (this may take a while)..."
docker build -t java-api -f workspace/java_api/Dockerfile workspace/java_api

print_info "Starting Java API container on port 3000..."
docker run -p 3000:3000 --name java-api -d java-api

print_info "Waiting for Java API to be ready..."
sleep 10

print_info "Running Hurl tests against Java API..."
if hurl tests/api_test.hurl --test; then
    print_success "Java API tests passed!"
    JAVA_TEST_RESULT=0
else
    print_error "Java API tests failed!"
    JAVA_TEST_RESULT=1
fi

print_info "Stopping Java API container..."
cleanup_container "java-api"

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

# Exit with error if any tests failed
if [ $PYTHON_TEST_RESULT -ne 0 ] || [ $JAVA_TEST_RESULT -ne 0 ]; then
    print_error "Some tests failed!"
    exit 1
else
    print_success "All tests passed!"
    exit 0
fi
