"""
Pytest configuration and fixtures for Prettier CLI testing.
"""

import shlex
import subprocess
import pytest
import re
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
        help="Command to run the CLI (e.g., node bin/prettier.cjs or ./prettier)",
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
def prettier_binary(work_dir, run_cmd) -> "PrettierRunner":
    """
    Get a runner for the prettier binary.

    Returns a PrettierRunner that handles the work_dir and run_cmd properly.
    """
    return PrettierRunner(work_dir, run_cmd)


class PrettierRunner:
    """
    A runner for prettier that handles work_dir and run_cmd.

    Prettier formats code from stdin and outputs to stdout.
    """

    def __init__(self, work_dir: Path, run_cmd: List[str]):
        self.work_dir = work_dir
        self.run_cmd = run_cmd

    def __str__(self) -> str:
        """Return the command string for debugging."""
        return " ".join(self.run_cmd)

    def get_command(self, *args) -> List[str]:
        """Get the full command with arguments."""
        return self.run_cmd + list(args)

    def run(self, *args, timeout: int = 300, **kwargs) -> subprocess.CompletedProcess:
        """Run the CLI with the given arguments."""
        cmd = self.get_command(*args)
        kwargs.setdefault("cwd", self.work_dir)
        try:
            return subprocess.run(cmd, timeout=timeout, **kwargs)
        except subprocess.TimeoutExpired:
            return subprocess.CompletedProcess(cmd, returncode=-1, stdout="", stderr="TIMEOUT")

    def format_code(
        self,
        code: str,
        parser: str = "babel",
        print_width: int = 80,
        stdin_file_path: str = None,
        **options
    ) -> subprocess.CompletedProcess:
        """
        Format code using prettier.

        Args:
            code: The code to format
            parser: The parser to use (babel, typescript, css, html, markdown, etc.)
            print_width: The line width for formatting (default: 80)
            **options: Additional prettier options as CLI flags

        Returns:
            subprocess.CompletedProcess with stdout containing formatted code
        """
        stdin_path = stdin_file_path or f"stdin.{self._get_extension(parser)}"
        args = [
            "--parser", parser,
            "--stdin-filepath", stdin_path,
            "--print-width", str(print_width)
        ]

        # Add any additional options
        for key, value in options.items():
            # Convert camelCase/snake_case to kebab-case
            kebab = re.sub(r'([a-z0-9])([A-Z])', r'\1-\2', key).replace('_', '-').lower()
            flag = f"--{kebab}"
            if isinstance(value, bool):
                if value is True:
                    args.append(flag)
                else:
                    # Explicitly pass false values as --no-<flag>
                    args.append(f"--no-{kebab}")
            else:
                args.extend([flag, str(value)])

        return self.run(
            *args,
            input=code,
            capture_output=True,
            text=True
        )

    def _get_extension(self, parser: str) -> str:
        """Get file extension for a parser."""
        extensions = {
            "babel": "js",
            "babel-flow": "js",
            "flow": "js",
            "typescript": "ts",
            "babel-ts": "ts",
            "css": "css",
            "scss": "scss",
            "less": "less",
            "html": "html",
            "vue": "vue",
            "angular": "html",
            "markdown": "md",
            "mdx": "mdx",
            "yaml": "yaml",
            "json": "json",
            "json5": "json5",
            "graphql": "graphql",
            "lwc": "html",
        }
        return extensions.get(parser, "js")
