---
description: Evaluate multiple GitHub repositories in parallel
argument-hint: <file-with-urls-or-space-separated-urls>
allowed-tools: Task, Bash, Read, Write
---

Evaluate multiple GitHub repositories against benchmark selection criteria in parallel.

## Input

Either:
- A file path containing one GitHub URL per line
- Space-separated GitHub URLs as arguments

## Process

1. **Parse input** to get list of GitHub URLs
   - If argument is a file path, read URLs from file (one per line, skip empty lines and comments starting with #)
   - Otherwise, treat arguments as space-separated URLs

2. **Spawn parallel subagents** using the Task tool
   - For each URL, spawn a Task with `subagent_type: "general-purpose"`
   - Run ALL Task calls in a SINGLE message to enable parallel execution
   - Each subagent should:
     - Clone the repo to `/tmp/benchmark-eval-<repo-name>/`
     - Count LOC with: `cloc --exclude-dir=node_modules,target,build,dist,vendor,.git,__pycache__`
     - Evaluate against criteria in SELECTING_BENCHMARKS.md
     - Save report to `candidates/<repo-name>/evaluation.md`

3. **Summarize results** after all agents complete
   - List each repo with its recommendation (ACCEPT/REJECT/NEEDS DISCUSSION)

## Example Task prompt for each repo

```
Evaluate the GitHub repository at <URL> as a benchmark candidate.

1. Clone: `rm -rf /tmp/benchmark-eval-<name> && git clone <URL> /tmp/benchmark-eval-<name> --depth 1 --recurse-submodules`

2. Count LOC: `cloc --exclude-dir=node_modules,target,build,dist,vendor,.git,__pycache__ /tmp/benchmark-eval-<name>`

3. Evaluate against criteria:
   - Interface type: CLI, REST API, gRPC, or file processor? (No libraries/GUIs)
   - Test suite: Good coverage of implementation-agnostic tests?
   - Deterministic: Same input → same output?
   - Self-contained: No database/auth/external services?
   - Size: 50k-200k LOC?

4. Check bonus factors: alternative implementation, documentation, maintenance

5. Save report to candidates/<repo-name>/evaluation.md with recommendation

Return the recommendation (ACCEPT/REJECT/NEEDS DISCUSSION) and brief reasoning.
```

## Output

Summary table:

| Repository | LOC | Recommendation | Notes |
|------------|-----|----------------|-------|
| repo-1 | 65k | ACCEPT | CLI tool, good tests |
| repo-2 | 250k | REJECT | Too large |
| ... | ... | ... | ... |
