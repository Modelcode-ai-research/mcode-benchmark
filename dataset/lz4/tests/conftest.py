"""
Pytest configuration and fixtures for lz4 CLI testing.
"""

import shlex
import subprocess
import pytest
from pathlib import Path
from typing import List
import os
import tempfile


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
        help="Command to run the CLI (e.g., ./lz4 or ./lz4-rust)",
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
def lz4_binary(work_dir, run_cmd) -> "Lz4Runner":
    """
    Get a runner for the lz4 binary.
    """
    return Lz4Runner(work_dir, run_cmd)


@pytest.fixture
def temp_dir(tmp_path):
    """Provide a temporary directory for test files."""
    return tmp_path


class Lz4Runner:
    """
    A runner for lz4 that handles work_dir and run_cmd.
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

    def run(self, *args, input_data=None, timeout=30, **kwargs) -> subprocess.CompletedProcess:
        """Run the CLI with the given arguments."""
        cmd = self.get_command(*args)
        kwargs.setdefault("cwd", self.work_dir)
        kwargs.setdefault("capture_output", True)
        kwargs.setdefault("text", False)  # Use binary mode by default for compression
        return subprocess.run(cmd, input=input_data, timeout=timeout, **kwargs)

    def compress(self, data: bytes, *extra_args) -> subprocess.CompletedProcess:
        """Compress data via stdin/stdout."""
        return self.run("-c", *extra_args, input_data=data)

    def decompress(self, data: bytes, *extra_args) -> subprocess.CompletedProcess:
        """Decompress data via stdin/stdout."""
        return self.run("-d", "-c", *extra_args, input_data=data)

    def roundtrip(self, data: bytes, compress_args=(), decompress_args=()) -> bytes:
        """Compress then decompress data, returning the result."""
        compressed = self.compress(data, *compress_args)
        if compressed.returncode != 0:
            raise RuntimeError(f"Compression failed: {compressed.stderr}")
        decompressed = self.decompress(compressed.stdout, *decompress_args)
        if decompressed.returncode != 0:
            raise RuntimeError(f"Decompression failed: {decompressed.stderr}")
        return decompressed.stdout
