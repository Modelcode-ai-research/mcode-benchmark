# MCode Benchmark Quick Guide

## 1. Overview

MCode Benchmark evaluates AI agents' ability to translate software projects between languages/frameworks while maintaining functional equivalence. It supports:

- CLI tools (jq → gojq)
- REST APIs (Flask → Gin)

Each benchmark has:
- `workspace/src/` - Source implementation (given to agent)
- `workspace/dst/` - Target implementation (agent generates this)
- `workspace/prompt.md` - Translation instructions
- `tests/` - Hidden pytest tests (only used during evaluation)

## 2. Setup

```bash
# Clone the repository
git clone <repo-url>
cd mcode-benchmark

# Create virtual environment (requires Python 3.12+)
uv venv
source .venv/bin/activate

# Install dependencies
uv pip install -r requirements.txt

# Copy environment template and add your API key
cp .env.example .env
# Edit .env and add ANTHROPIC_API_KEY

# Copy config template and select benchmarks to run
cp config.toml.example config.toml
# Edit config.toml and uncomment desired benchmark IDs
```

Requirements:
- Docker and Docker Compose
- Python 3.12+
- uv (recommended) or pip

## 3. Running Agent to Generate Destination

### Option A: Automated via run_agent.py

```bash
# Set API key in .env or environment
echo 'ANTHROPIC_API_KEY=sk-...' > .env

# Configure benchmarks in config.toml
# Run agent (default timeout: 3600s)
python3 run_agent.py --timeout 3600
```

This automatically:
1. Starts Docker container
2. Pipes prompt.md to Claude headless
3. Agent writes code to workspace/dst/
4. Logs saved to logs/agent-<timestamp>/

### Option B: Interactive via dev.sh

```bash
# Start container for a specific benchmark
./dev.sh charcoal-cli

# Inside container, run any agent manually:
cd /workspace
IS_SANDBOX=true cat prompt.md | claude -p --dangerously-skip-permissions

# Or use other tools (aider, cursor, etc.)
# Exit shell when done - container stops automatically
```

This gives full interactive control inside the dev environment at `/workspace`.

## 4. Running Tests Against Implementations

```bash
# Configure which benchmarks to run in config.toml
# Edit the ids array to select benchmarks (001-005)

# Test source only (default)
python3 run_benchmarks.py --test src

# Test destination only
python3 run_benchmarks.py --test dst

# Test both
python3 run_benchmarks.py --test both
```

Results are saved to `results/results.jsonl` and logs to `logs/`.

---

## Available Benchmarks

| ID  | Name                  | Type   | Source → Target      | LOC     | Tests |
|-----|-----------------------|--------|----------------------|---------|-------|
| 001 | hello-world-api       | Server | Python → Java        | 14      | 6     |
| 002 | task-management-api   | Server | Go → Python          | 762     | 10    |
| 004 | jq-gojq               | CLI    | C → Go               | 147,358 | 430   |
| 005 | charcoal-cli          | CLI    | TypeScript → Python  | 15,787  | 204   |
| 007 | gitleaks              | CLI    | Go → Rust            | 22,358  | 35    |
| 008 | taskwarrior           | CLI    | C++ → Rust           | 55,321  | 915   |
| 009 | tokei                 | CLI    | Rust → Go            | 10,082  | 196   |
| 011 | httpie-xh             | CLI    | Python → Rust        | 19,195  | 101   |
| 012 | toml                  | CLI    | Go → Python          | 13,929  | 647   |
| 013 | jmespath              | CLI    | Go → Rust            | 19,308  | 888   |

---

## Benchmark Statistics

### LOC Definition

Lines of Code (LOC) counts **all code files** in the source repository:

- Calculated from fresh clones of source repos at specific versions (documented in `metadata.yml`)
- Includes all programming languages and test files in the source repository
- Excludes only build artifacts: `node_modules`, `target`, `build`, `dist`, `vendor`, `.git`, `__pycache__`
- Uses `cloc` tool's "code" count (excludes comments and blank lines)

### Source Repository Versions

Each benchmark's `metadata.yml` contains the exact version and commit used:

```yaml
provenance:
  source_repo: "https://github.com/jqlang/jq"
  source_version: jq-1.7.1
  source_commit: 71c2ab509a8628dbbad4bc7b3f98a64aa90d3297
```

### Verify LOC from Source

To reproduce LOC statistics, clone the source repo at the documented version:

```bash
# Example: jq-gojq (147,358 LOC)
git clone --branch jq-1.7.1 --recurse-submodules --depth 1 \
    https://github.com/jqlang/jq /tmp/jq-verify

cloc --exclude-dir=node_modules,target,build,dist,vendor,.git,__pycache__ \
     /tmp/jq-verify

# Example: gitleaks (22,358 LOC)
git clone --branch v8.30.0 --depth 1 \
    https://github.com/gitleaks/gitleaks /tmp/gitleaks-verify

cloc --exclude-dir=node_modules,target,build,dist,vendor,.git,__pycache__ \
     /tmp/gitleaks-verify
```

**Note**: Use `--recurse-submodules` for repos with submodules (e.g., jq includes oniguruma).

### Verify Test Counts

Test counts use `pytest --collect-only` to count actual test cases (including parameterized tests):

```bash
source .venv/bin/activate

# Example: jmespath (888 parameterized tests)
pytest --collect-only -q dataset/jmespath/tests/ \
    --work-dir=/tmp --run-cmd=true
```

### Regenerate Metadata

To recalculate LOC and test counts for all benchmarks:

```bash
# Show calculated values without saving
python3 scripts/generate_metadata.py --all --calc-only

# Regenerate metadata.yml files
python3 scripts/generate_metadata.py --all
```
