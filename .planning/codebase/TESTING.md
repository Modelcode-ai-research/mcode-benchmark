# Testing Patterns

**Analysis Date:** 2026-01-23

## Test Framework

**Runner:**
- pytest (version not pinned)
- Config: No pytest.ini or conftest.py at root level; each benchmark has its own `tests/conftest.py`

**Assertion Library:**
- pytest native assertions
- `pytest.raises()` for exception testing

**Run Commands:**
```bash
# Inside Docker container (how benchmarks are tested)
python3 -m pytest --api-port={port} -v --tb=short  # For server benchmarks
python3 -m pytest --work-dir='{dir}' --run-cmd='{cmd}' -v --tb=short  # For CLI benchmarks

# Root level (no tests at repository root)
# Tests are per-benchmark in dataset/{benchmark}/tests/
```

## Test File Organization

**Location:**
- Per-benchmark tests in `dataset/{benchmark}/tests/`
- Tests are HIDDEN from agent (outside workspace/) during translation
- Copied into workspace only during evaluation

**Naming:**
- `test_*.py` for test modules
- `conftest.py` for fixtures
- Supporting libraries in `tests/lib/` subdirectory

**Structure:**
```
dataset/{benchmark}/
├── tests/
│   ├── conftest.py           # Fixtures and pytest hooks
│   ├── test_api.py           # Main test file (for server benchmarks)
│   ├── test_{feature}.py     # Feature-specific tests (for CLI benchmarks)
│   ├── requirements.txt      # Test dependencies (requests, etc.)
│   └── lib/                   # Optional supporting code
│       ├── __init__.py
│       ├── assertions.py
│       ├── git_repo.py
│       └── scenes.py
```

## Test Structure

**Suite Organization:**
```python
class TestFeatureName:
    """Test suite for feature description."""

    def test_01_basic_case(self, fixture_name):
        """Test 1: Basic case description"""
        # Arrange
        # Act
        response = requests.get(f"{api_base_url}/endpoint")
        # Assert
        assert response.status_code == 200

    def test_02_edge_case(self, fixture_name):
        """Test 2: Edge case description"""
        # ...
```

**Patterns:**
- Numbered test methods for ordering: `test_01_`, `test_02_`
- Class-based test organization
- Docstrings with "Test N:" format
- Simple assertion patterns (no BDD frameworks)

## Fixture Patterns

### Server Benchmarks (API Testing)

**Standard fixtures in `conftest.py`:**
```python
def pytest_addoption(parser):
    """Add custom command line options."""
    parser.addoption(
        "--api-port",
        action="store",
        default="3000",
        help="Port where the API is running (default: 3000)",
    )

@pytest.fixture
def api_port(request) -> str:
    """Get the API port from command line options."""
    return request.config.getoption("--api-port")

@pytest.fixture
def api_base_url(api_port: str) -> str:
    """Get the base URL for the API."""
    return f"http://localhost:{api_port}"
```

### CLI Benchmarks (Command Line Testing)

**Standard fixtures in `conftest.py`:**
```python
def pytest_addoption(parser):
    parser.addoption(
        "--work-dir",
        action="store",
        required=True,
        help="Working directory for the CLI",
    )
    parser.addoption(
        "--run-cmd",
        action="store",
        required=True,
        help="Command to run the CLI",
    )

@pytest.fixture
def work_dir(request) -> Path:
    return Path(request.config.getoption("--work-dir"))

@pytest.fixture
def run_cmd(request) -> List[str]:
    cmd_str = request.config.getoption("--run-cmd")
    return shlex.split(cmd_str)
```

**Runner pattern for CLI tools:**
```python
class JqRunner:
    """A runner for jq/gojq that handles work_dir and run_cmd."""

    def __init__(self, work_dir: Path, run_cmd: List[str]):
        self.work_dir = work_dir
        self.run_cmd = run_cmd

    def __str__(self) -> str:
        """Return full path for backward compatibility."""
        cmd = self.run_cmd[0]
        if cmd.startswith("./"):
            return str(self.work_dir / cmd[2:])
        return str(self.work_dir / cmd)

    def run(self, *args, **kwargs) -> subprocess.CompletedProcess:
        """Run the CLI with given arguments."""
        cmd = self.run_cmd + list(args)
        kwargs.setdefault("cwd", self.work_dir)
        return subprocess.run(cmd, **kwargs)
```

### Resource Cleanup Fixtures

