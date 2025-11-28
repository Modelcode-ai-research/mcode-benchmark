#!/usr/bin/env python3
"""
Filter test_jq_comprehensive.py to keep only tests that pass on both jq and gojq.
Reads the comprehensive test file, runs each test, and generates a filtered version.
"""

import subprocess
import re
import sys
from pathlib import Path
from typing import List, Dict, Tuple


def extract_tests_from_file(filepath: str) -> List[Dict]:
    """Extract test information from the generated test file."""
    with open(filepath) as f:
        content = f.read()

    tests = []
    # Pattern to match test functions
    pattern = r'def (test_\w+_\d+)\(self, jq_binary\):\s+"""Test: (.+?)"""\s+program = (.+?)\s+input_json = (.+?)\s+expected = (.+?)\s+'

    matches = re.finditer(pattern, content, re.MULTILINE | re.DOTALL)

    for match in matches:
        func_name = match.group(1)
        desc = match.group(2)
        program_line = match.group(3).strip()
        input_line = match.group(4).strip()
        expected_line = match.group(5).strip()

        # Extract the actual string values (they're repr'd)
        try:
            program = eval(program_line)
            input_json = eval(input_line)
            expected = eval(expected_line)

            # Extract category and id from function name
            parts = func_name.split('_')
            test_id = int(parts[-1])
            category = '_'.join(parts[1:-1])

            tests.append({
                'func_name': func_name,
                'category': category,
                'id': test_id,
                'desc': desc,
                'program': program,
                'input': input_json,
                'expected': expected
            })
        except:
            print(f"Warning: Could not parse test {func_name}")
            continue

    return tests


def run_test(binary: str, program: str, input_json: str) -> Tuple[bool, str, str]:
    """Run a test and return (success, stdout, stderr)."""
    try:
        result = subprocess.run(
            [binary, program],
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


def filter_compatible_tests(tests: List[Dict], jq_binary: str, gojq_binary: str) -> List[Dict]:
    """Keep only tests where both implementations succeed with identical output."""
    compatible = []

    print(f"Filtering {len(tests)} tests...")
    print(f"jq: {jq_binary}")
    print(f"gojq: {gojq_binary}\n")

    for i, test in enumerate(tests):
        if (i + 1) % 50 == 0:
            print(f"Progress: {i+1}/{len(tests)} | Compatible: {len(compatible)}")

        # Run on jq
        jq_ok, jq_out, jq_err = run_test(jq_binary, test['program'], test['input'])

        # Run on gojq
        gojq_ok, gojq_out, gojq_err = run_test(gojq_binary, test['program'], test['input'])

        # Both must succeed and produce identical output
        if jq_ok and gojq_ok and jq_out.strip() == gojq_out.strip():
            compatible.append(test)

    print(f"\nFiltering complete!")
    print(f"Compatible: {len(compatible)}/{len(tests)} ({100*len(compatible)//len(tests)}%)\n")

    return compatible


def generate_filtered_test_file(tests: List[Dict], output_file: str):
    """Generate pytest file with only compatible tests."""

    # Group by category
    by_category = {}
    for test in tests:
        cat = test['category']
        if cat not in by_category:
            by_category[cat] = []
        by_category[cat].append(test)

    with open(output_file, 'w') as f:
        f.write('"""\n')
        f.write('Filtered integration tests for jq/gojq JSON processor.\n')
        f.write('\n')
        f.write(f'Contains {len(tests)} tests that pass identically on both jq and gojq.\n')
        f.write('Tests with output format differences or incompatibilities have been filtered out.\n')
        f.write('"""\n\n')
        f.write('import subprocess\n')
        f.write('import pytest\n')
        f.write('from pathlib import Path\n\n\n')

        for category, cat_tests in sorted(by_category.items()):
            class_name = ''.join(word.capitalize() for word in category.split('_'))
            f.write(f'class Test{class_name}:\n')
            f.write(f'    """{category.replace("_", " ").title()} - {len(cat_tests)} compatible tests."""\n\n')

            for test in cat_tests:
                program = repr(test['program'])
                input_json = repr(test['input'])
                expected = repr(test['expected'])
                desc = test['desc'][:80].replace('\\', '\\\\').replace('"', '\\"')
                if len(test['desc']) > 80:
                    desc += '...'

                f.write(f'    def {test["func_name"]}(self, jq_binary):\n')
                f.write(f'        """Test: {desc}"""\n')
                f.write(f'        program = {program}\n')
                f.write(f'        input_json = {input_json}\n')
                f.write(f'        expected = {expected}\n')
                f.write(f'        \n')
                f.write(f'        result = subprocess.run(\n')
                f.write(f'            [str(jq_binary), program],\n')
                f.write(f'            input=input_json,\n')
                f.write(f'            capture_output=True,\n')
                f.write(f'            text=True\n')
                f.write(f'        )\n')
                f.write(f'        assert result.returncode == 0, f"Command failed: {{result.stderr}}"\n')
                f.write(f'        assert result.stdout.strip() == expected.strip()\n\n')

    print(f"Generated: {output_file}")
    print(f"Total tests: {len(tests)}")
    print(f"\nBreakdown by category:")
    for cat, cat_tests in sorted(by_category.items()):
        print(f"  {cat}: {len(cat_tests)}")


def main():
    input_file = "tests/test_jq_comprehensive.py"
    jq_binary = "workspace/src/jq"
    gojq_binary = "workspace/dst/gojq"
    output_file = "tests/test_jq_filtered.py"

    # Check files exist
    if not Path(input_file).exists():
        print(f"Error: {input_file} not found")
        return 1

    if not Path(jq_binary).exists() or not Path(gojq_binary).exists():
        print(f"Error: Binaries not found. Run 'python3 test.py --test both' first to build them.")
        return 1

    print("Step 1: Extracting tests from comprehensive test file...")
    tests = extract_tests_from_file(input_file)
    print(f"Extracted {len(tests)} tests\n")

    print("Step 2: Running tests against both implementations...")
    compatible_tests = filter_compatible_tests(tests, jq_binary, gojq_binary)

    print("Step 3: Generating filtered test file...")
    generate_filtered_test_file(compatible_tests, output_file)

    print(f"\nDone! Use the filtered tests by updating benchmark.yml to use '{output_file}'")
    return 0


if __name__ == '__main__':
    sys.exit(main())
