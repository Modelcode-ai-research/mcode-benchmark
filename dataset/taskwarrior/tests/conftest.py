"""
Pytest configuration for taskwarrior tests.
"""
import os
import sys

# Add tests directory to path for imports
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))


def pytest_addoption(parser):
    """Add command line options for run_benchmarks.py compatibility."""
    parser.addoption("--work-dir", action="store", default=None,
                     help="Working directory containing the binary")
    parser.addoption("--run-cmd", action="store", default=None,
                     help="Command to run the binary (relative to work-dir)")


def pytest_configure(config):
    """Configure pytest."""
    # Support --work-dir and --run-cmd from run_benchmarks.py
    work_dir = config.getoption("--work-dir")
    run_cmd = config.getoption("--run-cmd")

    if work_dir and run_cmd:
        # Convert --work-dir and --run-cmd to TASK_BINARY
        # run_cmd is relative like "./build/src/task"
        binary_path = os.path.join(work_dir, run_cmd.lstrip("./"))
        os.environ["TASK_BINARY"] = binary_path

    # Ensure TASK_BINARY or TASK_USE_PATH is set
    if not os.environ.get("TASK_BINARY") and not os.environ.get("TASK_USE_PATH"):
        print("Warning: Neither TASK_BINARY nor TASK_USE_PATH is set.")
        print("Set TASK_BINARY=/path/to/task or TASK_USE_PATH=1")
