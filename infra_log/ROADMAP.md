# MCode Benchmark Roadmap

## KDD 2025 Submission Plan

**Target:** KDD 2025 Datasets and Benchmarks Track
- Abstract deadline: **Feb 1st, 2026**
- Paper deadline: **Feb 8th, 2026**

**Title:** Evaluating Coding Agents on Repository-Level Translation via Implementation-Agnostic Testing

---

### Week 1 (Jan 18-24): Expand Benchmark Suite

**Goal:** Add 3-5 new challenging benchmarks (>30K LOC)

| Candidate | Language | LOC Est. | Interface |
|-----------|----------|----------|-----------|
| ledger | C++ | 50K+ | CLI |
| comrak | Rust | 20K+ | CLI |
| goldmark | Go | 15K+ | CLI |

**For each benchmark:**
1. Run `init_benchmark.py` to create structure
2. Clone source repo to `workspace/src/`
3. Adapt tests to pytest (implementation-agnostic)
4. Create Dockerfile.dev, validate source passes 100%

---

### Week 2 (Jan 25-31): Run Experiments

**Goal:** Complete experiments on expanded benchmark suite

- Run 4 agents × 3 runs each on new benchmarks
- Agents: Claude Code, Codex CLI, OpenCode-Claude, OpenCode-OpenAI
- Aggregate results with `scripts/aggregate_results.py`

---

### Week 3 (Feb 1-8): Paper Polish & Submit

**Feb 1:** Submit abstract
**Feb 2-7:** Update tables, create figures, polish prose
**Feb 8:** Final submission

---

## Current State

**Benchmarks:** 10 total (only 2 are >50K LOC)
**Candidate repos:** 16 in `/candidate/`
**Agents tested:** Claude Code, Codex CLI, OpenCode (Claude/GPT-5.2)

---

## Deferred

- Iterative improvement experiments (have initial results)
- Language-agnostic demonstration experiments
- OpenCode with open-source models (Llama, DeepSeek)
- Clone-on-the-fly infrastructure (see `infra_log/CLONE_ON_THE_FLY.md`)

---

## Quick Reference

```bash
# Run experiment
python run_experiment.py experiments/example.yml

# Run agent only
python run_agent.py --agent claude-code --timeout 7200

# Run tests only
python run_benchmarks.py --test dst

# Aggregate results
python scripts/aggregate_results.py
```

| File | Purpose |
|------|---------|
| `run_experiment.py` | Orchestrate full experiment |
| `run_agent.py` | Run AI agent on benchmarks |
| `run_benchmarks.py` | Test implementations |
| `agents.yml` | Agent versions and model config |
| `experiments/*.yml` | Experiment configs |

---

## Completed Phases

| Phase | Date | Summary |
|-------|------|---------|
| Multi-Agent Support | 2025-12-27 | Claude Code, Codex CLI, Gemini CLI |
| Results Processing | 2025-12-31 | Paper tables, unified result schema |
| Cost Tracking | 2025-12-31 | Token-based cost calculation |
| Experiment Orchestration | 2025-12-30 | YAML configs, workspace isolation |
| Benchmark Validation | 2025-12-31 | 10 benchmarks verified |
| Prompt Templates | 2026-01-02 | v1/v2 template system |
