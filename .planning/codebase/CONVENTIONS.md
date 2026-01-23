# Coding Conventions

**Analysis Date:** 2026-01-23

## Naming Patterns

**Files:**
- snake_case for Python files: `run_benchmarks.py`, `run_agent.py`, `run_experiment.py`
- snake_case for scripts: `init_benchmark.py`, `generate_metadata.py`, `aggregate_results.py`
- snake_case for test files: `test_api.py`, `test_jq.py`, `test_gitleaks.py`
- YAML config files: `benchmark.yml`, `metadata.yml`, `agents.yml`

**Functions:**
- snake_case for all functions: `load_benchmark_config()`, `run_tests_for_benchmark()`, `discover_benchmarks()`
- Verb-noun pattern for actions: `load_config()`, `save_metadata()`, `generate_prompt()`
- Leading underscore for private/internal: `_run_cli()`, `_build_result()`

**Variables:**
- snake_case for all variables: `benchmark_dir`, `test_result`, `agent_config`
- ALL_CAPS for constants: `EXCLUDE_DIRS`, `DEFAULT_TEMPLATE_VERSION`, `TEXT_FILE_NAME`

**Classes:**
- PascalCase for classes: `BenchmarkRunner`, `AgentRunner`, `ImplConfig`, `TestResult`
- Runner suffix for execution classes: `BenchmarkRunner`, `AgentRunner`, `JqRunner`, `GitleaksRunner`

**Types:**
- Dataclasses for configuration/result objects: `@dataclass class ImplConfig`, `@dataclass class TestResult`
- Type hints used throughout: `def load_config(config_path: Path) -> dict:`

## Code Style

**Formatting:**
- No automated formatter detected in repository
- 4-space indentation (Python standard)
- Line length appears to be around 100-120 characters max
- Blank line between function definitions
- Two blank lines between class definitions

**Linting:**
- No linting configuration files detected (.eslintrc, .flake8, ruff.toml, etc.)
- Code follows PEP 8 conventions implicitly

## Import Organization

**Order:**
1. Standard library imports (os, sys, json, subprocess, time, re, shutil, argparse)
2. Third-party imports (yaml, tomllib, pytest, requests, jinja2)
3. Local imports (from run_agent import, from run_benchmarks import)

**Example from `run_experiment.py`:**
```python
import yaml
import json
import shutil
import sys
import argparse
from concurrent.futures import ProcessPoolExecutor, as_completed
from datetime import datetime
from pathlib import Path
from typing import Dict, List, Optional

from run_agent import run_agent_for_benchmark, process_agent_config
from run_benchmarks import run_tests_for_benchmark
```

**Path Aliases:**
- None used. All imports are relative or absolute paths.

## Error Handling

**Patterns:**
- Try/except for file operations and subprocess calls
- Explicit error messages with context
- Return None or empty dict on failure rather than raising

**Example from `run_benchmarks.py`:**
```python
try:
    shutil.copytree(workspace_path, self.temp_workspace)
except (PermissionError, shutil.Error):
    try:
        run_cmd(["sudo", "cp", "-r", str(workspace_path), str(self.temp_workspace)], capture_output=True)
        # ... fix ownership
    except Exception as copy_error:
        print(f"  ❌ Failed to copy workspace: {copy_error}")
        return False
```

**Exit codes:**
- sys.exit(0) for success
- sys.exit(1) for failure
- Docker exit codes respected (0 = success, 1 = failure)

## Logging

**Framework:** Print statements (no logging framework)

**Patterns:**
- Status indicators: `✅`, `❌`, `⚠️` for visual feedback
- Indented output for nested operations: `  Building...`, `    ✓ Build successful`
- Separator lines for sections: `print("="*70)`
- Progress messages: `print(f"[{benchmark_id}] {config.name}")`

**Example:**
```python
print(f"  Testing {dir_name} ({impl.language})...")
if test_success:
    print(f"    ✅ Tests passed: {passed}/{runnable} ({test_time:.1f}s)")
else:
    print(f"    ❌ Tests failed: {passed}/{runnable} ({test_time:.1f}s)")
```

## Comments

**When to Comment:**
- Module-level docstrings for all Python files
- Class docstrings explaining purpose
- Function docstrings for public functions
- Inline comments for complex logic or ported code

**JSDoc/TSDoc:**
- Python docstrings follow Google style (description + Args/Returns)
- Triple-quoted strings for all docstrings

**Example:**
```python
def run_agent_for_benchmark(
    benchmark_name: str,
    benchmark_dir: Path,
    agent_config: dict,
    output_dir: Path,
    timeout: int = 3600,
    workspace_dir: Path = None,
    template_version: str = None,
    iterations: int = 1
) -> dict:
    """
    Run agent for a single benchmark. Designed to be called from run_experiment.py.

    Args:
        benchmark_name: Name of the benchmark
        benchmark_dir: Path to benchmark directory (e.g., dataset/jq-gojq)
        agent_config: Agent configuration dict (from agents.yml, already processed)
        output_dir: Directory to save agent_log.jsonl
        timeout: Timeout in seconds (per iteration)
        workspace_dir: Optional custom workspace path for isolation
        template_version: Template version for prompt generation (None = use existing prompt.md)
        iterations: Number of iterations to run (default: 1, for Ralph Wiggum experiments)

    Returns:
        dict with keys: success, elapsed_seconds, commits, termination_reason, iterations_completed
    """
```

## Function Design

**Size:** Functions typically 20-50 lines, larger functions broken into helpers

**Parameters:**
- Path objects preferred over strings for file paths
- Optional parameters have default values
- Dict for configuration objects
- Type hints on all parameters

**Return Values:**
- dict for complex return data
- Optional[T] when None is a valid return
- bool for success/failure
- Dataclasses for structured results

## Module Design

**Exports:**
- No `__all__` defined; all public functions available
- Private functions prefixed with underscore

**Barrel Files:**
- Not used. Each module is self-contained.

## Subprocess Execution

**Pattern for running external commands:**
```python
def run_cmd(cmd: list, **kwargs) -> subprocess.CompletedProcess:
    """Run a command and return the result."""
    return subprocess.run(cmd, **kwargs)
```

**Docker commands:**
```python
result = run_cmd(
    ["docker", "compose", "-f", str(self.temp_compose_file), "up", "--build", "-d"],
    cwd=self.benchmark_dir,
    capture_output=True,
    text=True
)
```

## Configuration Loading

**YAML files:**
```python
with open(benchmark_file) as f:
    config = yaml.safe_load(f)
```

**TOML files (Python 3.11+):**
```python
import tomllib
with open(config_path, 'rb') as f:
    return tomllib.load(f)
```

## JSON Output

**Writing JSONL files:**
```python
with open(results_file, 'w') as f:
    for r in results:
        f.write(json.dumps(r) + "\n")
```

**Writing JSON with indentation:**
```python
with open(result_file, 'w') as f:
    json.dump(result, f, indent=2)
```

---

*Convention analysis: 2026-01-23*
