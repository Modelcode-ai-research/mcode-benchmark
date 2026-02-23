---
description: Search GitHub for potential benchmark candidates
argument-hint: <source-language> [keywords]
allowed-tools: WebSearch, WebFetch, Bash, Write
---

Search for GitHub repositories that could be good benchmark candidates in $1.

## Arguments
- First argument: Source language (e.g., python, go, rust, c, typescript)
- Optional: Additional keywords to narrow search

## Search Strategy

**Target: Large CLI tools (50k-200k LOC)**

1. **Search for mature, feature-rich CLI tools** in the source language:
   - Query: `"$1" cli site:github.com stars:>1000`
   - Query: `"$1" "command line tool" site:github.com stars:>2000`
   - Query: `"written in $1" cli site:github.com stars:>1500`

2. **Categories to AVOID** (usually fail self-contained or determinism criteria):
   - Database clients (require external database)
   - System monitors (non-deterministic - read live system state)
   - Interactive TUIs (curses-based apps like file managers, REPLs)

3. **TUI vs CLI distinction**:
   - ✅ CLI: stdin/stdout/args interface (e.g., jq, prettier)
   - ❌ TUI: Interactive curses/keyboard navigation (e.g., htop, ranger, vim)

## Avoid Similarity with Existing Benchmarks

Check existing benchmarks: `ls dataset/`

**Skip repos that**:
- Solve the same problem as an existing benchmark
- Are in the same narrow category (e.g., another JSON processor if jq exists)
- Have significant functional overlap

## Quick LOC Check

**Before marking a repo as "Promising", verify LOC > 20k:**

```bash
rm -rf /tmp/loc-check && git clone <URL> /tmp/loc-check --depth 1
cloc --exclude-dir=node_modules,target,build,dist,vendor,.git,__pycache__,test,tests /tmp/loc-check
```

Repos under 20k LOC go to "Rejected" with reason "Too small".

## Filtering Criteria

Apply criteria from SELECTING_BENCHMARKS.md:
- Standardized interface (CLI, REST API, gRPC, file processor)
- Adaptable test suite
- Deterministic behavior
- Self-contained (no database, auth, external services)
- Size: 50k-200k LOC
- Not similar to existing benchmarks

## Output

Save results to `candidates/search_$1.md`:

```markdown
# Benchmark Candidate Search: $1

**Date**: [date]
**Search terms**: [terms used]

## Promising Candidates

| Repository | Stars | LOC | Description | Why Promising |
|------------|-------|-----|-------------|---------------|
| [repo-url] | 1.2k | 65k | Brief desc | CLI, has tests, self-contained |
| ... | ... | ... | ... |

## Needs Further Evaluation

| Repository | Stars | Description | Concerns |
|------------|-------|-------------|----------|
| [repo-url] | 800 | Brief desc | May be too large |
| ... | ... | ... | ... |

## Rejected

| Repository | Reason |
|------------|--------|
| [repo-url] | Too small (12k LOC) |
| [repo-url] | Database client - requires external DB |
| [repo-url] | Interactive TUI, not stdin/stdout CLI |
| [repo-url] | Library, not CLI |
| ... | ... |

## Next Steps

Run `/evaluate-benchmarks` on promising candidates:
```
/evaluate-benchmarks <url1> <url2> <url3>
```
```

Also display a summary of the promising candidates in the conversation.
