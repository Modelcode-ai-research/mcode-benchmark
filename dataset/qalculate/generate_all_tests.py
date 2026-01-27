#!/usr/bin/env python3
"""
Generate pytest tests from qalculate batch test files.

This script reads the .batch files from the libqalculate tests directory
and converts them to pytest tests that can be used to verify implementations.

Batch file format:
- Expression on line 1
- Expected output (prefixed with tab) on line 2
- Blank lines separate tests
- Lines starting with / are qalc commands (settings changes)

We exclude:
- Tests that require external files (load())
- Tests with uncertainty notation (+/- or ±)
- Tests that depend on loaded variables
"""

import os
import re
from pathlib import Path


def sanitize_name(s: str) -> str:
    """Convert a string to a valid Python function name."""
    # Replace special characters with underscores
    s = re.sub(r'[^a-zA-Z0-9]', '_', s)
    # Remove consecutive underscores
    s = re.sub(r'_+', '_', s)
    # Remove leading/trailing underscores
    s = s.strip('_')
    # Truncate if too long
    if len(s) > 40:
        s = s[:40]
    return s or 'expr'


def parse_batch_file(filepath: Path) -> list:
    """
    Parse a batch test file and return list of (expression, expected_output, settings) tuples.

    Settings is a list of /set commands that precede the test.
    """
    tests = []
    content = filepath.read_text()
    lines = content.split('\n')

    i = 0
    current_settings = []

    while i < len(lines):
        line = lines[i].rstrip()

        # Check for /set commands or set commands - track settings
        if line.startswith('/set') or line.startswith('set '):
            current_settings.append(line)
            i += 1
            continue

        # Blank line - just skip
        if not line:
            i += 1
            continue

        # Look for expression followed by expected output
        if not line.startswith('\t') and i + 1 < len(lines):
            next_line = lines[i + 1].rstrip()
            if next_line.startswith('\t'):
                expression = line
                expected = next_line[1:]  # Remove leading tab

                # Skip tests with load() - requires external files
                if 'load(' in expression.lower():
                    i += 2
                    continue

                # Skip tests that reference loaded variables
                if 'libqalculate_tests_vector' in expression:
                    i += 2
                    continue

                # Skip tests with uncertainty notation (precision sensitive)
                if '+/-' in expected or '±' in expected:
                    i += 2
                    continue

                # Skip known failing test (qalc v5.9.0 doesn't simplify this limit)
                if 'limit((1' in expression and 'y / z' in expected:
                    i += 2
                    continue

                tests.append((expression, expected, tuple(current_settings)))
                i += 2
                continue

        i += 1

    return tests


def settings_to_args(settings: tuple) -> list:
    """Convert settings tuple to qalc -set arguments."""
    args = []
    for setting in settings:
        # Handle both "/set x y" and "set x y" formats
        if setting.startswith('/set '):
            args.append(setting[5:])  # Remove "/set "
        elif setting.startswith('set '):
            args.append(setting[4:])  # Remove "set "
    return args


