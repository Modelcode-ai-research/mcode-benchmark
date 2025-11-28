#!/bin/bash
# Generate comprehensive tests by filtering jq.test through both implementations

echo "=========================================="
echo "Generating Comprehensive Test Suite"
echo "=========================================="
echo ""

# First, run the regular test to build both binaries
echo "Step 1: Building binaries..."
python3 test.py --test both

echo ""
echo "Step 2: Extracting binaries from Docker container..."
# The test.py script creates a temp workspace with built binaries
# We'll use docker to run our filter script

# Start a container with our image
docker run --rm -v "$(pwd)/workspace:/workspace" -v "$(pwd):/host" -w /workspace jq-gojq-dev bash -c "
cd /workspace/src && autoreconf -i && ./configure --with-oniguruma=builtin && make -j4 && \
cd /workspace/dst && go mod download && go build -o gojq ./cmd/gojq && \
cd /host && python3 parse_and_filter_tests.py
"

echo ""
echo "Done! Check tests/test_jq_comprehensive.py"
