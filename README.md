# Hello Translation

Dual implementation of a simple "Hello World" REST API in Python (Flask) and Java (Spring Boot) for code modernization practice.

## Quick Start

### Development Environment

Start containerized dev environment with both Python and Java:

```bash
docker-compose -f docker-compose.dev.yml up -d
docker-compose -f docker-compose.dev.yml exec dev bash
```

Inside the container, develop both APIs at `/workspace`.

### Testing

Run integration tests for both implementations from host machine:

```bash
./test.sh
```

**Prerequisites:**
- [Hurl](https://hurl.dev/docs/installation.html) installed on host
- Python3 with PyYAML: `pip3 install pyyaml`
- Docker and Docker Compose

The test script:
- Reads configuration from `benchmark.yml`
- Runs both Python and Java APIs inside the dev container
- Validates them with Hurl from the host
- Reports metrics: **Build Success** (0/1) and **Pass Rate** (0.0-1.0)

## API Endpoint

Both implementations expose:
- **GET** `/` - Returns `{"message": "Hello {name}!"}`
- Default: `name=World`
- Port: Configurable via `SERVER_PORT` environment variable (default: 3000)

## Structure

```
.
├── workspace/        # Dev container workspace
│   ├── src/         # Python Flask implementation (source)
│   ├── dst/         # Java Spring Boot implementation (destination)
│   └── prompt.md    # Translation task instructions
├── benchmark.yml    # Test configuration (build/run commands, ports)
├── tests/           # Hurl test suite (hidden from container)
└── test.sh          # Automated test runner
```

## Configuration

All test parameters are defined in `benchmark.yml`:
- Build and run commands for each language
- Port configuration via environment variables
- Startup wait times
- Test tool and file locations

**Generate prompt.md from config:**
```bash
python3 generate_prompt.py
```

This makes the workflow **reusable across different translation benchmarks**.

See [CLAUDE.md](CLAUDE.md) for detailed documentation.
