#!/bin/bash
# Start interactive Docker shell for a benchmark instance
# Usage: ./dev.sh <benchmark-name>

if [ -z "$1" ]; then
    echo "Usage: ./dev.sh <benchmark-name>"
    echo "Available: $(ls dataset/)"
    exit 1
fi

cd "dataset/$1" || exit 1
docker-compose -f docker-compose.dev.yml up -d --build
docker-compose -f docker-compose.dev.yml exec dev bash
docker-compose -f docker-compose.dev.yml down
