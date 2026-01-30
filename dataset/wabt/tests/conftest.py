"""
Pytest configuration for wabt tests.

This provides fixtures for testing wabt CLI tools (wat2wasm, wasm2wat, etc.)
in both source (C++) and destination (Rust) implementations.
"""

import shlex
import subprocess
import pytest
from pathlib import Path
from typing import List

# Store the original subprocess.run
_original_subprocess_run = subprocess.run


def _subprocess_run_with_timeout(*args, **kwargs):
    """Wrapper for subprocess.run that adds a default timeout."""
    if 'timeout' not in kwargs:
        kwargs['timeout'] = 300  # 5 minute default timeout
    try:
        return _original_subprocess_run(*args, **kwargs)
    except subprocess.TimeoutExpired:
        cmd = args[0] if args else kwargs.get('args', [])
        return subprocess.CompletedProcess(cmd, returncode=-1, stdout="", stderr="TIMEOUT")


@pytest.fixture(autouse=True)
def patch_subprocess_timeout(monkeypatch):
    """Automatically patch subprocess.run to have a default timeout."""
    monkeypatch.setattr(subprocess, 'run', _subprocess_run_with_timeout)


def pytest_addoption(parser):
    """Add command line options for specifying implementation to test."""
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
        help="Command pattern to run the CLI tools",
    )


@pytest.fixture(scope="session")
def work_dir(request) -> Path:
    """Get the working directory."""
    return Path(request.config.getoption("--work-dir"))


@pytest.fixture(scope="session")
def is_source_impl(work_dir) -> bool:
    """Check if we're testing the source (C++) implementation."""
    return "src" in str(work_dir)


@pytest.fixture(scope="session")
def wat2wasm_binary(work_dir, is_source_impl):
    """Return the path to the wat2wasm binary for the current implementation."""
    if is_source_impl:
        binary = work_dir / "build" / "wat2wasm"
    else:
        binary = work_dir / "target" / "release" / "wat2wasm"

    if not binary.exists():
        pytest.skip(f"wat2wasm binary not found at {binary}")

    return binary


@pytest.fixture(scope="session")
def wasm2wat_binary(work_dir, is_source_impl):
    """Return the path to the wasm2wat binary for the current implementation."""
    if is_source_impl:
        binary = work_dir / "build" / "wasm2wat"
    else:
        binary = work_dir / "target" / "release" / "wasm2wat"

    if not binary.exists():
        pytest.skip(f"wasm2wat binary not found at {binary}")

    return binary


@pytest.fixture(scope="session")
def wasm_validate_binary(work_dir, is_source_impl):
    """Return the path to the wasm-validate binary for the current implementation."""
    if is_source_impl:
        binary = work_dir / "build" / "wasm-validate"
    else:
        binary = work_dir / "target" / "release" / "wasm-validate"

    if not binary.exists():
        pytest.skip(f"wasm-validate binary not found at {binary}")

    return binary


@pytest.fixture(scope="session")
def wasm_objdump_binary(work_dir, is_source_impl):
    """Return the path to the wasm-objdump binary for the current implementation."""
    if is_source_impl:
        binary = work_dir / "build" / "wasm-objdump"
    else:
        binary = work_dir / "target" / "release" / "wasm-objdump"

    if not binary.exists():
        pytest.skip(f"wasm-objdump binary not found at {binary}")

    return binary