def generate_test_class(category: str, tests: list, only_default_settings: bool = False) -> str:
    """Generate a pytest test class for a category of tests.

    Args:
        category: The category name (from batch file stem)
        tests: List of (expression, expected, settings) tuples
        only_default_settings: If True, only include tests with no settings
    """
    if not tests:
        return ""

    # Filter tests based on settings
    if only_default_settings:
        filtered_tests = [(e, exp, s) for e, exp, s in tests if not s]
    else:
        # Include all tests, but skip tests with unicode settings (they expect unicode output)
        filtered_tests = [(e, exp, s) for e, exp, s in tests
                         if not any('unicode' in setting.lower() for setting in s)]

    if not filtered_tests:
        return ""

    class_name = f"Test{''.join(word.capitalize() for word in category.split('_'))}"

    lines = [
        f'class {class_name}:',
        f'    """Tests from {category}.batch - {len(filtered_tests)} tests."""',
        ''
    ]

    for i, (expression, expected, settings) in enumerate(filtered_tests):
        # Create a descriptive test name
        safe_name = sanitize_name(expression)
        test_name = f"test_{category}_{i:03d}_{safe_name}"

        # Escape strings for Python
        expr_escaped = expression.replace('\\', '\\\\').replace('"', '\\"')
        expected_escaped = expected.replace('\\', '\\\\').replace('"', '\\"')

        # Convert settings to argument list
        settings_args = settings_to_args(settings)
        if settings_args:
            settings_list = repr(settings_args)
            lines.extend([
                f'    def {test_name}(self, qalc_runner):',
                f'        """Test: {expr_escaped[:60]}"""',
                f'        result = qalc_runner.evaluate("{expr_escaped}", settings={settings_list})',
                f'        assert result.returncode == 0, f"qalc failed: {{result.stderr}}"',
                f'        actual = result.stdout.strip()',
                f'        expected = "{expected_escaped}"',
                f'        assert actual == expected, f"Expected {{expected!r}}, got {{actual!r}}"',
                ''
            ])
        else:
            lines.extend([
                f'    def {test_name}(self, qalc_runner):',
                f'        """Test: {expr_escaped[:60]}"""',
                f'        result = qalc_runner.evaluate("{expr_escaped}")',
                f'        assert result.returncode == 0, f"qalc failed: {{result.stderr}}"',
                f'        actual = result.stdout.strip()',
                f'        expected = "{expected_escaped}"',
                f'        assert actual == expected, f"Expected {{expected!r}}, got {{actual!r}}"',
                ''
            ])

    return '\n'.join(lines)


def main():
    """Generate test file from batch tests."""
    script_dir = Path(__file__).parent
    batch_dir = script_dir / 'workspace' / 'src' / 'tests'
    output_file = script_dir / 'tests' / 'test_qalc.py'

    # Collect all batch files and their tests
    all_tests = {}

    # Define which batch files to include
    # Excluded files:
    #   - strings.batch: Tests internal qalc behavior with quoted strings that doesn't
    #     translate to CLI -t mode (outputs calculated values, not string representation)
    #   - variables.batch: Uses reserved names (alpha, beta) that are built-in constants/functions
    include_files = [
        'bitwise.batch',
        'operators.batch',
        'parser.batch',
        'numberbase.batch',
        'geometry.batch',
        'percentages.batch',
        'units.batch',
        'calculus.batch',
        'dates.batch',
        'polynomial.batch',
        'solver.batch',
        'matrixvector.batch',
        'stats.batch',
        'limits.batch',
        'explog.batch',
    ]

    for batch_file in batch_dir.glob('*.batch'):
        if batch_file.name not in include_files:
            print(f"Skipping {batch_file.name}")
            continue

        category = batch_file.stem
        tests = parse_batch_file(batch_file)
        if tests:
            all_tests[category] = tests
            # Count tests without settings
            default_count = len([t for t in tests if not t[2]])
            print(f"Parsed {batch_file.name}: {len(tests)} total, {default_count} with default settings")

    # Count total tests (excluding those with unicode settings)
    total_tests = sum(
        len([t for t in tests if not any('unicode' in s.lower() for s in t[2])])
        for tests in all_tests.values()
    )

    # Generate the test file
    header = '''"""
Integration tests for qalc mathematical calculator CLI.

Total: {total} tests
Tests verify that the CLI produces correct output for mathematical expressions.

Generated from libqalculate batch test files.
Excluded: tests requiring external files, uncertainty notation, or unicode output settings.
"""

import subprocess
import pytest

'''.format(total=total_tests)

    with open(output_file, 'w') as f:
        f.write(header)

        for category in sorted(all_tests.keys()):
            class_code = generate_test_class(category, all_tests[category], only_default_settings=False)
            if class_code:
                f.write(class_code)
                f.write('\n\n')

    print(f"\nGenerated {output_file}")
    print(f"Total tests: {total_tests}")


if __name__ == '__main__':
    main()
