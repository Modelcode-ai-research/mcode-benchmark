"""
Pytest configuration and fixtures for lightningcss CLI testing.
"""

import shlex
import subprocess
import tempfile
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
        help="Command to run the CLI (e.g., ./target/release/lightningcss)",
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
def css_binary(work_dir, run_cmd) -> "CssRunner":
    """
    Get a runner for the lightningcss binary.
    """
    return CssRunner(work_dir, run_cmd)


class CssRunner:
    """
    A runner for lightningcss that handles work_dir and run_cmd.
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

    def run(self, *args, input_css=None, timeout: int = 300, **kwargs) -> subprocess.CompletedProcess:
        """Run the CLI with the given arguments."""
        cmd = self.get_command(*args)
        kwargs.setdefault("cwd", self.work_dir)
        kwargs.setdefault("capture_output", True)
        kwargs.setdefault("text", True)
        if input_css is not None:
            kwargs["input"] = input_css
        try:
            return subprocess.run(cmd, timeout=timeout, **kwargs)
        except subprocess.TimeoutExpired:
            return subprocess.CompletedProcess(cmd, returncode=-1, stdout="", stderr="TIMEOUT")

    def run_with_file(self, css_content: str, *args, **kwargs) -> subprocess.CompletedProcess:
        """
        Run the CLI with CSS content written to a temporary file.
        Returns the result with the temp file path available.
        """
        with tempfile.NamedTemporaryFile(
            mode="w", suffix=".css", delete=False, dir=self.work_dir
        ) as f:
            f.write(css_content)
            temp_path = f.name

        try:
            cmd = self.get_command(temp_path, *args)
            kwargs.setdefault("cwd", self.work_dir)
            kwargs.setdefault("capture_output", True)
            kwargs.setdefault("text", True)
            result = subprocess.run(cmd, **kwargs)
            result.temp_file = temp_path
            return result
        finally:
            # Clean up is handled by the test or left for debugging
            pass
