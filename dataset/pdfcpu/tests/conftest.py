"""
Pytest configuration and fixtures for pdfcpu CLI testing.
"""

import shlex
import subprocess
import pytest
import tempfile
import shutil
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
        help="Command to run the CLI (e.g., ./pdfcpu)",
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
def pdfcpu(work_dir, run_cmd) -> "PdfcpuRunner":
    """
    Get a runner for the pdfcpu binary.
    """
    return PdfcpuRunner(work_dir, run_cmd)


@pytest.fixture
def testdata_dir(work_dir) -> Path:
    """Get the testdata directory containing PDF test files."""
    return work_dir / "pkg" / "testdata"


@pytest.fixture
def temp_dir():
    """Create a temporary directory for test outputs."""
    tmpdir = tempfile.mkdtemp(prefix="pdfcpu_test_")
    yield Path(tmpdir)
    # Cleanup
    shutil.rmtree(tmpdir, ignore_errors=True)


class PdfcpuRunner:
    """
    A runner for pdfcpu that handles work_dir and run_cmd.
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

    def get_command(self, *args) -> List[str]:
        """Get the full command with arguments."""
        return self.run_cmd + list(args)

    def run(self, *args, timeout: int = 300, **kwargs) -> subprocess.CompletedProcess:
        """Run the CLI with the given arguments."""
        cmd = self.get_command(*args)
        kwargs.setdefault("cwd", self.work_dir)
        kwargs.setdefault("capture_output", True)
        kwargs.setdefault("text", True)
        try:
            return subprocess.run(cmd, timeout=timeout, **kwargs)
        except subprocess.TimeoutExpired:
            return subprocess.CompletedProcess(cmd, returncode=-1, stdout="", stderr="TIMEOUT")
