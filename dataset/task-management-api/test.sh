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

# Function to read YAML config using Python
read_config() {
    python3 -c "
import yaml
import sys
with open('benchmark.yml') as f:
    config = yaml.safe_load(f)
keys = '$1'.split('.')
value = config
for key in keys:
    value = value[key]
print(value)
"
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

# Check if benchmark.yml exists
if [ ! -f "benchmark.yml" ]; then
    print_error "benchmark.yml not found!"
    exit 1
fi

# Check if Python3 and PyYAML are available
if ! command -v python3 &> /dev/null; then
    print_error "Python3 is not installed. Please install it first."
    exit 1
fi

if ! python3 -c "import yaml" &> /dev/null; then
    print_error "PyYAML is not installed. Please install it: pip3 install pyyaml"
    exit 1
fi

# Check if Hurl is installed
if ! command -v hurl &> /dev/null; then
    print_error "Hurl is not installed. Please install it first."
    echo "Installation instructions: https://hurl.dev/docs/installation.html"
    exit 1
fi

# Read configuration from benchmark.yml
print_info "Reading benchmark configuration..."
BENCHMARK_NAME=$(read_config "benchmark.name")
SOURCE_LANG=$(read_config "source.language")
TARGET_LANG=$(read_config "destination.language")

SRC_BUILD_CMD=$(read_config "source.build_cmd")
SRC_RUN_CMD=$(read_config "source.run_cmd")
SRC_PORT=$(read_config "source.port")
SRC_PORT_ENV=$(read_config "source.port_env_var")
SRC_WAIT=$(read_config "source.startup_wait")

DST_BUILD_CMD=$(read_config "destination.build_cmd")
DST_RUN_CMD=$(read_config "destination.run_cmd")
DST_PORT=$(read_config "destination.port")
DST_PORT_ENV=$(read_config "destination.port_env_var")
DST_WAIT=$(read_config "destination.startup_wait")

TEST_TOOL=$(read_config "testing.tool")
TEST_DIR=$(read_config "testing.test_dir")

print_success "Configuration loaded: $BENCHMARK_NAME ($SOURCE_LANG → $TARGET_LANG)"
echo ""

print_info "Starting API testing workflow..."
echo ""

# Copy tests into workspace temporarily
print_info "Copying tests to workspace..."
cp -r $TEST_DIR workspace/tests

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
# Test Source API
# ============================================
print_info "================================================"
print_info "Testing Source ($SOURCE_LANG) API"
print_info "================================================"

print_info "Building $SOURCE_LANG application..."
if docker-compose -f docker-compose.dev.yml exec dev bash -c "cd src && $SRC_BUILD_CMD"; then
    print_success "$SOURCE_LANG build succeeded!"
else
    print_error "$SOURCE_LANG build failed!"
    exit 1
fi

print_info "Starting $SOURCE_LANG API on port $SRC_PORT..."
docker-compose -f docker-compose.dev.yml exec -d dev bash -c "cd src && nohup sh -c '$SRC_PORT_ENV=$SRC_PORT $SRC_RUN_CMD' > /tmp/src.log 2>&1 < /dev/null &"

print_info "Waiting for $SOURCE_LANG API to be ready..."
sleep $SRC_WAIT

print_info "Running Hurl tests against $SOURCE_LANG API..."
if hurl --variable port=$SRC_PORT tests/api_test.hurl --test; then
    print_success "$SOURCE_LANG API tests passed!"
    PYTHON_TEST_RESULT=0
else
    print_error "$SOURCE_LANG API tests failed!"
    PYTHON_TEST_RESULT=1
fi

print_info "Stopping $SOURCE_LANG API..."
docker-compose -f docker-compose.dev.yml exec dev pkill -f "$SRC_RUN_CMD" > /dev/null 2>&1 || true

echo ""

# ============================================
# Test Destination API
# ============================================
print_info "================================================"
print_info "Testing Destination ($TARGET_LANG) API"
print_info "================================================"

print_info "Building $TARGET_LANG application..."
if docker-compose -f docker-compose.dev.yml exec dev bash -c "cd dst && $DST_BUILD_CMD"; then
    print_success "$TARGET_LANG build succeeded!"
    JAVA_BUILD_SUCCESS=1
else
    print_error "$TARGET_LANG build failed!"
    JAVA_BUILD_SUCCESS=0
fi

# Only run tests if build succeeded
if [ $JAVA_BUILD_SUCCESS -eq 1 ]; then
    print_info "Starting $TARGET_LANG API on port $DST_PORT..."
    docker-compose -f docker-compose.dev.yml exec -d dev bash -c "cd dst && nohup sh -c '$DST_PORT_ENV=$DST_PORT $DST_RUN_CMD' > /tmp/dst.log 2>&1 < /dev/null &"

    print_info "Waiting for $TARGET_LANG API to be ready..."
    sleep $DST_WAIT

    print_info "Running Hurl tests against $TARGET_LANG API..."

    # Capture Hurl output to calculate pass rate
    HURL_OUTPUT=$(hurl --variable port=$DST_PORT tests/api_test.hurl --test 2>&1)
    HURL_EXIT_CODE=$?

    echo "$HURL_OUTPUT"

    # Parse test results to calculate pass rate
    if echo "$HURL_OUTPUT" | grep -q "Executed requests:"; then
        # Extract total tests from "Executed requests: 6"
        TOTAL_TESTS=$(echo "$HURL_OUTPUT" | grep "Executed requests:" | grep -o "[0-9]\+" | head -1)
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
        print_success "$TARGET_LANG API tests passed!"
        JAVA_TEST_RESULT=0
    else
        print_error "$TARGET_LANG API tests failed!"
        JAVA_TEST_RESULT=1
    fi
else
    print_warning "Skipping $TARGET_LANG API tests due to build failure"
    JAVA_TEST_RESULT=1
    JAVA_PASS_RATE=0.0
fi

print_info "Stopping $TARGET_LANG API..."
docker-compose -f docker-compose.dev.yml exec dev pkill -f "$DST_RUN_CMD" > /dev/null 2>&1 || true

# ============================================
# Summary
# ============================================
echo ""
print_info "================================================"
print_info "Test Summary"
print_info "================================================"

if [ $PYTHON_TEST_RESULT -eq 0 ]; then
    print_success "Source ($SOURCE_LANG) API: PASSED ✓"
else
    print_error "Source ($SOURCE_LANG) API: FAILED ✗"
fi

if [ $JAVA_TEST_RESULT -eq 0 ]; then
    print_success "Destination ($TARGET_LANG) API: PASSED ✓"
else
    print_error "Destination ($TARGET_LANG) API: FAILED ✗"
fi

echo ""

# ============================================
# Metrics Output (for dst app)
# ============================================
print_info "================================================"
print_info "Metrics (Destination/$TARGET_LANG app)"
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
