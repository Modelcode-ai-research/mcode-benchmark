#!/usr/bin/env python3
"""
Generate pytest tests from Ledger's baseline test files.

This script parses Ledger's native .test file format and converts them
to pytest test cases. The .test format consists of:
1. Ledger journal data at the top
2. Multiple test blocks defined by "test <command>" and "end test"

Tests that rely on internal implementation details are excluded.
"""

import os
import re
import argparse
from pathlib import Path
from typing import List, Tuple, Optional, Dict
from dataclasses import dataclass


@dataclass
class TestCase:
    """Represents a single test case extracted from a .test file."""
    command: str
    expected_output: List[str]
    expected_error: Optional[List[str]]
    expected_exitcode: int
    source_file: str
    test_index: int


@dataclass
class TestFile:
    """Represents a parsed .test file."""
    filename: str
    ledger_data: str
    test_cases: List[TestCase]


# Tests to exclude - these rely on implementation details or have issues
EXCLUDED_TESTS = {
    # Python-specific tests
    'cmd-script.test',  # Requires Python bindings
    # Tests with internal implementation details
    'opt-verify.test',  # Internal verification
    'opt-trace.test',   # Internal tracing
    'opt-debug.test',   # Debug features
    # Tests with platform-specific behavior
    'feat-time-implicit.test',  # Time zone dependent
    # Tests requiring external files
    'cmd-source.test',  # Requires external source file
    'dir-import.test',  # Requires import directory
    'dir-import_py.test',  # Requires Python import
    'dir-python_py.test',  # Requires Python bindings
    'feat-import_py.test',  # Requires Python import
    'feat-option_py.test',  # Requires Python bindings
    'feat-value_py.test',   # Requires Python bindings
    'opt-lisp-date-format.test',  # Lisp-specific date format output
    # Tests with $sourcepath dependencies (path varies in our environment)
    'cmd-convert.test',  # Uses $sourcepath
    'feat-convert-with-directives.test',  # Uses /dev/null and external paths
    'cmd-stats.test',    # Output contains $sourcepath
    'cmd-stats1.test',   # Output contains $sourcepath
    # Tests with path-specific output
    'dir-apply.test',    # Output may contain paths
}

# Commands that are implementation-specific and should be excluded
EXCLUDED_COMMANDS = {
    '--verify',
    '--trace',
    '--debug',
    'python',
    'server',
}


def parse_test_file(filepath: Path) -> Optional[TestFile]:
    """
    Parse a Ledger .test file into structured test cases.

    Returns None if the file should be excluded.
    """
    filename = filepath.name

    if filename in EXCLUDED_TESTS:
        return None

    try:
        with open(filepath, 'r', encoding='utf-8') as f:
            content = f.read()
    except Exception as e:
        print(f"Warning: Could not read {filepath}: {e}")
        return None

    # Split into ledger data and test blocks
    # Ledger data is everything before the first "test " line
    lines = content.split('\n')

    ledger_data_lines = []
    test_section_started = False
    test_blocks: List[Tuple[str, List[str], List[str], int]] = []

    current_command = None
    current_output: List[str] = []
    current_error: List[str] = []
    in_error = False
    expected_exitcode = 0

    for line in lines:
        if line.startswith('test '):
            test_section_started = True
            # Parse command and optional exit code
            command_part = line[5:].strip()
            match = re.match(r'(.*?)\s*->\s*(\d+)\s*$', command_part)
            if match:
                current_command = match.group(1).strip()
                expected_exitcode = int(match.group(2))
            else:
                current_command = command_part
                expected_exitcode = 0
            current_output = []
            current_error = []
            in_error = False

        elif line.startswith('end test'):
            if current_command is not None:
                # Check if command uses excluded features
                skip = False
                for excl in EXCLUDED_COMMANDS:
                    if excl in current_command:
                        skip = True
                        break

                if not skip:
                    test_blocks.append((
                        current_command,
                        current_output.copy(),
                        current_error.copy() if current_error else [],
                        expected_exitcode
                    ))
            current_command = None

        elif current_command is not None:
            # Inside a test block
            if line == '__ERROR__':
                in_error = True
            elif in_error:
                current_error.append(line)
            else:
                current_output.append(line)
        elif not test_section_started:
            ledger_data_lines.append(line)

    if not test_blocks:
        return None

    # Build ledger data string
    ledger_data = '\n'.join(ledger_data_lines)

    # Create test cases
    test_cases = []
    for i, (cmd, output, error, exitcode) in enumerate(test_blocks):
        test_cases.append(TestCase(
            command=cmd,
            expected_output=output,
            expected_error=error if error else None,
            expected_exitcode=exitcode,
            source_file=filename,
            test_index=i
        ))

    return TestFile(
        filename=filename,
        ledger_data=ledger_data,
        test_cases=test_cases
    )


def escape_string(s: str) -> str:
    """Escape a string for Python source code."""
    return s.replace('\\', '\\\\').replace('"', '\\"').replace('\n', '\\n')


