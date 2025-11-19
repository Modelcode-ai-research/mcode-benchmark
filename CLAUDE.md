# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Repository Overview

MoCode Benchmark is an evaluation framework for API translation across programming languages and frameworks. It evaluates AI agents' ability to translate REST APIs from one language/framework to another while maintaining functional equivalence.

## Core Architecture

### Benchmark Structure

Each benchmark follows a standardized structure:
- **workspace/**: The agent's working environment (visible during development)
  - **src/**: Complete source implementation
  - **dst/**: Target implementation (empty/stub)
  - **prompt.md**: Generated translation task instructions
- **tests/**: Integration tests using Hurl (hidden from agent during development)
- **benchmark.yml**: Single source of truth for configuration
- **Dockerfile.dev**: Multi-runtime development container
- **docker-compose.dev.yml**: Container orchestration
- **test.sh**: Reusable evaluation script
- **generate_prompt.py**: Generates prompt.md from benchmark.yml

### Key Design Principles

1. **Tests are hidden**: `tests/` directory is outside `workspace/` and only copied in during evaluation
2. **Single source of truth**: All configuration lives in `benchmark.yml`
3. **Environment variables for ports**: Never hardcode ports; use environment variables
4. **Reusable scripts**: `test.sh` and `generate_prompt.py` work across all benchmarks
5. **Standardized metrics**: Build Success (0/1) and Pass Rate (0.0-1.0)

### Template System

The `benchmark-skeleton/` directory contains:
- Reusable scripts that work for all benchmarks
- Template files with placeholders ({{BENCHMARK_NAME}}, {{SOURCE_LANG}}, etc.)
- Example test files to be replaced with actual tests

## Common Commands

### Create a New Benchmark

```bash
python3 scripts/init_benchmark.py \
  --name "your-benchmark-name" \
  --source python \
  --target go \
  --description "Brief description" \
  --source-desc "Flask-based" \
  --target-desc "Gin-based" \
  --source-build "pip install -r requirements.txt" \
  --source-run "python app.py" \
  --source-port-env "PORT" \
  --target-build "go build -o app" \
  --target-run "./app" \
  --target-port-env "SERVER_PORT"
```

**Arguments:**
- `--source-port-env`: Environment variable for source port (default: SERVER_PORT)
- `--target-port-env`: Environment variable for target port (default: SERVER_PORT)

This creates `dataset/your-benchmark-name/` with all necessary files and placeholders configured.

### Generate Prompt File

From within a benchmark directory:
```bash
python3 generate_prompt.py
```

This creates `workspace/prompt.md` from `benchmark.yml` configuration.

### Run Benchmark Tests

From within a benchmark directory:
```bash
./test.sh
```

This:
1. Temporarily copies `tests/` into `workspace/`
2. Starts the dev container
3. Tests source implementation
4. Builds and tests destination implementation
5. Reports metrics (Build Success, Pass Rate)
6. Cleans up (removes workspace/tests, stops container)

## Workflow for Creating New Benchmarks

1. **Initialize**: Use `init_benchmark.py` to create from template
2. **Edit Dockerfile.dev**: Install both language runtimes
3. **Implement source**: Create complete working API in `workspace/src/`
   - Must read port from environment variable specified in `port_env_var`
   - Include all config files (requirements.txt, go.mod, pom.xml, etc.)
4. **Create destination stub**: Either leave `workspace/dst/` empty or add minimal scaffolding
5. **Write tests**: Create `tests/api_test.hurl` with comprehensive integration tests
   - Use `{{port}}` variable, never hardcode ports
   - Cover happy path, edge cases, and error cases
6. **Generate prompt**: Run `generate_prompt.py`
7. **Verify**: Run `./test.sh` to ensure source passes and destination fails (if empty)

## benchmark.yml Configuration

The YAML file structure:
```yaml
benchmark:
  name: "benchmark-name"
  description: "What the API does"
  source_language: python
  target_language: java

source:
  language: python
  description: "Flask-based"
  build_cmd: "pip install -r requirements.txt"
  run_cmd: "python app.py"
  port: 3000
  port_env_var: "SERVER_PORT"
  startup_wait: 3

destination:
  language: java
  description: "Spring Boot-based"
  build_cmd: "mvn clean package"
  run_cmd: "java -jar target/*.jar"
  port: 3000
  port_env_var: "SERVER_PORT"
  startup_wait: 8

testing:
  tool: hurl
  test_files:
    - "api_test.hurl"
  test_dir: "tests"
```

## Requirements

**Host machine must have:**
- Docker and Docker Compose
- [Hurl](https://hurl.dev/docs/installation.html) for API testing
- Python 3 with PyYAML: `pip3 install pyyaml`

## Testing with Hurl

Hurl tests use the `{{port}}` variable which is provided at runtime. Example test:

```hurl
GET http://localhost:{{port}}/api/endpoint
HTTP 200
[Asserts]
header "Content-Type" contains "application/json"
jsonpath "$.field" == "expected"
```

## Important Notes

- The `test.sh` script automatically handles container lifecycle and cleanup
- Tests are temporarily copied to `workspace/tests/` during evaluation, then removed
- Both source and destination APIs use the same port (tested sequentially)
- The script variable names (PYTHON_TEST_RESULT, JAVA_BUILD_SUCCESS, etc.) are hardcoded but the actual languages tested are from benchmark.yml
- The destination build must succeed before tests run; if build fails, Pass Rate = 0.0
- **Port environment variables**: Ensure `port_env_var` in benchmark.yml matches what your application actually reads (e.g., `PORT` vs `SERVER_PORT`). Use `--source-port-env` and `--target-port-env` when creating benchmarks to set this correctly
