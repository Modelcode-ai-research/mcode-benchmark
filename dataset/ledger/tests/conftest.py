"""
Pytest configuration and fixtures for Ledger CLI testing.
"""

import shlex
import subprocess
import pytest
import tempfile
import os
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
        help="Command to run the CLI (e.g., ./build/ledger or ./ledger)",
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
def ledger_binary(work_dir, run_cmd) -> "LedgerRunner":
    """
    Get a runner for the ledger binary.

    Returns a LedgerRunner that handles work_dir and run_cmd properly.
    """
    return LedgerRunner(work_dir, run_cmd)


class LedgerRunner:
    """
    A runner for ledger that handles work_dir and run_cmd.

    Can be converted to string for backward compatibility with tests
    that use [str(ledger_binary), ...].
    """

    def __init__(self, work_dir: Path, run_cmd: List[str]):
        self.work_dir = work_dir
        self.run_cmd = run_cmd

    def __str__(self) -> str:
        """Return the full path to the binary for backward compatibility."""
        cmd = self.run_cmd[0]
        if cmd.startswith("./"):
            return str(self.work_dir / cmd[2:])
        elif cmd.startswith("/"):
            return cmd
        else:
            return str(self.work_dir / cmd)

    def get_command(self, *args) -> List[str]:
        """Get the full command with arguments."""
        return self.run_cmd + list(args)

    def run(self, *args, input_data=None, timeout: int = 300, **kwargs) -> subprocess.CompletedProcess:
        """Run the CLI with the given arguments."""
        cmd = self.get_command(*args)
        kwargs.setdefault("cwd", self.work_dir)
        kwargs.setdefault("capture_output", True)
        kwargs.setdefault("text", True)
        if input_data:
            kwargs["input"] = input_data
        try:
            return subprocess.run(cmd, timeout=timeout, **kwargs)
        except subprocess.TimeoutExpired:
            return subprocess.CompletedProcess(cmd, returncode=-1, stdout="", stderr="TIMEOUT")

    def run_with_file(self, ledger_data: str, args: List[str]) -> subprocess.CompletedProcess:
        """
        Run ledger with a temporary file containing the ledger data.

        Args:
            ledger_data: The ledger journal data to write to a temp file
            args: Additional arguments to pass to ledger (after -f <file>)

        Returns:
            CompletedProcess result
        """
        with tempfile.NamedTemporaryFile(mode='w', suffix='.dat', delete=False) as f:
            f.write(ledger_data)
            temp_path = f.name

        try:
            # Build command: ledger --args-only --columns=80 -f <file> <args>
            full_args = ['--args-only', '--columns=80', '-f', temp_path] + args
            return self.run(*full_args)
        finally:
            os.unlink(temp_path)
