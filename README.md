# MCode Benchmark

Evaluation framework for software translation across programming languages and frameworks.

## Quick Start

```bash
# Setup virtual environment
uv venv --python 3.12
source .venv/bin/activate
uv pip install pyyaml

# Run all benchmarks
python3 run_benchmarks.py --test src

# Run specific benchmarks (edit config.toml)
python3 run_benchmarks.py --test src
```

## Structure

```
mcode-benchmark/
├── run_benchmarks.py      # Main benchmark runner
├── config.toml            # Benchmark selection config
├── dataset/               # Benchmark instances
│   ├── hello-world-api/       # [001] Python Flask → Java Spring Boot
│   ├── task-management-api/   # [002] Go Gin → Python Flask
│   ├── realworld-api-.../     # [003] Java Spring → TypeScript NestJS
│   ├── jq-gojq/               # [004] C → Go (CLI)
│   └── charcoal-cli/          # [005] TypeScript → Python (CLI)
├── results/               # Test results (results.jsonl)
├── logs/                  # Test logs per session
├── benchmark-skeleton/    # Template for new benchmarks
└── scripts/               # Utility scripts
```

## Configuration

Edit `config.toml` to select which benchmarks to run:

```toml
[benchmarks]
ids = [
    "001",  # hello-world-api
    "002",  # task-management-api
    # "003",  # comment out to skip
]
```

## Running Benchmarks

```bash
# Test source implementations
python3 run_benchmarks.py --test src

# Test destination implementations
python3 run_benchmarks.py --test dst

# Test both
python3 run_benchmarks.py --test both

# Use custom config file
python3 run_benchmarks.py --config my_config.toml --test src
```

## Results

Results are saved to `results/results.jsonl` (one JSON object per line):

```json
{"id": "001", "benchmark": "hello-world-api", "type": "server", "timestamp": "...", "source": {"language": "python", "build_success": true, "tests_passed": 6, "tests_failed": 0, "pass_rate": 1.0, ...}}
```

Logs are saved to `logs/<timestamp>/<benchmark-name>.log`.

## Creating New Benchmarks

```bash
python3 scripts/init_benchmark.py \
  --name "my-benchmark" \
  --type server \
  --source python \
  --target go \
  --description "Brief description" \
  --source-desc "Flask-based" \
  --target-desc "Gin-based" \
  --source-build "pip install -r requirements.txt" \
  --target-build "go build -o app"
```

See [CLAUDE.md](CLAUDE.md) for detailed documentation.

## Benchmark Types

| Type | Interface | Example |
|------|-----------|---------|
| `server` | HTTP REST API | Flask → Gin |
| `cli` | stdin/stdout/args | jq → gojq |

## Current Benchmarks

| ID | Name | Type | Source → Target | Tests |
|----|------|------|-----------------|-------|
| 001 | hello-world-api | server | Python → Java | 6 |
| 002 | task-management-api | server | Go → Python | 10 |
| 003 | realworld-api-java-typescript | server | Java → TypeScript | 20 |
| 004 | jq-gojq | cli | C → Go | 430 |
| 005 | charcoal-cli | cli | TypeScript → Python | 183 |
