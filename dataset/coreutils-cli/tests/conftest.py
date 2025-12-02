"""
Pytest configuration and fixtures for coreutils CLI testing.
"""

import pytest
from pathlib import Path


def pytest_addoption(parser):
    """Add custom command line options."""
    parser.addoption(
        "--binary-dir",
        action="store",
        required=True,
        help="Directory containing the coreutils binaries to test",
    )


@pytest.fixture
def binary_dir(request) -> Path:
    """Get the binary directory from command line options."""
    return Path(request.config.getoption("--binary-dir"))


@pytest.fixture
def cat_binary(binary_dir: Path) -> Path:
    """Get the path to the cat binary."""
    return binary_dir / "cat"
