#!/usr/bin/env python3
"""
Generate pytest-compatible tests from taskwarrior's test suite.

This script:
1. Copies the basetest module and test files to tests/
2. Patches utils.py to support TASK_BINARY environment variable
3. Filters out non-implementation-agnostic tests
"""

import os
import shutil
import glob
import re

# Paths
SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
SRC_TEST_DIR = os.path.join(SCRIPT_DIR, "workspace", "src", "test")
DST_TEST_DIR = os.path.join(SCRIPT_DIR, "tests")

# Tests to exclude (not implementation-agnostic or can't pass on source)
EXCLUDED_TESTS = [
    # Hook tests - require external hook scripts
    "hook.*.test.py",
    "hooks.*.test.py",
    # Sync tests - require server setup
    "sync.*.test.py",
    # Tests that use make_tc_task (internal tool)
    "tw-*.test.py",
    "unusual*.test.py",
    "custom.test.py",
    "info.test.py",
    # Shell completion - shell-specific
    "bash_completion.test.py",
    "zsh_completion.test.py",
    "fish_completion.test.py",
    # Tests requiring faketime
    "*.faketime.test.py",
    # Unicode/encoding tests that may be platform-specific
    "unicode.test.py",
    # Tests that rely on specific build paths
    "diag.test.py",
    "diagnostics.test.py",
    # Template/example file - not a real test
    "template.test.py",
    # Version tests - read CMakeLists.txt (build-specific)
    "version.test.py",
    # Tests requiring calc binary (not built by default)
    "calc.test.py",
    # Tests requiring libfaketime (time simulation)
    "nag.test.py",
    # Tests with datetime validation that are conditionally skipped
    "datetime-negative.test.py",
]


def should_exclude(filename):
    """Check if a test file should be excluded."""
    basename = os.path.basename(filename)
    for pattern in EXCLUDED_TESTS:
        if re.match(pattern.replace("*", ".*"), basename):
            return True
    return False


def copy_basetest():
    """Copy the basetest module to tests/."""
    src_basetest = os.path.join(SRC_TEST_DIR, "basetest")
    dst_basetest = os.path.join(DST_TEST_DIR, "basetest")

    if os.path.exists(dst_basetest):
        shutil.rmtree(dst_basetest)

    shutil.copytree(src_basetest, dst_basetest)
    print(f"Copied basetest module to {dst_basetest}")

    # Patch utils.py to support TASK_BINARY env var
    patch_utils(dst_basetest)


def patch_utils(basetest_dir):
    """Patch utils.py to support TASK_BINARY environment variable."""
    utils_path = os.path.join(basetest_dir, "utils.py")

    with open(utils_path, "r") as f:
        content = f.read()

    # Replace the CMAKE_BINARY_DIR placeholder and add TASK_BINARY support
    old_code = '''# From the CMAKE value of the same name. This is substituted at configure.
CMAKE_BINARY_DIR = os.path.abspath("${CMAKE_BINARY_DIR}")

# Location of binary files (usually the src/ folder)
BIN_PREFIX = os.path.abspath(os.path.join(CMAKE_BINARY_DIR, "src"))'''

    new_code = '''# Support TASK_BINARY env var for explicit binary path
TASK_BINARY = os.environ.get("TASK_BINARY", None)

# CMAKE_BINARY_DIR - use current directory as fallback
CMAKE_BINARY_DIR = os.environ.get("CMAKE_BINARY_DIR", os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

# Location of binary files
BIN_PREFIX = os.path.abspath(os.path.join(CMAKE_BINARY_DIR, "src"))'''

    content = content.replace(old_code, new_code)

    # Also patch task_binary_location to use TASK_BINARY
    old_func = '''def task_binary_location(cmd="task"):
    """If TASK_USE_PATH is set rely on PATH to look for task binaries.
    Otherwise ../src/ is used by default.
    """
    return binary_location(cmd, TASK_USE_PATH)'''

    new_func = '''def task_binary_location(cmd="task"):
    """If TASK_BINARY is set, use that path.
    If TASK_USE_PATH is set, rely on PATH to look for task binaries.
    Otherwise ../src/ is used by default.
    """
    if TASK_BINARY:
        return TASK_BINARY
    return binary_location(cmd, TASK_USE_PATH)'''

    content = content.replace(old_func, new_func)

    with open(utils_path, "w") as f:
        f.write(content)

    print(f"Patched {utils_path}")


