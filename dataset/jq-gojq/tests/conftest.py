"""
Pytest configuration and fixtures for jq CLI testing.
"""

import pytest
from pathlib import Path


def pytest_addoption(parser):
    """Add custom command line options."""
    parser.addoption(
        "--binary-path",
        action="store",
        required=True,
        help="Path to the jq/gojq binary to test",
    )


@pytest.fixture
def jq_binary(request) -> Path:
    """Get the path to the jq/gojq binary."""
    return Path(request.config.getoption("--binary-path"))
