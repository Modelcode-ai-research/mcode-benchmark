# Codebase Structure

**Analysis Date:** 2026-01-23

## Directory Layout

```
mcode-benchmark/
├── dataset/                    # Benchmark instances (one per translation task)
│   ├── jq-gojq/               # Example: CLI tool translation
│   ├── hello-world-api/       # Example: Server API translation
│   └── ...
├── benchmark-skeleton/         # Template for new benchmarks
├── templates/                  # Jinja2 prompt templates
│   ├── v1/                    # Original minimal prompts
│   ├── v2/                    # Improved prompts
│   └── v3/                    # Anti-cheat prompts
├── experiments/               # Experiment configs and outputs
│   ├── *.yml                  # Experiment configuration files
│   ├── YYYYMMDD_HHMMSS_*/     # Timestamped experiment runs
│   └── results/               # Aggregated results
├── scripts/                   # Utility scripts
├── results/                   # run_benchmarks.py output
├── logs/                      # run_agent.py output
├── .planning/                 # Planning documents
├── run_experiment.py          # Main experiment runner
├── run_agent.py               # Agent-only runner
├── run_benchmarks.py          # Test-only runner
├── generate_prompts.py        # Prompt generation
├── agents.yml                 # Agent CLI configurations
├── config.toml                # Benchmark selection for standalone runs
└── requirements.txt           # Python dependencies
```

## Directory Purposes

**dataset/:**
- Purpose: Contains all benchmark instances
- Contains: One subdirectory per benchmark translation task
- Key files: Each benchmark has standardized structure (see below)

**benchmark-skeleton/:**
- Purpose: Template copied when creating new benchmarks
- Contains: Placeholder files with `{{VARIABLE}}` tokens
- Key files: `benchmark.yml`, `metadata.yml`, `Dockerfile.dev`, `docker-compose.dev.yml`

**templates/:**
- Purpose: Versioned Jinja2 templates for prompt generation
- Contains: Prompt templates for CLI and server benchmarks
- Key files: `prompt_cli.md.j2`, `prompt_server.md.j2`

**experiments/:**
- Purpose: Experiment configuration and output storage
- Contains: YAML configs and timestamped run directories
- Key files: `summary.jsonl` in each run directory

**scripts/:**
- Purpose: Utility scripts for benchmark management and result analysis
- Contains: Python scripts for metadata, aggregation, verification
- Key files: `init_benchmark.py`, `aggregate_results.py`, `generate_metadata.py`

## Key File Locations

**Entry Points:**
- `run_experiment.py`: Full experiment orchestration
- `run_agent.py`: Agent-only execution
- `run_benchmarks.py`: Test-only execution
- `generate_prompts.py`: Prompt file generation

**Configuration:**
- `agents.yml`: Agent CLI definitions (versions, models, commands)
- `config.toml`: Benchmark ID selection for standalone runs
- `experiments/*.yml`: Experiment specifications

**Core Logic:**
- `run_benchmarks.py:BenchmarkRunner`: Test execution logic
- `run_agent.py:AgentRunner`: Agent execution logic
- `generate_prompts.py:generate_prompt`: Prompt rendering

**Testing:**
- `dataset/<benchmark>/tests/`: Test files (hidden from agent)
- `dataset/<benchmark>/tests/conftest.py`: pytest fixtures
- `dataset/<benchmark>/tests/test_*.py`: Test cases

## Benchmark Directory Structure

Each benchmark in `dataset/` follows this structure:

```
dataset/<benchmark-name>/
├── benchmark.yml              # Benchmark specification (source, destination, commands)
├── metadata.yml               # Metadata (ID, LOC, test count, provenance)
├── Dockerfile.dev             # Multi-runtime development container
├── docker-compose.dev.yml     # Container orchestration
├── workspace/                 # Agent-visible directory
│   ├── src/                   # Source implementation (complete)
│   ├── dst/                   # Destination (empty or minimal, agent generates here)
│   └── prompt.md              # Task instructions for agent
├── tests/                     # Hidden test files (copied in during evaluation)
│   ├── conftest.py           # pytest fixtures
│   ├── requirements.txt      # Test dependencies
│   └── test_*.py             # Test cases
├── reference/                 # Reference implementation (hidden, for comparison)
└── generate_all_tests.py      # Optional: generates tests from source test suite
```

## Experiment Output Structure

Each experiment run creates:

```
experiments/YYYYMMDD_HHMMSS_<name>/
├── experiment.yml             # Snapshot of experiment config
├── agents.yml                 # Snapshot of agents config
├── summary.jsonl              # Aggregated results
└── <benchmark-name>/          # Per-benchmark outputs
    ├── workspace/             # Isolated copy of workspace
    │   ├── src/               # Source (unchanged)
    │   ├── dst/               # Agent-generated output
    │   └── prompt.md          # Generated prompt
    ├── agent_log.jsonl        # Agent execution log
    ├── test_log.txt           # Test execution log
    └── test_result.json       # Structured test results
```

## Naming Conventions

**Files:**
- Benchmark directories: `kebab-case` (e.g., `hello-world-api`, `jq-gojq`)
- Python scripts: `snake_case.py` (e.g., `run_experiment.py`)
- Config files: lowercase with extension (e.g., `benchmark.yml`, `config.toml`)
- Test files: `test_*.py` or `conftest.py`

**Directories:**
- Experiment runs: `YYYYMMDD_HHMMSS_<name>` timestamp prefix
- Template versions: `v1`, `v2`, `v3`

**Variables:**
- Python: `snake_case`
- YAML keys: `snake_case`
- Environment variables: `UPPER_SNAKE_CASE` (e.g., `SERVER_PORT`, `ANTHROPIC_API_KEY`)

## Where to Add New Code

**New Benchmark:**
- Create via: `python scripts/init_benchmark.py --name <name> --type <cli|server> ...`
- Primary code: `dataset/<name>/workspace/src/`
- Tests: `dataset/<name>/tests/`
- Config: `dataset/<name>/benchmark.yml`

**New Agent:**
- Add entry to: `agents.yml`
- Pattern: Define name, cli_version, model, api_key_env, install_cmd, cmd_template

**New Prompt Template Version:**
- Create directory: `templates/v<N>/`
- Add files: `prompt_cli.md.j2`, `prompt_server.md.j2`

**New Experiment:**
- Create file: `experiments/<name>.yml`
- Run with: `python run_experiment.py experiments/<name>.yml`

**New Analysis Script:**
- Add to: `scripts/`
- Follow pattern: argparse CLI, Path-based file handling

## Special Directories

**workspace/:**
- Purpose: Agent's working environment (mounted to Docker container)
- Generated: Copied from benchmark, modified by agent
- Committed: Original in benchmark; copies in experiments are transient

**reference/:**
- Purpose: Pre-existing reference implementation for comparison
- Generated: No, cloned from source repos
- Committed: Yes, part of benchmark definition (hidden from agent)

**tests/:**
- Purpose: pytest test files for evaluating implementations
- Generated: Sometimes via `generate_all_tests.py`
- Committed: Yes, but hidden from agent during execution

**.venv/:**
- Purpose: Python virtual environment
- Generated: Yes, via `python -m venv .venv`
- Committed: No (in .gitignore)

---

*Structure analysis: 2026-01-23*
