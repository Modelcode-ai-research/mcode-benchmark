"""
Pytest configuration and fixtures for TOML decoder testing.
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
        help="Working directory for the decoder (e.g., /workspace/src or /workspace/dst)",
    )
    parser.addoption(
        "--run-cmd",
        action="store",
        required=True,
        help="Command to run the decoder (e.g., ./toml-test-decoder)",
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
def decoder(work_dir, run_cmd) -> "DecoderRunner":
    """
    Get a runner for the TOML decoder binary.
    """
    return DecoderRunner(work_dir, run_cmd)


class DecoderRunner:
    """
    A runner for TOML decoders that handles work_dir and run_cmd.

    Provides a consistent interface for running decoder binaries
    across different implementations (Go, Rust, Python, etc.)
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
        """Run the decoder with the given arguments."""
        cmd = self.get_command(*args)
        kwargs.setdefault("cwd", self.work_dir)
        try:
            return subprocess.run(cmd, timeout=timeout, **kwargs)
        except subprocess.TimeoutExpired:
            return subprocess.CompletedProcess(cmd, returncode=-1, stdout="", stderr="TIMEOUT")
