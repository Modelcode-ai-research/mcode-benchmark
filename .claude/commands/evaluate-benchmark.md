---
description: Evaluate if a GitHub repository is a good benchmark candidate
argument-hint: <github-url>
allowed-tools: Bash, Read, Grep, Glob, WebFetch
---

Evaluate the GitHub repository at $ARGUMENTS against our benchmark selection criteria.

## Steps

1. **Clone the repository** to `/tmp/benchmark-eval/`
   ```bash
   rm -rf /tmp/benchmark-eval && git clone $ARGUMENTS /tmp/benchmark-eval --depth 1 --recurse-submodules
   ```

2. **Count LOC** using cloc with standard exclusions:
   ```bash
   cloc --exclude-dir=node_modules,target,build,dist,vendor,.git,__pycache__ /tmp/benchmark-eval
   ```

3. **Analyze against selection criteria** (see SELECTING_BENCHMARKS.md):

   - **Interface type**: Is it CLI, REST API, gRPC, or file processor? (No libraries or GUIs)
   - **Test suite**: Does it have good coverage of implementation-agnostic tests or easily convertible tests?
   - **Deterministic behavior**: Same input → same output, or tests handle variability?
   - **Self-contained**: No database, auth, or external service dependencies?
   - **Size**: LOC between 50k - 200k?

4. **Check for bonus factors**:
   - Alternative implementation exists in another language?
   - Well-documented?
   - Actively maintained?

5. **Save evaluation report** to `candidates/<repo-name>/evaluation.md`

## Output Format

Write the following report to `candidates/<repo-name>/evaluation.md`:

```markdown
# Benchmark Candidate Evaluation: [repo-name]

**URL**: [github-url]
**Evaluated**: [date]

## Required Criteria
| Criteria | Status | Notes |
|----------|--------|-------|
| Interface type | ✅/❌ | [CLI/API/etc or why not] |
| Test suite | ✅/❌ | [count, convertibility] |
| Deterministic | ✅/❌ | [notes] |
| Self-contained | ✅/❌ | [dependencies found] |
| Size (50k-200k LOC) | ✅/❌ | [actual LOC from cloc] |

## Bonus Factors
- Alternative implementation: [yes/no, link if exists]
- Documentation: [quality assessment]
- Maintenance: [last commit, activity level]

## Recommendation
[ACCEPT / REJECT / NEEDS DISCUSSION]

[Brief reasoning]
```

Also display the summary in the conversation.
