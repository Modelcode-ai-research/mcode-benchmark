"""
Pytest configuration and fixtures for Lepton CLI testing.

Note: The -singlethread flag is added to all commands to avoid SECCOMP
sandbox issues in Docker containers. SECCOMP (secure computing mode) is
a Linux kernel feature that lepton uses for security, but it's not
always available in virtualized/containerized environments.
"""

import shlex
import subprocess
import pytest
from pathlib import Path
from typing import List


# Flags to disable SECCOMP sandbox for Docker compatibility
# -unjailed disables the SECCOMP sandbox completely
# -singlethread disables multi-threaded processing
LEPTON_FLAGS = ["-unjailed", "-singlethread"]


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
        help="Command to run the CLI (e.g., ./lepton)",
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
def lepton_binary(work_dir, run_cmd) -> "LeptonRunner":
    """
    Get a runner for the lepton binary.
    """
    return LeptonRunner(work_dir, run_cmd)


@pytest.fixture
def images_dir(work_dir) -> Path:
    """Get the images directory path for test images."""
    return work_dir / "images"


class LeptonRunner:
    """
    A runner for lepton that handles work_dir and run_cmd.

    Automatically adds -singlethread flag to disable SECCOMP sandbox
    for Docker compatibility.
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
        """Get the full command with arguments, including required flags."""
        return self.run_cmd + LEPTON_FLAGS + list(args)

    def run(self, *args, input_data=None, timeout: int = 300, **kwargs) -> subprocess.CompletedProcess:
        """Run the CLI with the given arguments."""
        cmd = self.get_command(*args)
        kwargs.setdefault("cwd", self.work_dir)
        kwargs.setdefault("capture_output", True)
        if input_data is not None:
            kwargs["input"] = input_data
        try:
            return subprocess.run(cmd, timeout=timeout, **kwargs)
        except subprocess.TimeoutExpired:
            return subprocess.CompletedProcess(cmd, returncode=-1, stdout="", stderr="TIMEOUT")
