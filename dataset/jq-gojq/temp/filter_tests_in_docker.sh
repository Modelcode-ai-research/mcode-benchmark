#!/bin/bash
# Build binaries and filter tests - all in Docker

echo "Building Docker image if needed..."
docker build -t jq-gojq-dev -f Dockerfile.dev .

echo ""
echo "Running test filtering in Docker..."
docker run --rm \
  -v "$(pwd)/workspace:/workspace" \
  -v "$(pwd)/parse_and_filter_tests.py:/parse_and_filter_tests.py" \
  -v "$(pwd)/tests:/tests" \
  -w / \
  jq-gojq-dev \
  bash -c "
    echo 'Building jq...'
    cd /workspace/src
    autoreconf -i && ./configure --with-oniguruma=builtin && make -j4
    echo ''
    echo 'Building gojq...'
    cd /workspace/dst
    go mod download && go build -o gojq ./cmd/gojq
    echo ''
    echo 'Filtering tests...'
    cd /
    python3 parse_and_filter_tests.py
  "

echo ""
echo "Done! Check tests/test_jq_comprehensive.py"
