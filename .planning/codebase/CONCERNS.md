# Codebase Concerns

**Analysis Date:** 2026-01-23

## Tech Debt

**Duplicated test.py files across benchmarks:**
- Issue: Each benchmark has its own `test.py` with copy-pasted boilerplate logic that duplicates functionality already in `run_benchmarks.py`.
- Files: `dataset/tokei/test.py`, `dataset/httpie-xh/test.py`, `dataset/taskwarrior/test.py`, `dataset/gitleaks/test.py`
- Impact: Maintenance burden - changes to test infrastructure must be made in multiple places. Divergent behavior possible.
- Fix approach: Remove individual `test.py` files; use centralized `run_benchmarks.py` exclusively.

**Incomplete benchmark structures (ledger, lz4):**
- Issue: Benchmarks missing `benchmark.yml`, `metadata.yml`, and `Dockerfile.dev` - only have `workspace/` and `tests/` directories.
- Files: `dataset/ledger/`, `dataset/lz4/`
- Impact: These benchmarks cannot be run by the benchmark runner; they are effectively orphaned.
- Fix approach: Either complete the configuration files or remove from dataset directory.

**Hardcoded sleep values for startup timing:**
- Issue: Fixed `time.sleep()` calls used for server/container startup instead of health checks.
- Files: `run_benchmarks.py:263` (2s), `run_benchmarks.py:391` (startup_wait), `dataset/*/test.py:115` (2s)
- Impact: Flaky tests on slower systems; wasted time on fast systems. Non-deterministic behavior.
- Fix approach: Implement retry-based health check polling instead of fixed sleeps.

**Bare except clauses in scripts:**
- Issue: Multiple `except:` or `except Exception:` clauses that swallow errors silently.
- Files: `scripts/generate_metadata.py:56`, `scripts/generate_metadata.py:74`, `scripts/verify_statistics.py:94`, `run_benchmarks.py:299`
- Impact: Debugging difficulty - errors are hidden. May mask real issues.
- Fix approach: Catch specific exceptions; log errors before suppressing.

**Permission handling via sudo and chmod 777:**
- Issue: Using `sudo` for file operations and setting 777 permissions to work around Docker root ownership issues.
- Files: `run_benchmarks.py:186-192` (sudo copy), `run_benchmarks.py:295-298` (chmod 777 inside container)
- Impact: Security concern in production; not portable across environments. May fail if sudo requires password.
- Fix approach: Run Docker containers with user namespace remapping or explicit UID/GID matching.

**Global variables in test.py scripts:**
- Issue: Using global variables `TEMP_WORKSPACE` and `TEMP_COMPOSE_FILE` for state management.
- Files: `dataset/tokei/test.py:19-20`, `dataset/*/test.py`
- Impact: Not thread-safe; difficult to reason about cleanup. Global state anti-pattern.
- Fix approach: Encapsulate in class with proper cleanup context manager.

## Known Bugs

**docker-compose vs docker compose command inconsistency:**
- Symptoms: Some benchmark test.py files use deprecated `docker-compose` command while run_benchmarks.py uses `docker compose`.
- Files: `dataset/tokei/test.py:65`, `dataset/*/test.py` vs `run_benchmarks.py:145`
- Trigger: Running on systems with only Docker Compose V2 (plugin) installed.
- Workaround: Install docker-compose standalone or update test.py files.

**Port conflict detection is incomplete:**
- Symptoms: Error messages mention port 3000 specifically even though ports are configurable.
- Files: `run_benchmarks.py:256-258`
- Trigger: Run benchmark using non-3000 port that conflicts.
- Workaround: Manually check port availability before running.

## Security Considerations

**API keys stored in plain text .env file:**
- Risk: API keys for Anthropic, OpenAI, and other services stored in `.env` file which could be accidentally committed.
- Files: `.env`, `.env.example`
- Current mitigation: `.env` is in `.gitignore`
- Recommendations: Add pre-commit hook to prevent committing `.env`; consider secret manager integration.

**Docker containers run as root:**
- Risk: Containers run processes as root, creating files owned by root on host filesystem.
- Files: `benchmark-skeleton/Dockerfile.dev`, all `Dockerfile.dev` in benchmarks
- Current mitigation: chmod 777 hack in cleanup
- Recommendations: Use `USER` directive in Dockerfile; implement proper UID/GID mapping.

**Agent commands use --dangerously-skip-permissions:**
- Risk: Agent CLI tools run with all permissions bypassed, allowing arbitrary code execution.
- Files: `agents.yml:10` (Claude), `agents.yml:34` (Codex)
- Current mitigation: Runs inside Docker container
- Recommendations: Document the security model; ensure container isolation is sufficient.

