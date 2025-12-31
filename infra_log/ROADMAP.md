# Experiment Infrastructure Roadmap

This document tracks all implementation phases for the MCode benchmark experiment infrastructure.

---

## Phase 1: Multi-Agent Support ✅ COMPLETE

**Date:** 2025-12-27
**Log:** `2025-12-27_phase1_multi_agent_support.md`

### Completed Tasks
- [x] Add `--agent` parameter to `run_agent.py`
- [x] Create agent configuration structure
- [x] Add commit counting after agent completes
- [x] Record `termination_reason` (success/timeout/error)
- [x] Runtime CLI installation (install only selected agent)
- [x] Codex CLI fixes (auth, sandbox bypass, git repo check)
- [x] Version pinning via `agents.yml`

### Agents Supported
| Agent | CLI Package | Status |
|-------|-------------|--------|
| Claude Code | `@anthropic-ai/claude-code` | ✅ Tested |
| Gemini CLI | `@google/gemini-cli` | ✅ Tested (Vertex AI ADC) |
| Codex CLI | `@openai/codex` | ✅ Tested |

---

## Phase 2: Results Processing ⏳ PENDING

### Tasks
- [ ] Create `scripts/merge_results.py` - Join agent logs with test results
- [ ] Create `scripts/aggregate_results.py` - Generate paper tables
- [ ] Define unified result schema matching experiment design doc

### Expected Output Schema
```json
{
  "agent": "claude-code",
  "benchmark": "jq-gojq",
  "run_id": 1,
  "build_success": true,
  "tests_passed": 782,
  "tests_total": 847,
  "pass_rate": 0.923,
  "cost_usd": 15.30,
  "time_seconds": 2847,
  "commits": 34,
  "termination_reason": "success"
}
```

---

## Phase 3: Cost Tracking ⏳ PENDING

### Tasks
- [ ] Extract cost/tokens from Claude Code output (stream-json)
- [ ] Extract cost/tokens from Gemini CLI output
- [ ] Extract cost/tokens from Codex CLI output
- [ ] Add `cost_usd` and token counts to result schema

---

## Phase 4: Experiment Orchestration ✅ COMPLETE

**Date:** 2025-12-30
**Log:** `2025-12-27_phase4_experiment_orchestration.md`

### Completed Tasks
- [x] Create experiment config schema (YAML files in `experiments/`)
- [x] Create `run_experiment.py` - Orchestrates agent + test runs
- [x] Refactor `run_agent.py` with importable `run_agent_for_benchmark()` function
- [x] Refactor `run_benchmarks.py` with importable `run_tests_for_benchmark()` function
- [x] Generate `summary.jsonl` with aggregated results
- [x] Create example experiment configs (`example.yml`, `claude-code-full.yml`)

### Deferred Tasks
- [ ] Support batch runs: all agents × all benchmarks × N repetitions
- [ ] Add `--run-id` parameter for repeated runs
- [ ] Add progress tracking and resume capability
- [ ] **Workspace isolation** - Copy workspace per experiment to allow parallel agent runs (currently blocked by shared workspace/dst)

---

## Phase 5: Iteration Limit (Experiment 0B) ⏳ DEFERRED

**Note:** Deferred per user request. May be implemented later.

### Tasks
- [ ] Define what "iteration" means (turns? tool calls? fix attempts?)
- [ ] Add `--max-iterations` parameter
- [ ] Implement iteration counting per agent
- [ ] Support N=1, N=5, N=10, N=20, N=∞ configurations

---

## Phase 6: Benchmark Validation ⏳ PENDING

### Tasks
- [ ] Verify all 10+ benchmarks are ready for experiments
- [ ] Run source tests to ensure 100% pass rate
- [ ] Document benchmark metadata (LOC, test count)
- [ ] Ensure all Dockerfiles have Node.js for agent CLI installation

---

## Current Priority (2025-12-31)

Based on goal: solid experiment framework → data for paper

### Immediate
1. ~~**Workspace Isolation** - Copy workspace per experiment to enable parallel agent runs and repeated experiments~~ ✅ COMPLETE
2. ~~**Run Codex CLI** - After isolation implemented, run in background~~ ✅ COMPLETE
3. **Benchmark Validation** - Fix issues (e.g., toml build failure), verify src passes 100%
4. ~~**Gemini CLI Setup** - Configured with Vertex AI ADC authentication, tested on hello-world-api (100% pass rate)~~ ✅ COMPLETE

### Then
5. **Prompt Iteration** - Improve prompts to avoid issues like:
   - Agents "cheating" by using external libraries (e.g., Codex using `jmespath` crate)
   - Agents not examining src test files for guidance
   - Make benchmark instructions reliable and robust
6. **Multiple Runs** - Run each benchmark × agent pair multiple times (N=3 or N=5) for statistical reliability
7. **Cost Tracking (Phase 3)** - Extract tokens/cost from agent logs
8. **Results Processing (Phase 2)** - Aggregate into paper tables
9. **Error Analysis** - Re-test capability, inspect failures

---

## Quick Reference

### Run Full Experiment (Recommended)
```bash
# Run experiment from config file
python run_experiment.py experiments/example.yml
python run_experiment.py experiments/claude-code-full.yml
```

### Run Agent Only
```bash
# Run with specific agent
python run_agent.py --agent claude-code
python run_agent.py --agent gemini-cli
python run_agent.py --agent codex-cli

# With custom timeout
python run_agent.py --agent claude-code --timeout 7200
```

### Run Tests Only
```bash
python run_benchmarks.py --test dst
```

### Key Files
| File | Purpose |
|------|---------|
| `run_experiment.py` | Orchestrate full experiment (agent + tests) |
| `run_agent.py` | Run AI agent on benchmarks |
| `run_benchmarks.py` | Test implementations |
| `agents.yml` | Agent versions and model config |
| `experiments/*.yml` | Experiment configuration files |
| `config.toml` | Benchmark selection (for standalone runs) |

---

## Experiment Design Reference

Based on `experiment design.pdf`:

### Table 1: Main Results (Aggregated)
- Build Success (%)
- Pass Rate (%)
- Avg. Time (min)
- Avg. Cost ($)

### Table 2: Per-Benchmark Breakdown
- Per benchmark results for top agents
- LOC and test count per benchmark

### Table 3: Performance vs. Iteration (Deferred)
- N=1, N=5, N=10, N=20, N=∞
