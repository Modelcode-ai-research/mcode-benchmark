"""
Pytest configuration and fixtures for Verible CLI testing.
"""

import subprocess
import pytest
from pathlib import Path

# Store the original subprocess.run
_original_subprocess_run = subprocess.run


def _subprocess_run_with_timeout(*args, **kwargs):
    """Wrapper for subprocess.run that adds a default timeout."""
    if 'timeout' not in kwargs:
        kwargs['timeout'] = 300  # 5 minute default timeout
    try:
        return _original_subprocess_run(*args, **kwargs)
    except subprocess.TimeoutExpired:
        cmd = args[0] if args else kwargs.get('args', [])
        return subprocess.CompletedProcess(cmd, returncode=-1, stdout="", stderr="TIMEOUT")


@pytest.fixture(autouse=True)
def patch_subprocess_timeout(monkeypatch):
    """Automatically patch subprocess.run to have a default timeout."""
    monkeypatch.setattr(subprocess, 'run', _subprocess_run_with_timeout)


def pytest_addoption(parser):
    """Add custom command line options."""
    parser.addoption(
        "--work-dir",
        action="store",
        required=True,
        help="Working directory (e.g., /workspace/src or /workspace/dst)",
    )
    parser.addoption(
        "--run-cmd",
        action="store",
        required=True,
        help="Base path for binaries (e.g., ./bazel-bin/verible/verilog/tools)",
    )


@pytest.fixture
def work_dir(request) -> Path:
    """Get the working directory."""
    return Path(request.config.getoption("--work-dir"))


@pytest.fixture
def run_cmd(request) -> str:
    """Get the run command (base path for binaries)."""
    return request.config.getoption("--run-cmd")


@pytest.fixture
def verible_format(work_dir: Path, run_cmd: str) -> Path:
    """Get path to verible-verilog-format binary."""
    base = run_cmd.lstrip("./")
    if "bazel-bin" in base:
        return work_dir / base / "formatter" / "verible-verilog-format"
    return work_dir / base / "verible-verilog-format"


@pytest.fixture
def verible_lint(work_dir: Path, run_cmd: str) -> Path:
    """Get path to verible-verilog-lint binary."""
    base = run_cmd.lstrip("./")
    if "bazel-bin" in base:
        return work_dir / base / "lint" / "verible-verilog-lint"
    return work_dir / base / "verible-verilog-lint"


@pytest.fixture
def verible_syntax(work_dir: Path, run_cmd: str) -> Path:
    """Get path to verible-verilog-syntax binary."""
    base = run_cmd.lstrip("./")
    if "bazel-bin" in base:
        return work_dir / base / "syntax" / "verible-verilog-syntax"
    return work_dir / base / "verible-verilog-syntax"


@pytest.fixture
def verible_diff(work_dir: Path, run_cmd: str) -> Path:
    """Get path to verible-verilog-diff binary."""
    base = run_cmd.lstrip("./")
    if "bazel-bin" in base:
        return work_dir / base / "diff" / "verible-verilog-diff"
    return work_dir / base / "verible-verilog-diff"


@pytest.fixture
def verible_obfuscate(work_dir: Path, run_cmd: str) -> Path:
    """Get path to verible-verilog-obfuscate binary."""
    base = run_cmd.lstrip("./")
    if "bazel-bin" in base:
        return work_dir / base / "obfuscator" / "verible-verilog-obfuscate"
    return work_dir / base / "verible-verilog-obfuscate"
