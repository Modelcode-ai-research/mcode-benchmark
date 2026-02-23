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

## 5. Running Experiments (Reproducible)

For reproducible experiments that combine agent runs with testing, use `run_experiment.py`:

### Experiment Configuration

Create a YAML config file (e.g., `my_experiment.yml`):

```yaml
name: my-experiment
agent: claude-code          # Agent from agents.yml
benchmarks:                 # Benchmarks to run
  - hello-world-api
  - task-management-api
  - charcoal-cli
timeout: 3600               # Timeout per iteration (seconds)
parallel: 3                 # Number of parallel workers
template_version: v3        # Prompt template version (optional)
description: "My experiment description"
```

Available agents (defined in `agents.yml`):
- `claude-code` - Claude Code CLI with Claude Opus 4.5
- `codex-cli` - OpenAI Codex CLI with GPT-5.2
- `opencode-claude` - OpenCode with Claude Opus 4.5
- `opencode-openai` - OpenCode with GPT-5.2
- `gemini-cli` - Gemini CLI with Gemini 3 Flash

### Run Experiment

```bash
python3 run_experiment.py my_experiment.yml
```

This:
1. Creates `experiments/<timestamp>_<name>/` directory
2. Copies workspaces for isolation
3. Runs agent on each benchmark
4. Runs tests automatically
5. Saves results to `summary.jsonl`

### Multi-Iteration Experiments

For experiments that measure improvement over multiple iterations:

```yaml
name: iteration-experiment
agent: claude-code
benchmarks:
  - jq-gojq
  - charcoal-cli
iterations: 5              # Run 5 iterations per benchmark
test_each_iteration: true  # Test after each iteration (for accuracy curves)
timeout: 10800             # Higher timeout for multi-iteration
```

### Output Structure

```
experiments/
└── 20260115_120000_my-experiment/
    ├── experiment.yml       # Config snapshot
    ├── agents.yml           # Agent config snapshot
    ├── summary.jsonl        # Results for all benchmarks
    ├── hello-world-api/
    │   ├── workspace/       # Isolated workspace copy
    │   └── agent_log.jsonl  # Agent execution log
    └── task-management-api/
        └── ...
```

### Experiment Configs Used in Paper

The following experiment configs in `experiments/` were used to generate paper results:

| Config File | Agent | Description |
|-------------|-------|-------------|
| `opencode-claude-full.yml` | OpenCode | All benchmarks with Claude Opus 4.5 |
| `opencode-openai-full.yml` | OpenCode | All benchmarks with GPT-5.2 |
| `test-v3-claude.yml` | Claude Code | Test runs with v3 template |
| `test-v3-codex.yml` | Codex CLI | Test runs with v3 template |
| `iteration-n5-all-per-iter.yml` | Claude Code | Multi-iteration experiment (5 iterations) |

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

## Selecting and Adding New Benchmarks

Use Claude Code commands to streamline the process:

```bash
# Step 1: Evaluate if a repo meets selection criteria
/evaluate-benchmark https://github.com/user/repo

# Step 2: If approved, add it as a benchmark
/add-benchmark https://github.com/user/repo <target-language>
```

For detailed criteria and manual process, see:
- [SELECTING_BENCHMARKS.md](SELECTING_BENCHMARKS.md) - Selection criteria
- [ADDING_BENCHMARKS.md](ADDING_BENCHMARKS.md) - Manual setup instructions

---

## Reproducing Results

See [REPRODUCE.md](REPRODUCE.md) for instructions on:
- Regenerating paper results (Tables 1-3)
- Verifying benchmark statistics (LOC, test counts)

---

## Citation
If you use RepoMod-Bench in your research, please cite: Xuefeng Li, Nir Ben-Israel, Yotam Raz, Belal Ahmed, Doron Serebro, and Antoine Raux. 2026. RepoMod-Bench: A Benchmark for Code Repository Modernization via Implementation-Agnostic Testing. In Proceedings of the 32nd ACM SIGKDD Conference on Knowledge Discovery and Data Mining (KDD '26).


## Contributing to RepoMod-Bench
We welcome contributions to expand the diversity and scale of RepoMod-Bench. By submitting a Pull Request, you agree that your contributions will be licensed under the project's Apache License 2.0.
When adding repositories, make sure to respect Upstream Licenses.