## Performance Bottlenecks

**Sequential benchmark execution by default:**
- Problem: Benchmarks run sequentially even when parallel execution is possible.
- Files: `run_experiment.py:344-357`
- Cause: `parallel` config defaults to 1; code structure supports parallelism but not enabled.
- Improvement path: Increase default parallel workers; ensure Docker resources are sufficient.

**Full workspace copy for each test run:**
- Problem: Entire workspace directory copied before each test, including large source repositories.
- Files: `run_benchmarks.py:174-196`, `run_experiment.py:105-123`
- Cause: Need for test isolation requires workspace copy.
- Improvement path: Use COW filesystem snapshots; implement incremental copy; cache Docker layers.

**Docker image rebuilds on every test:**
- Problem: `--build` flag forces image rebuild for each benchmark run.
- Files: `run_benchmarks.py:250`, `dataset/*/test.py:114`
- Cause: Ensuring latest Dockerfile changes are applied.
- Improvement path: Use build cache properly; only rebuild when Dockerfile changes.

## Fragile Areas

**pytest output parsing with regex:**
- Files: `run_benchmarks.py:322-359`
- Why fragile: Parses pytest text output with regex patterns; will break if pytest format changes.
- Safe modification: Add unit tests for parsing; consider using pytest-json-report plugin.
- Test coverage: No dedicated tests for parse_pytest_output function.

**Jinja2 template placeholder replacement:**
- Files: `scripts/init_benchmark.py:31-46`, `generate_prompts.py:90-136`
- Why fragile: String replacement assumes specific placeholder format; no validation.
- Safe modification: Add schema validation for benchmark.yml; test template rendering.
- Test coverage: None.

**Agent log parsing for cost extraction:**
- Files: `scripts/aggregate_results.py:47-119`
- Why fragile: Assumes specific JSON structure from each agent's output format.
- Safe modification: Add version checking; implement fallback for unknown formats.
- Test coverage: None.

## Scaling Limits

**Single-threaded pytest execution:**
- Current capacity: Tests run sequentially within each benchmark.
- Limit: Large test suites (e.g., jq-gojq with 1000+ tests) take significant time.
- Scaling path: Enable pytest-xdist for parallel test execution within benchmarks.

**ProcessPoolExecutor for parallelism:**
- Current capacity: Parallel benchmarks limited by process pool.
- Limit: Memory pressure with many parallel processes; Docker resource contention.
- Scaling path: Use container orchestration (Kubernetes) for distributed execution.

## Dependencies at Risk

**CLI tool version pinning:**
- Risk: Pinned versions of claude-code, gemini-cli, codex may become unavailable or incompatible.
- Files: `agents.yml:6,15,30`
- Impact: Experiments become non-reproducible if packages are unpublished.
- Migration plan: Archive package tarballs; document fallback installation procedures.

**Deprecated docker-compose command:**
- Risk: Standalone `docker-compose` is deprecated in favor of `docker compose` plugin.
- Files: `dataset/*/test.py`
- Impact: Will fail on newer Docker installations.
- Migration plan: Update all scripts to use `docker compose` (with space).

## Missing Critical Features

**No test result caching:**
- Problem: No mechanism to cache and reuse test results for unchanged code.
- Blocks: Efficient iterative development; quick re-runs of experiments.

**No benchmark validation:**
- Problem: No automated validation that benchmarks are properly configured and runnable.
- Blocks: CI/CD integration; prevents catching broken benchmarks before experiments.

**No cost budgeting or limits:**
- Problem: No mechanism to cap API costs for agent runs; experiments can exhaust credits.
- Blocks: Safe automated experiment scheduling.

## Test Coverage Gaps

**Core runner logic:**
- What's not tested: `run_benchmarks.py`, `run_agent.py`, `run_experiment.py` have no unit tests.
- Files: All three main runners
- Risk: Regressions in benchmark infrastructure go unnoticed.
- Priority: High - these are the core orchestration scripts.

**Template generation:**
- What's not tested: `generate_prompts.py` Jinja2 template rendering.
- Files: `generate_prompts.py`, `templates/`
- Risk: Malformed prompts sent to agents.
- Priority: Medium.

**Results aggregation:**
- What's not tested: `scripts/aggregate_results.py` parsing and table generation.
- Files: `scripts/aggregate_results.py`
- Risk: Incorrect metrics reported for experiments.
- Priority: Medium.

---

*Concerns audit: 2026-01-23*
