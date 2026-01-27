"""
Pytest configuration and fixtures for qalc CLI testing.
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
        help="Command to run the CLI (e.g., ./src/qalc or ./qalc)",
    )


@pytest.fixture
def work_dir(request) -> Path:
    """Get the working directory."""
    return Path(request.config.getoption("--work-dir"))


@pytest.fixture
def run_cmd(request) -> List[str]:
    """Get the run command as a list."""
    cmd_str = request.config.getoption("--run-cmd")
    return shlex.split(cmd_str)


@pytest.fixture
def qalc_runner(work_dir, run_cmd) -> "QalcRunner":
    """
    Get a runner for the qalc binary.
    """
    return QalcRunner(work_dir, run_cmd)


class QalcRunner:
    """
    A runner for qalc that handles work_dir and run_cmd.
    """

    def __init__(self, work_dir: Path, run_cmd: List[str]):
        self.work_dir = work_dir
        self.run_cmd = run_cmd

    def __str__(self) -> str:
        """Return the full path to the binary."""
        cmd = self.run_cmd[0]
        if cmd.startswith("./"):
            return str(self.work_dir / cmd[2:])
        elif cmd.startswith("/"):
            return cmd
        else:
            return str(self.work_dir / cmd)

    def evaluate(self, expression: str, timeout: float = 10.0, settings: list = None) -> subprocess.CompletedProcess:
        """
        Evaluate a mathematical expression using qalc.

        Args:
            expression: The mathematical expression to evaluate
            timeout: Timeout in seconds
            settings: Optional list of additional settings (e.g., ["approximation exact", "fr 2"])

        Returns:
            CompletedProcess with stdout, stderr, returncode
        """
        # Use -set 'unicode off' to get ASCII output for consistent testing
        cmd = self.run_cmd + ["-set", "unicode off"]

        # Add any additional settings
        if settings:
            for setting in settings:
                cmd.extend(["-set", setting])

        cmd.extend(["-t", expression])
        return subprocess.run(
            cmd,
            cwd=self.work_dir,
            capture_output=True,
            text=True,
            timeout=timeout
        )

    def run(self, *args, **kwargs) -> subprocess.CompletedProcess:
        """Run the CLI with the given arguments."""
        cmd = self.run_cmd + list(args)
        kwargs.setdefault("cwd", self.work_dir)
        return subprocess.run(cmd, **kwargs)
