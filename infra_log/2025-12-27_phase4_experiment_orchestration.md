# Phase 4: Experiment Orchestration

**Date:** 2025-12-27 - 2025-12-30
**Status:** Complete

---

## Overview

Create a unified experiment runner that orchestrates agent runs and test evaluation, with results stored in a structured directory.

---

## Design Decisions

### Experiment Config File (Option C3)
Each experiment is defined by a YAML config file:

```yaml
# experiments/exp_001.yml
name: "claude-opus-test"
description: "Test Claude Opus 4.5 on CLI benchmarks"

agent: claude-code
model_override: claude-opus-4-5-20251101  # Optional

benchmarks:
  - jq-gojq
  - hello-world-api
  - httpie-xh

timeout: 3600  # seconds per benchmark
```

### Result Directory Structure
```
experiments/
└── 20251227_143000_claude-opus-test/
    ├── experiment.yml          # Copy of input config
    ├── agents.yml              # Snapshot of agents.yml used
    ├── jq-gojq/
    │   ├── agent_log.jsonl     # Full agent output
    │   └── test_result.json    # Test results
    ├── hello-world-api/
    │   ├── agent_log.jsonl
    │   └── test_result.json
    └── summary.jsonl           # Aggregated results
```

### Implementation Approach (Option 3)
Refactor existing `run_agent.py` and `run_benchmarks.py` to make their classes importable, then create `run_experiment.py` that imports and uses them directly.

### Workflow
1. Load experiment config
2. Load agent config from `agents.yml` (apply model_override if specified)
3. For each benchmark:
   - Run agent → save `agent_log.jsonl`
   - Run tests → save `test_result.json`
4. Generate `summary.jsonl`

### Command
```bash
python run_experiment.py experiments/exp_001.yml
```

---

## Implementation Plan

### Task 1: Create experiment config schema
- Define YAML structure
- Create example config file
- Add validation function (required fields, valid agent/benchmark names)

**Files:**
- `experiments/example.yml` (create)

### Task 2: Create run_experiment.py
- Parse experiment config
- Load agent config with optional model override
- Create output directory structure
- Main orchestration loop

**Files:**
- `run_experiment.py` (create)

### Task 3: Refactor run_agent.py for imports
- Extract `AgentRunner` class to be importable
- Ensure `main()` still works standalone
- Add method to specify custom output directory

**Files:**
- `run_agent.py` (modify)

### Task 4: Refactor run_benchmarks.py for imports
- Extract `BenchmarkRunner` class to be importable
- Ensure `main()` still works standalone
- Add method to run single benchmark and return results

**Files:**
- `run_benchmarks.py` (modify)

### Task 5: Generate summary.jsonl
- Aggregate results from all benchmarks
- Output unified schema matching experiment design doc:

```json
{
  "agent": "Claude Code",
  "cli_version": "2.0.76",
  "model": "claude-opus-4-5-20251101",
  "benchmark": "jq-gojq",
  "build_success": true,
  "tests_passed": 782,
  "tests_total": 847,
  "pass_rate": 0.923,
  "time_seconds": 2847,
  "commits": 34,
  "termination_reason": "success"
}
```

**Files:**
- `run_experiment.py` (add summary generation)

### Task 6: Update documentation
- Update `ROADMAP.md` to mark Phase 4 complete
- Add usage examples

**Files:**
- `infra_log/ROADMAP.md` (update)

---

## Files Summary

| File | Action |
|------|--------|
| `experiments/example.yml` | Create |
| `run_experiment.py` | Create |
| `run_agent.py` | Refactor |
| `run_benchmarks.py` | Refactor |
| `infra_log/ROADMAP.md` | Update |

---

## Progress Log

### Task 1: Create experiment config schema
- Status: Complete
- Created `experiments/example.yml` as template
- Created `experiments/claude-code-full.yml` for full benchmark run

### Task 2: Create run_experiment.py
- Status: Complete
- Created orchestration script that loads experiment config and runs agent + tests

### Task 3: Refactor run_agent.py for imports
- Status: Complete
- Added `process_agent_config()` for template processing
- Added `run_agent_for_benchmark()` as importable entry point

### Task 4: Refactor run_benchmarks.py for imports
- Status: Complete
- Added `run_tests_for_benchmark()` as importable entry point
- Saves `test_result.json` to output directory

### Task 5: Generate summary.jsonl
- Status: Complete
- Integrated into `run_experiment.py`
- Outputs one JSON line per benchmark with all metrics

### Task 6: Update documentation
- Status: Complete
- Updated `ROADMAP.md` with Phase 4 completion
- Updated this log file
