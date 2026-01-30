"""
Pytest configuration and fixtures for uncrustify CLI testing.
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
        help="Command to run the CLI (e.g., ./build/uncrustify)",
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
def uncrustify_runner(work_dir, run_cmd) -> "UncrustifyRunner":
    """
    Get a runner for the uncrustify binary.
    """
    return UncrustifyRunner(work_dir, run_cmd)


class UncrustifyRunner:
    """
    A runner for uncrustify that handles work_dir and run_cmd.
    """

    def __init__(self, work_dir: Path, run_cmd: List[str]):
        self.work_dir = work_dir
        self.run_cmd = run_cmd
        # Resolve the test assets directory
        self.tests_dir = work_dir / "tests"
        self.input_dir = self.tests_dir / "input"
        self.config_dir = self.tests_dir / "config"
        self.expected_dir = self.tests_dir / "expected"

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

    def run(self, *args, input_text: str = None, timeout: int = 300, **kwargs) -> subprocess.CompletedProcess:
        """Run the CLI with the given arguments."""
        cmd = self.get_command(*args)
        kwargs.setdefault("cwd", self.work_dir)
        kwargs.setdefault("capture_output", True)
        kwargs.setdefault("text", True)
        if input_text is not None:
            kwargs["input"] = input_text
        try:
            return subprocess.run(cmd, timeout=timeout, **kwargs)
        except subprocess.TimeoutExpired:
            return subprocess.CompletedProcess(cmd, returncode=-1, stdout="", stderr="TIMEOUT")

    def format_file(
        self,
        input_file: str,
        config_file: str,
        lang: str = None,
    ) -> subprocess.CompletedProcess:
        """
        Format a file using uncrustify.

        Args:
            input_file: Path to input file (relative to tests/input/)
            config_file: Path to config file (relative to tests/config/)
            lang: Language to use (optional, defaults to inferring from path)

        Returns:
            subprocess.CompletedProcess with stdout containing formatted output
        """
        input_path = self.input_dir / input_file
        config_path = self.config_dir / config_file

        # Infer language from input path if not specified
        if lang is None:
            lang = input_file.split("/")[0] if "/" in input_file else "c"

        args = [
            "-q",           # Quiet mode
            "-l", lang,     # Language
            "-c", str(config_path),
            "-f", str(input_path),
        ]

        return self.run(*args)
