# Architecture

**Analysis Date:** 2026-01-23

## Pattern Overview

**Overall:** Task-Based Pipeline Architecture

**Key Characteristics:**
- Orchestrated multi-stage pipeline: workspace isolation, agent execution, test evaluation
- Docker-based sandboxed execution for both agent runs and testing
- Configuration-driven benchmarks with declarative YAML specs
- Implementation-agnostic testing through standardized interfaces (CLI stdio, HTTP APIs)

## Layers

**Configuration Layer:**
- Purpose: Declare benchmark specifications and experiment parameters
- Location: `benchmark.yml`, `metadata.yml`, `agents.yml`, experiment YAML files
- Contains: Benchmark definitions, agent CLI configurations, experiment parameters
- Depends on: Nothing (source of truth)
- Used by: All runner scripts

**Runner Layer:**
- Purpose: Orchestrate experiment execution and test runs
- Location: `run_experiment.py`, `run_agent.py`, `run_benchmarks.py`
- Contains: Experiment orchestration, agent execution, test execution logic
- Depends on: Configuration Layer, Docker
- Used by: CLI invocation, experiment configs

**Prompt Generation Layer:**
- Purpose: Generate task prompts from templates for agent consumption
- Location: `generate_prompts.py`, `templates/`
- Contains: Jinja2 template rendering, prompt generation logic
- Depends on: Configuration Layer
- Used by: Runner Layer (on-the-fly prompt generation)

**Analysis Layer:**
- Purpose: Aggregate and analyze experiment results
- Location: `scripts/aggregate_results.py`, `scripts/aggregate_iteration_results.py`
- Contains: Result parsing, table generation, cost/token extraction
- Depends on: Experiment outputs
- Used by: Report generation

**Utility Layer:**
- Purpose: Support scripts for benchmark management
- Location: `scripts/init_benchmark.py`, `scripts/generate_metadata.py`
- Contains: Benchmark scaffolding, metadata generation, verification
- Depends on: Configuration Layer
- Used by: Manual benchmark creation workflows

## Data Flow

**Experiment Execution Flow:**

1. `run_experiment.py` loads experiment YAML config from `experiments/`
2. Copies workspace to isolated experiment directory for each benchmark
3. `run_agent.py` generates prompt.md (if template_version specified)
4. Agent runs inside Docker container, output captured to `agent_log.jsonl`
5. `run_benchmarks.py` copies tests to workspace, runs pytest inside Docker
6. Test results written to `test_result.json`
7. Summary aggregated to `summary.jsonl` in experiment directory

**Benchmark Testing Flow:**

1. BenchmarkRunner copies workspace to temp directory
2. Creates timestamped docker-compose file for isolation
3. Copies `tests/` into workspace temporarily
4. Starts container, builds implementation, runs pytest
5. Parses pytest output for pass/fail counts
6. Cleans up container and temp files
7. Returns TestResult with metrics

**State Management:**
- No persistent state between runs
- Each experiment creates timestamped directory with full isolation
- Workspaces are copied, not modified in place
- Docker containers are ephemeral (--rm flag)

## Key Abstractions

**BenchmarkConfig:**
- Purpose: Represents a complete benchmark specification
- Examples: `run_benchmarks.py:BenchmarkConfig`, `run_benchmarks.py:ImplConfig`
- Pattern: Dataclass with nested configuration

**BenchmarkRunner:**
- Purpose: Encapsulates benchmark execution lifecycle
- Examples: `run_benchmarks.py:BenchmarkRunner`
- Pattern: Setup/run/cleanup lifecycle with Docker orchestration

**AgentRunner:**
- Purpose: Manages AI agent execution with session handling
- Examples: `run_agent.py:AgentRunner`
- Pattern: Setup/run/cleanup with multi-iteration support

**TestResult:**
- Purpose: Standardized test outcome representation
- Examples: `run_benchmarks.py:TestResult`
- Pattern: Dataclass with computed metrics (pass_rate)

## Entry Points

**run_experiment.py:**
- Location: `/Users/yotamraz/Projects/mcode-benchmark/run_experiment.py`
- Triggers: `python run_experiment.py experiments/config.yml`
- Responsibilities: Full experiment orchestration - agent + tests for multiple benchmarks

**run_agent.py:**
- Location: `/Users/yotamraz/Projects/mcode-benchmark/run_agent.py`
- Triggers: `python run_agent.py --agent claude-code`
- Responsibilities: Run AI agent for selected benchmarks (no testing)

**run_benchmarks.py:**
- Location: `/Users/yotamraz/Projects/mcode-benchmark/run_benchmarks.py`
- Triggers: `python run_benchmarks.py --test src|dst|both`
- Responsibilities: Run tests only (source validation or destination evaluation)

**generate_prompts.py:**
- Location: `/Users/yotamraz/Projects/mcode-benchmark/generate_prompts.py`
- Triggers: `python generate_prompts.py --benchmark 004`
- Responsibilities: Generate prompt.md files from Jinja2 templates

## Error Handling

**Strategy:** Fail-fast with detailed logging, graceful cleanup

**Patterns:**
- Docker failures caught and logged, cleanup always runs in `finally` block
- Build failures result in TestResult with build_success=False, pass_rate=0.0
- Timeout handling via subprocess.TimeoutExpired, records termination_reason="timeout"
- Permission errors on workspace cleanup handled with fallback to sudo

## Cross-Cutting Concerns

**Logging:**
- Agent output captured to JSONL files with mcode_metadata/mcode_status wrappers
- Test output captured to test_log.txt
- Print statements for progress tracking

**Validation:**
- Experiment configs validated against available agents and benchmarks
- Benchmark configs require `type` field to be processed

**Configuration:**
- config.toml for benchmark selection (ID-based filtering)
- agents.yml for agent CLI configurations
- experiment YAML for complete experiment specification

---

*Architecture analysis: 2026-01-23*