```python
@pytest.fixture
def create_task(api_base_url):
    """Fixture to create a task and return its ID. Cleans up after test."""
    task_ids = []

    def _create_task(title="Test Task", **kwargs):
        payload = {"title": title, **kwargs}
        response = requests.post(f"{api_base_url}/api/v1/tasks", json=payload)
        if response.status_code == 201:
            task_id = response.json()["id"]
            task_ids.append(task_id)
            return task_id
        return None

    yield _create_task

    # Cleanup
    for task_id in task_ids:
        try:
            requests.delete(f"{api_base_url}/api/v1/tasks/{task_id}")
        except:
            pass
```

## Mocking

**Framework:** No mocking framework used. Tests are integration tests.

**Patterns:**
- Tests run against real implementations (source or destination)
- No mocks; tests verify actual behavior through interfaces
- Temporary directories for file-based tests: `tmp_path` fixture

**What to Mock:**
- Nothing - these are implementation-agnostic integration tests

**What NOT to Mock:**
- Everything - tests verify actual CLI/API behavior

## Test Data

**Inline test data:**
```python
# Constants at module level
SECRET_AWS_KEY = "AKIALALEMEL33243OLIA"
SECRET_GITHUB_TOKEN = "ghp_xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx"

def test_detect_aws_key(self, binary, tmp_path):
    test_file = tmp_path / "test.py"
    test_file.write_text(f'aws_key = "{SECRET_AWS_KEY}"')
    # ...
```

**JSON test cases:**
```python
def test_array_filter(self, jq_binary):
    program = '[.[]|.foo?]'
    input_json = '[1,[2],{"foo":3}]'
    expected_outputs = ['[3,null]']

    result = subprocess.run(
        [str(jq_binary), "-c", program],
        input=input_json,
        capture_output=True,
        text=True
    )

    actual_parsed = [json.loads(line) for line in result.stdout.strip().split("\n")]
    expected_parsed = [json.loads(line) for line in expected_outputs]
    assert actual_parsed == expected_parsed
```

**Location:**
- Test data inline in test files
- No separate fixtures directory

## Coverage

**Requirements:** None enforced

**View Coverage:**
```bash
# Not configured - no coverage tooling
```

## Test Types

**Unit Tests:**
- Not used. All tests are integration tests.

**Integration Tests:**
- All tests are integration tests
- Server tests: HTTP requests to running API
- CLI tests: subprocess calls to binary

**E2E Tests:**
- Not used separately. Integration tests serve as E2E.

## Common Patterns

**API Testing:**
```python
def test_endpoint(self, api_base_url):
    """Test API endpoint."""
    response = requests.get(f"{api_base_url}/endpoint")

    assert response.status_code == 200
    assert "application/json" in response.headers["Content-Type"]

    data = response.json()
    assert "expected_key" in data
```

**CLI Testing:**
```python
def test_cli_command(self, jq_binary):
    """Test CLI command."""
    result = subprocess.run(
        [str(jq_binary), "-c", "."],
        input='{"key": "value"}',
        capture_output=True,
        text=True
    )

    assert result.returncode == 0
    assert json.loads(result.stdout) == {"key": "value"}
```

**Error Testing:**
```python
def test_error_case(self, scene):
    """Test that command fails appropriately."""
    with pytest.raises(RuntimeError):
        scene.repo.run_cli_command(["invalid", "command"])
```

**Async Testing:**
- Not used. All tests are synchronous.

## Parametrized Tests

**Scene-based parametrization (charcoal-cli pattern):**
```python
def pytest_generate_tests(metafunc):
    """Generate test variants for each scene."""
    if "scene" in metafunc.fixturenames:
        scenes = [BasicScene(work_dir, run_cmd), TrailingProdScene(work_dir, run_cmd)]
        metafunc.parametrize("scene", scenes, ids=[str(s) for s in scenes], indirect=True)

@pytest.fixture
def scene(request) -> Generator:
    """Fixture for parameterized scenes."""
    scene_instance = request.param
    scene_instance.setup()
    yield scene_instance
    scene_instance.cleanup()
```

## Test Dependencies

**Per-benchmark `tests/requirements.txt`:**
```
requests
pytest
```

**Installed inside Docker container before running tests.**

## Output Verification

**JSON semantic comparison (not string equality):**
```python
# Parse outputs as JSON and compare semantically
actual_lines = [line.strip() for line in result.stdout.strip().split("\n") if line.strip()]
actual_parsed = [json.loads(line) for line in actual_lines]
expected_parsed = [json.loads(line.strip()) for line in expected_outputs]
assert actual_parsed == expected_parsed, f"Expected {expected_parsed}, got {actual_parsed}"
```

**Exit code verification:**
```python
# Exit code 0 means success/no findings
assert result.returncode == 0

# Exit code 1 means error/findings detected
assert result.returncode == 1
```

---

*Testing analysis: 2026-01-23*
