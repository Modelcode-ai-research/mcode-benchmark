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

Run integration tests for both implementations:

```bash
./test.sh
```

Requires [Hurl](https://hurl.dev/docs/installation.html) installed.

## API Endpoint

Both implementations expose:
- **GET** `/` - Returns `{"message": "Hello {name}!"}`
- Default: `name=World`
- Port: 3000

## Structure

```
workspace/
├── python_api/   # Flask implementation
└── java_api/     # Spring Boot implementation
```

See [CLAUDE.md](CLAUDE.md) for detailed documentation.
