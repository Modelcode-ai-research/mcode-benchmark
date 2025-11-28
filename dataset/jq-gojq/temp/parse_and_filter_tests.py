#!/usr/bin/env python3
"""
Parse jq.test format and filter tests by running against both jq and gojq.
Only keep tests where both implementations produce identical output.
"""

import subprocess
import json
import sys
from pathlib import Path
from typing import List, Dict, Tuple


def parse_jq_test_file(filepath: str) -> List[Dict]:
    """Parse jq.test 3-line format: program, input, expected_output."""
    with open(filepath) as f:
        lines = [l.rstrip('\n\r') for l in f.readlines()]

    tests = []
    i = 0
    test_num = 0

    while i < len(lines):
        # Skip comments and blank lines
        while i < len(lines) and (lines[i].startswith('#') or lines[i].strip() == ''):
            i += 1

        if i + 2 >= len(lines):
            break

        program = lines[i]
        input_json = lines[i + 1]
        expected = lines[i + 2]

        # Skip if program looks like a comment
        if program.startswith('#'):
            i += 1
            continue

        test_num += 1
        tests.append({
            'id': test_num,
            'program': program,
            'input': input_json,
            'expected': expected
        })
        i += 3

    return tests


def run_jq_test(binary_path: str, program: str, input_json: str) -> Tuple[bool, str, str]:
    """
    Run a jq program with input and return (success, stdout, stderr).
    Returns (False, "", stderr) on error.
    """
    try:
        result = subprocess.run(
            [binary_path, program],
            input=input_json,
            capture_output=True,
            text=True,
            timeout=5
        )
        return (result.returncode == 0, result.stdout, result.stderr)
    except subprocess.TimeoutExpired:
        return (False, "", "TIMEOUT")
    except Exception as e:
        return (False, "", str(e))


def normalize_output(output: str) -> str:
    """Normalize output for comparison (trim whitespace, normalize newlines)."""
    return output.strip()


def filter_compatible_tests(tests: List[Dict], jq_binary: str, gojq_binary: str) -> List[Dict]:
    """
    Run all tests against both binaries.
    Keep only tests where both produce identical output.
    """
    compatible = []

    print(f"Testing {len(tests)} test cases...")
    print(f"jq binary: {jq_binary}")
    print(f"gojq binary: {gojq_binary}")
    print()

    for i, test in enumerate(tests):
        if i % 50 == 0:
            print(f"Progress: {i}/{len(tests)} tests processed, {len(compatible)} compatible so far")

        # Run against jq
        jq_success, jq_out, jq_err = run_jq_test(jq_binary, test['program'], test['input'])

        # Run against gojq
        gojq_success, gojq_out, gojq_err = run_jq_test(gojq_binary, test['program'], test['input'])

        # Both must succeed
        if not jq_success or not gojq_success:
            continue

        # Outputs must be identical
        if normalize_output(jq_out) == normalize_output(gojq_out):
            compatible.append({
                **test,
                'output': jq_out.strip()  # Use the actual output
            })

    print(f"\nFiltering complete: {len(compatible)}/{len(tests)} tests are compatible")
    return compatible


def generate_pytest_file(tests: List[Dict], output_file: str):
    """Generate pytest file from filtered tests."""

    # Group tests by category for better organization
    def categorize(program: str) -> str:
        if program in ['.', '..']:
            return 'basic'
        elif program.startswith('[') or '.[]' in program:
            return 'array'
        elif any(fn in program for fn in ['map', 'select', 'keys', 'length', 'add', 'group_by', 'unique', 'sort', 'reverse', 'min', 'max', 'flatten', 'range']):
            return 'builtin_functions'
        elif '@' in program:
            return 'format'
        elif '|' in program:
            return 'pipe'
        elif 'def ' in program:
            return 'functions'
        else:
            return 'other'

    by_category = {}
    for test in tests:
        cat = categorize(test['program'])
        if cat not in by_category:
            by_category[cat] = []
        by_category[cat].append(test)

    # Generate pytest file
    with open(output_file, 'w') as f:
        f.write('"""\n')
        f.write('Comprehensive integration tests for jq/gojq JSON processor.\n')
        f.write('\n')
        f.write(f'Auto-generated from jq test suite. {len(tests)} tests total.\n')
        f.write('Tests are filtered to include only cases where jq and gojq produce identical output.\n')
        f.write('"""\n\n')
        f.write('import subprocess\n')
        f.write('import pytest\n')
        f.write('from pathlib import Path\n\n\n')

        for category, cat_tests in sorted(by_category.items()):
            class_name = ''.join(word.capitalize() for word in category.split('_'))
            f.write(f'class Test{class_name}:\n')
            f.write(f'    """{category.replace("_", " ").title()} tests - {len(cat_tests)} cases."""\n\n')

            for test in cat_tests:
                # Create safe function name
                func_name = f"test_{category}_{test['id']}"

                # Escape strings for Python
                program = test['program'].replace('\\', '\\\\').replace('"', '\\"')
                input_json = test['input'].replace('\\', '\\\\').replace('"', '\\"')
                expected = test['output'].replace('\\', '\\\\').replace('"', '\\"')

                f.write(f'    def {func_name}(self, jq_binary):\n')
                f.write(f'        """Test: {program[:60]}"""\n')
                f.write(f'        result = subprocess.run(\n')
                f.write(f'            [str(jq_binary), "{program}"],\n')
                f.write(f'            input="{input_json}",\n')
                f.write(f'            capture_output=True,\n')
                f.write(f'            text=True\n')
                f.write(f'        )\n')
                f.write(f'        assert result.returncode == 0\n')
                f.write(f'        assert result.stdout.strip() == "{expected}"\n\n')

    print(f"Generated pytest file: {output_file}")
    print(f"Total tests: {len(tests)}")
    for cat, cat_tests in sorted(by_category.items()):
        print(f"  {cat}: {len(cat_tests)}")


def build_binaries():
    """Build both jq and gojq binaries."""
    import os

    print("Building jq (C)...")
    os.chdir("workspace/src")
    subprocess.run("autoreconf -i && ./configure --with-oniguruma=builtin && make", shell=True, check=True)
    os.chdir("../..")
    print("jq built successfully\n")

    print("Building gojq (Go)...")
    os.chdir("workspace/dst")
    subprocess.run("go mod download && go build -o gojq ./cmd/gojq", shell=True, check=True)
    os.chdir("../..")
    print("gojq built successfully\n")


def main():
    # Paths
    jq_test_file = "workspace/src/tests/jq.test"
    jq_binary = "workspace/src/jq"
    gojq_binary = "workspace/dst/gojq"
    output_file = "tests/test_jq_comprehensive.py"

    # Check test file exists
    if not Path(jq_test_file).exists():
        print(f"Error: {jq_test_file} not found")
        return 1

    # Build binaries if they don't exist
    if not Path(jq_binary).exists() or not Path(gojq_binary).exists():
        print("Binaries not found. Building them first...\n")
        try:
            build_binaries()
        except Exception as e:
            print(f"Error building binaries: {e}")
            print("Please build manually or run: python3 test.py --test both")
            return 1

    print("Step 1: Parsing jq.test...")
    tests = parse_jq_test_file(jq_test_file)
    print(f"Parsed {len(tests)} test cases\n")

    print("Step 2: Filtering tests by running against both binaries...")
    compatible_tests = filter_compatible_tests(tests, jq_binary, gojq_binary)
    print()

    print("Step 3: Generating pytest file...")
    generate_pytest_file(compatible_tests, output_file)
    print("\nDone!")

    return 0


if __name__ == '__main__':
    sys.exit(main())
