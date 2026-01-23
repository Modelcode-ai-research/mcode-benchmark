"""
Pytest configuration for ledger CLI tests.
"""

import pytest
import subprocess
import tempfile
import shlex
from pathlib import Path


def pytest_addoption(parser):
    parser.addoption("--work-dir", required=True, help="Working directory with ledger binary")
    parser.addoption("--run-cmd", required=True, help="Command to run ledger")


@pytest.fixture
def work_dir(request):
    return Path(request.config.getoption("--work-dir"))


@pytest.fixture
def run_cmd(request):
    return shlex.split(request.config.getoption("--run-cmd"))


@pytest.fixture
def ledger_runner(work_dir, run_cmd):
    """
    Returns a function to run ledger with given command and journal data.
    """
    def runner(command: str, journal: str = ""):
        # Create temp file for journal if provided
        with tempfile.NamedTemporaryFile(mode='w', suffix='.ledger', delete=False) as f:
            f.write(journal)
            journal_file = f.name

        try:
            # Parse command - it may use $ledger placeholder
            # Replace $ledger with our run command
            if command.startswith('$ledger'):
                cmd_args = command[7:].strip()  # Remove $ledger prefix
            else:
                cmd_args = command

            # Build full command
            full_cmd = run_cmd + ['--args-only', '--columns=80']

            # Add journal file if we have journal data
            if journal.strip():
                full_cmd.extend(['-f', journal_file])

            # Parse remaining arguments
            if cmd_args:
                full_cmd.extend(shlex.split(cmd_args))

            result = subprocess.run(
                full_cmd,
                capture_output=True,
                text=True,
                cwd=work_dir,
                timeout=30
            )

            return result

        finally:
            import os
            os.unlink(journal_file)

    return runner
