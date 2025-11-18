# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Project Overview

This repository contains dual implementations of a simple "Hello" REST API:
- **Python implementation**: Flask-based API in `workspace/src/`
- **Java implementation**: Spring Boot-based API in `workspace/dst/`

Both implementations expose a single GET endpoint at `/` that returns `{"message": "Hello {name}!"}`, where `{name}` defaults to "World" if not provided. The implementations must produce identical outputs for the same inputs.

## Directory Structure

```
.
├── workspace/              # Mounted in dev container at /workspace
│   ├── src/               # Python Flask implementation (source)
│   ├── dst/               # Java Spring Boot implementation (destination)
│   └── prompt.md          # Task instructions for translation
├── Dockerfile.dev         # Dev environment image definition
├── docker-compose.dev.yml # Dev environment orchestration
├── test.sh                # Integration test script (runs from host)
├── tests/                 # Hurl test suite (hidden from container)
└── CLAUDE.md              # This file
```

**Note**: Only the `workspace/` directory is mounted inside the dev container. Other files (Docker configs, tests, etc.) remain outside the container and are not visible during development.

## Architecture

### Python API (workspace/src/)
- **Framework**: Flask
- **Entry point**: `app.py`
- **Server**: Flask development server
- **Port**: 3000 (default)
- **Key behavior**: Uses `name.strip()` to trim whitespace from the name parameter

### Java API (workspace/dst/)
- **Framework**: Spring Boot 3.2.0
- **Java version**: 17
- **Build tool**: Maven
- **Structure**:
  - Main application: `src/main/java/com/example/helloapi/HelloApiApplication.java`
  - Controller: `src/main/java/com/example/helloapi/HelloController.java`
  - Config: `src/main/resources/application.properties` (configures port)
- **Key behavior**: Uses `name.strip()` to match Python's behavior
- **Build**: `mvn clean package` creates executable JAR in `target/`
- **Run**: `java -jar target/*.jar`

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

### Running APIs Manually

**Python API:**
```bash
# Inside dev container
cd src
python app.py
```

**Java API:**
```bash
# Inside dev container
cd dst
mvn clean package
java -jar target/*.jar
```

Both APIs run on port 3000 by default.

### Testing

Run comprehensive integration tests for both APIs:
```bash
./test.sh
```

This script (run from host machine):
1. Temporarily copies `tests/` into `workspace/tests/`
2. Starts the dev container
3. Runs Python API inside container, tests with Hurl from host
4. Runs Java API inside container (with Maven build), tests with Hurl from host
5. Cleans up: stops container and removes `workspace/tests/`
6. Reports pass/fail status for both implementations

**Prerequisites**:
- [Hurl](https://hurl.dev/docs/installation.html) installed on host machine
- Docker and Docker Compose

**Note**: Tests are kept outside `workspace/` to hide them from the development environment during translation work.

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
