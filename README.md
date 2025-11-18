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
- Docker and Docker Compose

The test script runs both Python and Java APIs inside the dev container and validates them with Hurl from the host.

## API Endpoint

Both implementations expose:
- **GET** `/` - Returns `{"message": "Hello {name}!"}`
- Default: `name=World`
- Port: 3000

## Structure

```
workspace/
├── src/        # Python Flask implementation (source)
├── dst/        # Java Spring Boot implementation (destination)
└── prompt.md   # Translation task instructions
```

See [CLAUDE.md](CLAUDE.md) for detailed documentation.
