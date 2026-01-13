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
- [x] ~~**Workspace isolation** - Copy workspace per experiment~~ ✅
- ~~Batch runs, run-id, progress tracking~~ - Moved to Future Work (current workflow sufficient)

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

## Current Priority (2026-01-09)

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

### Completed ✅
- [x] **Re-run all agents with new prompt (anti-cheat)**
  - [x] Claude Code - re-run all 10 benchmarks
  - [x] Codex CLI - re-run all 10 benchmarks
  - ~~Gemini CLI~~ - excluded from experiments
- [x] **Multiple runs for valid agents** - 3 runs per agent-benchmark pair, report mean ± std
- [x] **Cost tracking for all agents** - Claude Code and Codex CLI with accurate pricing
- [x] **Detailed failure analysis** - Build failures categorized, test failure patterns analyzed

### Completed ✅ (OpenCode Experiments)
- [x] **Add OpenCode agent support** (2026-01-09)
  - Added opencode-claude and opencode-openai agent configurations to `agents.yml`
  - OpenCode CLI v1.1.4 with permission auto-allow config
  - Completed 6 experiment runs:
    - 3 runs with Claude Opus 4.5: **69.9% ± 7.0%** avg pass rate
    - 3 runs with GPT-5.2: **54.4% ± 11.1%** avg pass rate
  - Results aggregated via `scripts/aggregate_results.py --filter opencode`

### Known Issues
- [ ] **OpenCode manual execution hangs** - OpenCode experiments can only be run via Claude Code. When run manually (e.g., `python run_experiment.py`), the agent gets stuck forever and generates no output. Needs investigation.

---

## Definition of Done (Remaining Tasks)

### Priority 1: Required for Paper
- [ ] **Demonstrate language-agnostic property** - Small experiment with subset of repos showing same tests work for different target languages (e.g., jq → gojq AND jq → jaq)
- [ ] **Paper writing** - Write up results and methodology

### Priority 2: Before Public Release
- [ ] **Reproduced by team members** - Experiments reproduced independently by other team members
- [ ] **Repo cleanup** - Remove candidate repos from mono repo, clean up experimental artifacts

### Priority 3: Expand Coverage
- [ ] **Add more benchmark repos** - Expand benchmark suite with additional translation tasks
- [ ] **Validate experimental results & metadata** - Verify LOC counts, test counts, and other metadata are accurate
- [ ] **OpenCode with open-source models** - Run experiments with OpenCode using open-source models (e.g., Llama, DeepSeek)

### Deferred (Post-Paper)
- [x] **Iteration limit experiments (Ralph Wiggum / For loop with -r)** - Partially complete via Ralph Wiggum style method
- [x] **More agents (open-source options)** - OpenCode added with Claude and GPT backends
- [ ] Cost tracking for OpenCode - Currently $0 (OpenCode doesn't report token usage in compatible format)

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
