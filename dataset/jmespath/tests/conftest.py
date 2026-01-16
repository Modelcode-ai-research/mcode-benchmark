"""
Pytest configuration and fixtures for JMESPath compliance testing.
"""
import shlex
import subprocess
import pytest
from pathlib import Path
from typing import List


def pytest_addoption(parser):
    """Add custom command line options."""
    parser.addoption(
        "--work-dir",
        action="store",
        required=True,
        help="Working directory for the CLI (e.g., /workspace/src or /workspace/dst)",
    )
    parser.addoption(
        "--run-cmd",
        action="store",
        required=True,
        help="Command to run the JMESPath CLI (e.g., ./jpgo)",
    )


@pytest.fixture(scope="session")
def work_dir(request) -> Path:
    """Get the working directory."""
    return Path(request.config.getoption("--work-dir"))


@pytest.fixture(scope="session")
def run_cmd(request) -> List[str]:
    """Get the run command as a list."""
    cmd_str = request.config.getoption("--run-cmd")
    return shlex.split(cmd_str)


@pytest.fixture(scope="session")
def jp_cli(work_dir, run_cmd) -> "JMESPathRunner":
    """
    Get a runner for the JMESPath CLI binary.
    """
    return JMESPathRunner(work_dir, run_cmd)


class JMESPathRunner:
    """
    A runner for JMESPath CLI that handles work_dir and run_cmd.

    Provides a consistent interface for running JMESPath CLI binaries
    across different implementations (Go, Rust, etc.)
    """

    def __init__(self, work_dir: Path, run_cmd: List[str]):
        self.work_dir = work_dir
        self.run_cmd = run_cmd

    def get_command(self, expression: str) -> List[str]:
        """Get the full command with the expression argument."""
        return self.run_cmd + [expression]

    def run(self, expression: str, input_json: str, timeout: int = 10) -> subprocess.CompletedProcess:
        """Run the JMESPath CLI with the given expression and input JSON."""
        cmd = self.get_command(expression)
        return subprocess.run(
            cmd,
            input=input_json,
            capture_output=True,
            text=True,
            cwd=self.work_dir,
            timeout=timeout
        )