def copy_simpletap():
    """Copy simpletap module if it exists."""
    src_simpletap = os.path.join(SRC_TEST_DIR, "simpletap")
    if os.path.exists(src_simpletap):
        dst_simpletap = os.path.join(DST_TEST_DIR, "simpletap")
        if os.path.exists(dst_simpletap):
            shutil.rmtree(dst_simpletap)
        shutil.copytree(src_simpletap, dst_simpletap)
        print(f"Copied simpletap module to {dst_simpletap}")


def rename_for_pytest(filename):
    """Rename file from name.test.py to test_name.py for pytest discovery.

    Also replaces dots and hyphens with underscores in the name portion
    to avoid Python import issues.
    """
    # Remove .test.py suffix
    if filename.endswith(".test.py"):
        name = filename[:-8]  # Remove ".test.py"
    else:
        return filename

    # Replace dots and hyphens with underscores (avoid import issues)
    name = name.replace(".", "_").replace("-", "_")

    return f"test_{name}.py"


def remove_xfail_tests(filepath):
    """Remove test methods decorated with @unittest.expectedFailure."""
    with open(filepath, "r") as f:
        content = f.read()

    # Pattern to match @unittest.expectedFailure followed by a method definition and its body
    # This regex matches the decorator, the def line, and all following indented lines
    pattern = r'    @unittest\.expectedFailure\n    def (test_\w+)\(self[^)]*\):.*?(?=\n    (?:@|def )|(?=\nclass )|$)'

    matches = re.findall(r'@unittest\.expectedFailure\n    def (test_\w+)', content)
    if matches:
        # Remove the xfailed test methods
        content = re.sub(pattern, '', content, flags=re.DOTALL)
        with open(filepath, "w") as f:
            f.write(content)
        return matches
    return []


def remove_skipped_tests(filepath):
    """Remove test methods decorated with @unittest.skip or @unittest.skipIf."""
    with open(filepath, "r") as f:
        content = f.read()

    removed = []

    # Pattern for @unittest.skip("reason")
    pattern1 = r'    @unittest\.skip\([^)]*\)\n    def (test_\w+)\(self[^)]*\):.*?(?=\n    (?:@|def )|(?=\nclass )|$)'
    matches1 = re.findall(r'@unittest\.skip\([^)]*\)\n    def (test_\w+)', content)
    if matches1:
        content = re.sub(pattern1, '', content, flags=re.DOTALL)
        removed.extend(matches1)

    # Pattern for @unittest.skipIf(condition, "reason")
    pattern2 = r'    @unittest\.skipIf\([^)]*\)\n    def (test_\w+)\(self[^)]*\):.*?(?=\n    (?:@|def )|(?=\nclass )|$)'
    matches2 = re.findall(r'@unittest\.skipIf\([^)]*\)\n    def (test_\w+)', content)
    if matches2:
        content = re.sub(pattern2, '', content, flags=re.DOTALL)
        removed.extend(matches2)

    # Pattern for @unittest.skip without parentheses (may have comment after)
    pattern3 = r'    @unittest\.skip[^\n(]*\n    def (test_\w+)\(self[^)]*\):.*?(?=\n    (?:@|def )|(?=\nclass )|$)'
    matches3 = re.findall(r'@unittest\.skip[^\n(]*\n    def (test_\w+)', content)
    if matches3:
        content = re.sub(pattern3, '', content, flags=re.DOTALL)
        removed.extend(matches3)

    if removed:
        with open(filepath, "w") as f:
            f.write(content)

    return removed


