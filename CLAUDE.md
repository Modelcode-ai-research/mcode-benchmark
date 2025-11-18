# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Project Overview

This repository contains dual implementations of a simple "Hello" REST API:
- **Python implementation**: Flask-based API in `workspace/python_api/`
- **Java implementation**: Spring Boot-based API in `workspace/java_api/`

Both implementations expose a single GET endpoint at `/` that returns `{"message": "Hello {name}!"}`, where `{name}` defaults to "World" if not provided. The implementations must produce identical outputs for the same inputs.

## Directory Structure

```
.
├── workspace/              # Mounted in dev container at /workspace
│   ├── python_api/        # Flask implementation
│   └── java_api/          # Spring Boot implementation
├── Dockerfile.dev         # Dev environment image definition
├── docker-compose.dev.yml # Dev environment orchestration
├── test.sh                # Integration test script
├── tests/                 # Hurl test suite
└── CLAUDE.md              # This file
```

**Note**: Only the `workspace/` directory is mounted inside the dev container. Other files (Docker configs, tests, etc.) remain outside the container.

## Architecture

### Python API (workspace/python_api/)
- **Framework**: Flask
- **Entry point**: `app.py`
- **Server**: Flask development server
- **Port**: 3000
- **Key behavior**: Uses `name.strip()` to trim whitespace from the name parameter

### Java API (workspace/java_api/)
- **Framework**: Spring Boot 3.2.0
- **Java version**: 17
- **Build tool**: Maven
- **Structure**:
  - Main application: `src/main/java/com/example/helloapi/HelloApiApplication.java`
  - Controller: `src/main/java/com/example/helloapi/HelloController.java`
  - Config: `src/main/resources/application.properties` (sets `server.port=3000`)
- **Key behavior**: Uses `name.strip()` to match Python's behavior

## Development Commands

### Development Environment (Recommended)

For developing both Python and Java implementations in a consistent containerized environment:

**Start the dev container:**
```bash
docker-compose -f docker-compose.dev.yml up -d
```

**Enter the container:**
```bash
docker-compose -f docker-compose.dev.yml exec dev bash
```

**Inside the container**, you have access to:
- Python 3.10 with Flask
- Java 17 JDK with Maven
- Hurl for testing
- Node.js 20.x with npm
- Claude Code CLI
- All source code mounted at `/workspace`

**Stop the dev container:**
```bash
docker-compose -f docker-compose.dev.yml down
```

The dev environment includes both runtimes and all necessary tools pre-installed. Your local files are mounted into the container, so changes made inside persist to your host machine.

### Building Docker Images

Python API:
```bash
docker build -t py-api -f workspace/python_api/Dockerfile workspace/python_api
```

Java API:
```bash
docker build -t java-api -f workspace/java_api/Dockerfile workspace/java_api
```

### Running APIs Locally

Python API:
```bash
docker run -p 3000:3000 --name py-api py-api
```

Java API:
```bash
docker run -p 3000:3000 --name java-api java-api
```

### Testing

Run comprehensive tests for both APIs:
```bash
./test.sh
```

This script:
1. Builds both Docker images
2. Runs each API container on port 3000
3. Executes Hurl test suite (`tests/api_test.hurl`) against each API
4. Cleans up containers after testing
5. Reports pass/fail status for both implementations

**Prerequisites**: Requires [Hurl](https://hurl.dev/docs/installation.html) to be installed.

### Test Suite Coverage

The Hurl test suite (`tests/api_test.hurl`) validates:
- Default case (no name parameter → "Hello World!")
- Custom name parameter
- Names with spaces (URL encoded)
- Empty name parameter
- Special characters in names
- Leading/trailing whitespace trimming

## Implementation Requirements

When modifying or extending either implementation:
1. Both APIs must be buildable and runnable using the Docker commands above
2. APIs must be accessible at `http://localhost:3000`
3. Output behavior must be identical between Python and Java implementations for all inputs
4. Changes must pass the Hurl test suite

## Key Implementation Details

- **Port configuration**: Both implementations use port 3000 (Python: hardcoded in app.py, Java: application.properties)
- **String trimming**: Both use `.strip()` to handle leading/trailing whitespace in the name parameter
- **Default value**: "World" when no name parameter is provided
- **Response format**: JSON with single key "message"
- **Content-Type**: application/json