def generate_test_method(test: TestCase, ledger_data_var: str, class_index: int) -> str:
    """Generate a pytest test method for a single test case."""
    # Create a safe method name
    cmd_summary = re.sub(r'[^a-zA-Z0-9]', '_', test.command[:30])
    method_name = f"test_{test.test_index:02d}_{cmd_summary}".lower()
    method_name = re.sub(r'_+', '_', method_name).strip('_')

    # Join expected output lines and escape for Python string
    # Use repr() to properly escape all special characters including quotes
    expected_output_lines = test.expected_output
    expected_output_repr = repr('\n'.join(expected_output_lines))

    # Also use repr for the command to handle special characters
    command_repr = repr(test.command)

    code = f'''
    def {method_name}(self, ledger_binary):
        """Test: {escape_string(test.command)}"""
        import shlex

        ledger_data = {ledger_data_var}
        command = {command_repr}
        args = shlex.split(command)

        result = ledger_binary.run_with_file(ledger_data, args)

        expected_output = {expected_output_repr}

        # Compare output (strip trailing whitespace from each line)
        actual_lines = [line.rstrip() for line in result.stdout.split('\\n')]
        expected_lines = [line.rstrip() for line in expected_output.split('\\n')]

        # Remove trailing empty lines
        while actual_lines and not actual_lines[-1]:
            actual_lines.pop()
        while expected_lines and not expected_lines[-1]:
            expected_lines.pop()

        assert actual_lines == expected_lines, (
            f"Output mismatch for {{command!r}}\\n"
            f"Expected:\\n{{expected_output}}\\n"
            f"Actual:\\n{{result.stdout}}"
        )
'''

    # Add exit code check if non-zero expected
    if test.expected_exitcode != 0:
        code += f'''
        assert result.returncode == {test.expected_exitcode}, (
            f"Exit code mismatch: expected {test.expected_exitcode}, got {{result.returncode}}"
        )
'''

    return code


def generate_test_class(test_file: TestFile, class_index: int) -> str:
    """Generate a pytest test class for a test file."""
    # Create class name from filename
    class_name = os.path.splitext(test_file.filename)[0]
    class_name = ''.join(word.capitalize() for word in re.split(r'[-_]', class_name))
    class_name = f"Test{class_name}"

    # Store ledger data as class attribute
    ledger_data_escaped = test_file.ledger_data.replace('\\', '\\\\').replace('"""', '\\"\\"\\"')
    ledger_data_var = f'LEDGER_DATA_{class_index}'

    code = f'''
# Ledger data for {test_file.filename}
{ledger_data_var} = """{ledger_data_escaped}"""


class {class_name}:
    """Tests from {test_file.filename} - {len(test_file.test_cases)} test cases."""
'''

    for test in test_file.test_cases:
        code += generate_test_method(test, ledger_data_var, class_index)

    return code


def main():
    parser = argparse.ArgumentParser(description='Generate pytest tests from Ledger test files')
    parser.add_argument('--source-dir', type=Path,
                        default=Path(__file__).parent / 'workspace' / 'src' / 'test' / 'baseline',
                        help='Directory containing .test files')
    parser.add_argument('--output', type=Path,
                        default=Path(__file__).parent / 'tests' / 'test_ledger.py',
                        help='Output pytest file')
    parser.add_argument('--max-tests', type=int, default=100,
                        help='Maximum number of test files to convert (for manageable test suite)')
    args = parser.parse_args()

    # Find all .test files
    test_files_path = args.source_dir
    if not test_files_path.exists():
        print(f"Error: Source directory not found: {test_files_path}")
        return 1

    test_files = sorted(test_files_path.glob('*.test'))

    # Priority order - start with core commands
    priority_order = [
        'cmd-balance.test',
        'cmd-register.test',
        'cmd-accounts.test',
        'cmd-payees.test',
        'cmd-print.test',
        'cmd-csv.test',
        'cmd-equity.test',
        'cmd-stats.test',
        'cmd-commodities.test',
        'cmd-tags.test',
        'cmd-prices.test',
        'cmd-budget.test',
        'cmd-cleared.test',
    ]

    # Sort files with priority ones first
    priority_files = []
    other_files = []

    for tf in test_files:
        if tf.name in priority_order:
            priority_files.append(tf)
        else:
            other_files.append(tf)

    # Sort priority files by their order in the list
    priority_files.sort(key=lambda x: priority_order.index(x.name) if x.name in priority_order else 999)

    sorted_files = priority_files + other_files

    # Parse test files
    parsed_files: List[TestFile] = []
    total_tests = 0

    for test_file in sorted_files:
        if len(parsed_files) >= args.max_tests:
            break

        parsed = parse_test_file(test_file)
        if parsed and parsed.test_cases:
            parsed_files.append(parsed)
            total_tests += len(parsed.test_cases)

    print(f"Parsed {len(parsed_files)} test files with {total_tests} total test cases")

    # Generate pytest file
    output = '''"""
Integration tests for Ledger CLI.

Auto-generated from Ledger's baseline test suite.
Tests verify CLI behavior through stdin/stdout/exit codes.
"""

import subprocess
import pytest


'''

    for i, test_file in enumerate(parsed_files):
        output += generate_test_class(test_file, i)
        output += '\n'

    # Write output file
    args.output.parent.mkdir(parents=True, exist_ok=True)
    with open(args.output, 'w', encoding='utf-8') as f:
        f.write(output)

    print(f"Generated {args.output}")
    print(f"Total: {len(parsed_files)} test classes, {total_tests} test cases")

    return 0


if __name__ == '__main__':
    exit(main())
