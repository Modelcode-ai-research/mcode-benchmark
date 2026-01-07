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

## Phase 2: Results Processing ✅ COMPLETE

**Date:** 2025-12-31

### Completed Tasks
- [x] Create `scripts/aggregate_results.py` - Generate paper tables and unified results
- [x] Define unified result schema with all metrics
- [x] Generate Table 1: Main Results by Agent
- [x] Generate Table 2: Per-Benchmark Breakdown with cost

### Output Files
```
experiments/results/
├── all_results.jsonl           # Unified results, one per benchmark
├── table1_main_results.json    # Aggregated by agent
├── table2_benchmark_breakdown.json  # Per benchmark × agent
└── tables.md                   # Markdown tables for paper
```

### Usage
```bash
python3 scripts/aggregate_results.py
```

---

## Phase 3: Cost Tracking ✅ COMPLETE

**Date:** 2025-12-31

### Completed Tasks
- [x] Extract cost/tokens from Claude Code output - uses actual `total_cost_usd`
- [x] Calculate cost for Codex CLI from token counts with GPT-5.2 pricing
- [x] Calculate cost for Gemini CLI from token counts with Gemini 2.5 Pro pricing
- [x] Add `cost_usd` and token counts to result schema

### Pricing Used (December 2025)
| Model | Input | Output | Cached |
|-------|-------|--------|--------|
| Claude Opus 4.5 | (actual from API) | | |
| GPT-5.2 | $1.75/1M | $14.00/1M | $0.175/1M |
| Gemini 2.5 Pro | $1.25/1M | $10.00/1M | $0.125/1M |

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
- [x] ~~**Workspace isolation** - Copy workspace per experiment~~ ✅ Done

---

## Phase 5: Iteration Limit (Experiment 0B) ⏳ DEFERRED

**Note:** Deferred per user request. May be implemented later.

### Tasks
- [ ] Define what "iteration" means (turns? tool calls? fix attempts?)
- [ ] Add `--max-iterations` parameter
- [ ] Implement iteration counting per agent
- [ ] Support N=1, N=5, N=10, N=20, N=∞ configurations

---

## Phase 6: Benchmark Validation ✅ COMPLETE

**Date:** 2025-12-31

### Completed Tasks
- [x] Verify all 10 benchmarks are ready for experiments
- [x] Run source tests to ensure 100% pass rate
- [x] Document benchmark metadata (LOC, test count) in metadata.yml
- [x] Ensure all Dockerfiles have Node.js for agent CLI installation

---

## Phase 7: Prompt Template System ✅ COMPLETE

**Date:** 2026-01-02

### Completed Tasks
- [x] Create versioned template system (`templates/v1/`, `templates/v2/`)
- [x] Implement Jinja2-based template rendering in `generate_prompts.py`
- [x] Add on-the-fly prompt generation in `run_agent.py`
- [x] Support `template_version` in experiment config
- [x] Record template version in experiment results

### Template Versions
| Version | Description |
|---------|-------------|
| v1 | Original minimal template (backward compatible) |
| v2 | Improved "drop-in replacement" emphasis, test warnings |

### Usage
```yaml
# In experiment config
template_version: v2    # Use improved templates

# Or omit for backward compatibility (uses existing prompt.md)
```

### Key Improvements in v2
- Emphasizes "drop-in replacement" and interface compatibility
- Warns that automated tests verify exact behavior
- Lists specific deviations that cause failures (CLI vs server)
- Includes anti-cheating constraints

---

## Current Priority (2026-01-03)

Based on goal: Paper submission with validated experimental results

### Paper Goal & Contributions

**Title:** Functional Equivalence Through Language-Agnostic Interface Testing: A New Paradigm for Code Translation Benchmarks

**Key Differentiators from Existing Work:**
- SWE-bench: Issue fixing, not translation
- TransRepo/RepoTransBench: Single language pair, small repos (~100s LOC), target-language tests
- **Ours:** 7 languages, large repos (up to 127K LOC), language-agnostic hidden tests