def remove_faketime_tests(filepath):
    """Remove test methods that use faketime (requires libfaketime)."""
    with open(filepath, "r") as f:
        content = f.read()

    removed = []

    # Find all test methods that contain .faketime( calls
    # Pattern: def test_xxx(self): ... .faketime( ... until next def or class
    pattern = r'    def (test_\w+)\(self[^)]*\):.*?\.faketime\(.*?(?=\n    def |\nclass |$)'

    # Find test names that use faketime
    test_pattern = r'    def (test_\w+)\(self[^)]*\):(.*?)(?=\n    def |\nclass |$)'
    for match in re.finditer(test_pattern, content, re.DOTALL):
        test_name = match.group(1)
        test_body = match.group(2)
        if '.faketime(' in test_body:
            removed.append(test_name)

    # Remove the test methods
    for test_name in removed:
        # Pattern to match the specific test method
        method_pattern = rf'    def {test_name}\(self[^)]*\):.*?(?=\n    def |\n    @|\nclass |$)'
        content = re.sub(method_pattern, '', content, flags=re.DOTALL)

    if removed:
        with open(filepath, "w") as f:
            f.write(content)

    return removed


def copy_test_files():
    """Copy test files, filtering out non-implementation-agnostic ones."""
    test_files = glob.glob(os.path.join(SRC_TEST_DIR, "*.test.py"))

    copied = 0
    excluded = 0
    xfail_removed = 0
    skip_removed = 0
    faketime_removed = 0

    for src_file in test_files:
        if should_exclude(src_file):
            excluded += 1
            print(f"  Excluded: {os.path.basename(src_file)}")
            continue

        # Rename for pytest compatibility
        new_name = rename_for_pytest(os.path.basename(src_file))
        dst_file = os.path.join(DST_TEST_DIR, new_name)
        shutil.copy2(src_file, dst_file)

        # Remove xfailed tests from the copied file
        removed = remove_xfail_tests(dst_file)
        if removed:
            xfail_removed += len(removed)
            print(f"  Removed xfail tests from {new_name}: {', '.join(removed)}")

        # Remove skipped tests from the copied file
        removed_skip = remove_skipped_tests(dst_file)
        if removed_skip:
            skip_removed += len(removed_skip)
            print(f"  Removed skipped tests from {new_name}: {', '.join(removed_skip)}")

        # Remove faketime tests from the copied file
        removed_faketime = remove_faketime_tests(dst_file)
        if removed_faketime:
            faketime_removed += len(removed_faketime)
            print(f"  Removed faketime tests from {new_name}: {', '.join(removed_faketime)}")

        copied += 1

    print(f"\nCopied {copied} test files, excluded {excluded}")
    print(f"Removed: {xfail_removed} xfail + {skip_removed} skipped + {faketime_removed} faketime tests")
    return copied


def create_conftest():
    """Create a conftest.py for pytest configuration."""
    conftest_content = '''"""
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
'''

    conftest_path = os.path.join(DST_TEST_DIR, "conftest.py")
    with open(conftest_path, "w") as f:
        f.write(conftest_content)
    print(f"Created {conftest_path}")


def main():
    """Main entry point."""
    print(f"Source test dir: {SRC_TEST_DIR}")
    print(f"Destination test dir: {DST_TEST_DIR}")
    print()

    # Ensure destination exists
    os.makedirs(DST_TEST_DIR, exist_ok=True)

    # Copy basetest module
    copy_basetest()

    # Copy simpletap if exists
    copy_simpletap()

    # Copy test files
    copy_test_files()

    # Create conftest
    create_conftest()

    print("\nDone! Tests are ready in", DST_TEST_DIR)
    print("\nTo run tests:")
    print("  TASK_BINARY=/path/to/task pytest tests/")


if __name__ == "__main__":
    main()
