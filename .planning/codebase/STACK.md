# Technology Stack

**Analysis Date:** 2026-01-23

## Languages

**Primary:**
- Python 3.12 - Core benchmark orchestration, test harness, experiment runner

**Secondary:**
- Jinja2 templates - Prompt generation (`.j2` files in `templates/`)
- YAML - Configuration files (`benchmark.yml`, `agents.yml`, experiment configs)
- TOML - Runtime configuration (`config.toml`)
- Bash - Docker container commands, dev scripts

## Runtime

**Environment:**
- Python 3.12.9 (managed via uv)
- Docker containers (Ubuntu 22.04 base) for isolated benchmark execution
- Node.js 20.x LTS (inside containers for AI agent CLIs)

**Package Manager:**
- uv 0.9.26 - Python package and environment management
- pip - Inside virtual environment
- npm - Inside Docker containers for agent CLI tools
- Lockfile: Not present (minimal dependencies)

## Frameworks

**Core:**
- No web framework - CLI-based Python application

**Testing:**
- pytest - Test runner (both host-side orchestration tests and benchmark tests inside containers)

**Build/Dev:**
- Docker - Container-based benchmark isolation
- Docker Compose - Multi-service orchestration for benchmarks

## Key Dependencies

**Critical:**
- `pyyaml` - YAML parsing for configuration files (`benchmark.yml`, `agents.yml`)
- `pytest` - Test execution framework
- `requests` - HTTP client for REST API benchmark tests

**Infrastructure:**
- `jinja2` - Template rendering for prompt generation
- `tomllib` - TOML parsing (Python 3.11+ stdlib, used for `config.toml`)

**Standard Library (Key Usage):**
- `subprocess` - Docker commands, agent execution
- `concurrent.futures.ProcessPoolExecutor` - Parallel benchmark execution
- `dataclasses` - Configuration data structures
- `json` - JSONL output parsing and result storage
- `pathlib` - File path manipulation
- `shutil` - Workspace copying for experiment isolation
- `argparse` - CLI argument parsing

## Configuration

**Environment:**
- `.env` file with API keys (loaded by `run_agent.py`)
- Required env vars:
  - `ANTHROPIC_API_KEY` - For Claude Code agent
  - `OPENAI_API_KEY` - For Codex CLI and OpenCode agents
  - Vertex AI uses Application Default Credentials (gcloud ADC)

**Build:**
- `config.toml` - Benchmark selection (which benchmark IDs to run)
- `agents.yml` - Agent CLI versions, models, install/run commands
- `benchmark.yml` (per benchmark) - Source/destination build steps, ports, test config
- `metadata.yml` (per benchmark) - IDs, LOC counts, test counts

## Platform Requirements

**Development (Host Machine):**
- Docker and Docker Compose
- Python 3.12+ with uv or pip
- Git
- macOS or Linux (Darwin or Linux kernel)

**Production (Benchmark Execution):**
- Docker containers with Ubuntu 22.04
- Multi-runtime containers include:
  - Source language runtime (C, Python, Java, Rust, etc.)
  - Target language runtime (Go, TypeScript, Java, etc.)
  - Node.js 20.x for agent CLI installation
  - Python 3 + pytest for test execution

---

*Stack analysis: 2026-01-23*