### Completed ✅
1. ~~**Workspace Isolation** - Copy workspace per experiment~~ ✅
2. ~~**Run Codex CLI** - Full experiment completed~~ ✅
3. ~~**Benchmark Validation** - All 10 benchmarks validated~~ ✅
4. ~~**Gemini CLI Setup** - Vertex AI ADC + OAuth credentials~~ ✅
5. ~~**Results Processing (Phase 2)** - Paper tables generated~~ ✅
6. ~~**Cost Tracking (Phase 3)** - All agents with accurate pricing~~ ✅
7. ~~**Gemini CLI Experiment** - Completed with gemini-3-flash-preview~~ ✅
8. ~~**Prompt Template System (Phase 7)** - Versioned templates with on-the-fly generation~~ ✅
9. ~~**Investigate Codex CLI behavior** - Confirmed cheating (wrapping src code)~~ ✅
10. ~~**Update prompt with anti-cheat instruction** - Added to v2 templates~~ ✅

### Must Do (Critical for Paper)
- [ ] **Re-run all agents with new prompt (anti-cheat)**
  - [ ] Claude Code - re-run all 10 benchmarks
  - [ ] Codex CLI - re-run all 10 benchmarks
  - [ ] Gemini CLI - re-run all 10 benchmarks (also fix scaffold issues)

### Should Do (Strengthens Paper)
- [ ] **Multiple runs for valid agents** *(Priority 1)*
  - At least 3 runs per agent-benchmark pair
  - Report mean ± std deviation
- [ ] **Demonstrate language-agnostic property** *(Priority 2)*
  - Show same benchmark tests work for different target languages
- [ ] **Cost tracking for all agents** *(Priority 3)*
  - Currently only have Claude Code costs

### Nice to Have (If Time Permits)
- [ ] **Detailed failure analysis** *(Priority 1)*
  - Categorize build failures
  - Analyze test failure patterns
  - Document agent-specific failure modes
- [ ] **Add Cursor agent support** *(Priority 2)*
  - Research Cursor CLI/API integration options
  - Add cursor agent configuration to `agents.yml`
  - Implement cost tracking for Cursor
  - Run experiments with Cursor agent
- [ ] More agents (open-source options)
- [ ] Ablation studies
- [ ] Fine-grained metrics beyond pass rate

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
| `templates/v1/` | Original prompt templates |
| `templates/v2/` | Improved prompt templates |
| `generate_prompts.py` | Generate prompts from templates |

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

---

## Future Work

These items are deferred for potential future implementation:

### Infrastructure Improvements
- [ ] **Share pre-built Docker images** - Push images to registry (Docker Hub/ECR) for faster setup
- [ ] **Git clone workspace initialization** - Replace bundled source code with git clone
  - Currently: ~850MB of source code committed in `workspace/src/` directories
  - Proposed: Store `git_repo` + `git_ref` (tag/commit SHA) in `benchmark.yml`
  - Create `setup_workspace.py` script to clone repos on first use
  - Benefits: Smaller repo, clear provenance, works for public release
  - Requirements: Pin to specific commit/tag for reproducibility

### Benchmark-Specific
- [ ] **charcoal-cli skipped tests** - Fix conditional test skipping based on scene type (21 tests skipped per run)

### Experiment Design
- [ ] **Iteration limit experiments** - Support N=1, N=5, N=10, N=20, N=∞ configurations
- [ ] **Multiple runs for statistical reliability** - N=3-5 runs per agent/benchmark
- [ ] **Rerun crashed Codex experiments** - First Codex run (`20260104_144023_test-v3-codex`) had Exit 137 (SIGKILL) crashes on 4 benchmarks: charcoal-cli, gitleaks, httpie-xh, jmespath. Need to investigate cause (Docker memory limit? Agent crash?) and rerun.
