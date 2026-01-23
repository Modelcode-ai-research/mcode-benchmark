#!/usr/bin/env python3
"""
Convert ledger's native test format to pytest tests.

Ledger tests use a custom format:
- Journal entries at the top of the file
- Test blocks: "test <command>" ... "end test"
- Expected output between test and end test
- Exit codes: "test <command> -> <exitcode>"
- Error output: "__ERROR__" marker
"""

import os
import re
import hashlib
from pathlib import Path
from typing import List, Tuple, Optional

# Test directories to convert
TEST_DIRS = ['baseline', 'regress']

# Skip these tests (internal features, platform-specific, etc.)
SKIP_PATTERNS = [
    r'__loc__',           # Internal debug feature
    r'\$sourcepath',      # Requires source path manipulation
    r'--import',          # Requires Python support
    r'--pager',           # Interactive feature
    r'--init-file',       # File system specific
    r'python',            # Python-specific tests
    r'\.py\b',            # Python files
    r'include\s+',        # Include directives (file system specific)
]


def should_skip_test(command: str, content: str) -> bool:
    """Check if a test should be skipped."""
    for pattern in SKIP_PATTERNS:
        if re.search(pattern, command, re.IGNORECASE):
            return True
        if re.search(pattern, content, re.IGNORECASE):
            return True
    return False


def parse_test_file(filepath: Path) -> List[dict]:
    """Parse a ledger test file and extract tests."""
    tests = []

    with open(filepath, 'r', encoding='utf-8', errors='replace') as f:
        content = f.read()

    # Extract journal data (everything before first "test " line)
    journal_match = re.search(r'^(.*?)(?=^test\s)', content, re.MULTILINE | re.DOTALL)
    journal_data = journal_match.group(1).strip() if journal_match else ""

    # Find all test blocks
    test_pattern = re.compile(
        r'^test\s+(.+?)(?:\s*->\s*(\d+))?\s*\n(.*?)^end test',
        re.MULTILINE | re.DOTALL
    )

    for match in test_pattern.finditer(content):
        command = match.group(1).strip()
        exit_code = int(match.group(2)) if match.group(2) else 0
        output_block = match.group(3)

        # Split output and error
        if '__ERROR__' in output_block:
            parts = output_block.split('__ERROR__', 1)
            expected_stdout = parts[0].rstrip('\n')
            expected_stderr = parts[1].strip()
        else:
            expected_stdout = output_block.rstrip('\n')
            expected_stderr = ""

        # Check if should skip
        if should_skip_test(command, journal_data):
            continue

        tests.append({
            'command': command,
            'exit_code': exit_code,
            'expected_stdout': expected_stdout,
            'expected_stderr': expected_stderr,
            'journal_data': journal_data,
            'source_file': filepath.name,
        })

    return tests


def sanitize_test_name(name: str) -> str:
    """Create a valid Python identifier from a test name."""
    # Remove special chars, replace spaces/dashes with underscores
    name = re.sub(r'[^a-zA-Z0-9_]', '_', name)
    name = re.sub(r'_+', '_', name)
    name = name.strip('_').lower()
    if not name or name[0].isdigit():
        name = 'test_' + name
    return name[:60]  # Limit length


def escape_for_python_string(s: str) -> str:
    """Escape a string to be used inside a Python triple-quoted string."""
    if not s:
        return s
    # Handle backslashes first
    s = s.replace('\\', '\\\\')
    # If string starts with a quote, we need to escape it to avoid """"
    if s.startswith('"'):
        s = '\\' + s
    # If string ends with a quote, we need to escape it to avoid """"
    if s.endswith('"'):
        s = s[:-1] + '\\"'
    # Escape any sequences of 3+ quotes in the middle
    while '"""' in s:
        s = s.replace('"""', '\\"\\"\\"')
    return s


def generate_pytest_file(tests: List[dict], output_dir: Path, source_name: str):
    """Generate a pytest file from parsed tests."""
    if not tests:
        return 0

    # Group tests by source file
    test_funcs = []

    for i, test in enumerate(tests):
        # Create unique test name
        cmd_hash = hashlib.md5(test['command'].encode()).hexdigest()[:6]
        func_name = f"test_{sanitize_test_name(source_name)}_{i}_{cmd_hash}"

        # Escape strings for Python triple-quoted strings
        journal_escaped = escape_for_python_string(test['journal_data'])
        stdout_escaped = escape_for_python_string(test['expected_stdout'])
        stderr_escaped = escape_for_python_string(test['expected_stderr'])
        command_escaped = test['command'].replace('\\', '\\\\').replace('"', '\\"')

        test_funcs.append(f'''
def {func_name}(ledger_runner):
    """
    Source: {test['source_file']}
    Command: {test['command'][:80]}
    """
    journal = """{journal_escaped}"""

    result = ledger_runner(
        command="{command_escaped}",
        journal=journal,
    )

    expected_stdout = """{stdout_escaped}"""
    expected_exit_code = {test['exit_code']}

    assert result.returncode == expected_exit_code, \\
        f"Exit code mismatch: got {{result.returncode}}, expected {{expected_exit_code}}\\nstderr: {{result.stderr}}"

    # Normalize whitespace for comparison
    actual_lines = result.stdout.strip().split('\\n')
    expected_lines = expected_stdout.strip().split('\\n')

    assert actual_lines == expected_lines, \\
        f"Output mismatch:\\nExpected:\\n{{expected_stdout}}\\nGot:\\n{{result.stdout}}"
''')

    # Write the file
    output_file = output_dir / f"test_{sanitize_test_name(source_name)}.py"

    with open(output_file, 'w', encoding='utf-8') as f:
        f.write('''"""
Auto-generated tests from ledger test suite.
Source: {source}
"""

'''.format(source=source_name))
        f.write('\n'.join(test_funcs))

    return len(test_funcs)


def generate_conftest(output_dir: Path):
    """Generate pytest conftest.py with fixtures."""
    conftest = '''"""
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
'''

    with open(output_dir / 'conftest.py', 'w') as f:
        f.write(conftest)


def generate_requirements(output_dir: Path):
    """Generate requirements.txt for tests."""
    with open(output_dir / 'requirements.txt', 'w') as f:
        f.write('pytest>=7.0.0\n')


def main():
    # Paths
    script_dir = Path(__file__).parent
    src_test_dir = script_dir / 'workspace' / 'src' / 'test'
    output_dir = script_dir / 'tests'

    # Create output directory
    output_dir.mkdir(exist_ok=True)

    # Generate conftest and requirements
    generate_conftest(output_dir)
    generate_requirements(output_dir)

    total_tests = 0
    total_files = 0

    for test_dir_name in TEST_DIRS:
        test_dir = src_test_dir / test_dir_name
        if not test_dir.exists():
            print(f"Skipping {test_dir_name} - directory not found")
            continue

        print(f"Processing {test_dir_name}...")

        for test_file in sorted(test_dir.glob('*.test')):
            tests = parse_test_file(test_file)
            if tests:
                source_name = f"{test_dir_name}_{test_file.stem}"
                count = generate_pytest_file(tests, output_dir, source_name)
                if count > 0:
                    total_tests += count
                    total_files += 1
                    print(f"  {test_file.name}: {count} tests")

    print(f"\nGenerated {total_tests} tests in {total_files} files")
    print(f"Output directory: {output_dir}")


if __name__ == '__main__':
    main()
