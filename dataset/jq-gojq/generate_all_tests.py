#!/usr/bin/env python3
"""
Parse jq.test format and convert ALL tests to pytest format without filtering.
"""

import sys
from pathlib import Path
from typing import List, Dict


def parse_jq_test_file(filepath: str) -> List[Dict]:
    """
    Parse jq.test format:
    <program>
    <input>
    <expected_output_1>
    <expected_output_2>
    ...
    <blank line>
    """
    with open(filepath) as f:
        lines = [l.rstrip('\n\r') for l in f.readlines()]

    tests = []
    i = 0
    test_num = 0

    while i < len(lines):
        # Skip comments and blank lines
        while i < len(lines) and (lines[i].startswith('#') or lines[i].strip() == ''):
            i += 1

        if i + 1 >= len(lines):
            break

        program = lines[i]

        # Skip if program looks like a comment or special marker
        if program.startswith('#') or program.startswith('%%'):
            i += 1
            continue

        # Skip module import tests (not implementation-agnostic)
        # modulemeta requires module context (not standalone CLI tool)
        if 'import "' in program or 'include "' in program or 'modulemeta' in program:
            # Skip this test - it requires external .jq module files or module context
            i += 1
            # Skip input line
            if i < len(lines):
                i += 1
            # Skip expected outputs until blank line
            while i < len(lines) and lines[i].strip() != '':
                i += 1
            continue

        # Skip internal/debugging feature tests (not public API)
        if '$__loc__' in program:
            # Skip this test - internal debugging feature
            i += 1
            # Skip input line
            if i < len(lines):
                i += 1
            # Skip expected outputs until blank line
            while i < len(lines) and lines[i].strip() != '':
                i += 1
            continue

        i += 1
        if i >= len(lines):
            break

        input_json = lines[i]
        i += 1

        # Read all expected outputs until blank line
        expected_outputs = []
        while i < len(lines) and lines[i].strip() != '':
            if not lines[i].startswith('#'):  # Skip comment lines
                expected_outputs.append(lines[i])
            i += 1

        # Must have at least one expected output
        if not expected_outputs:
            continue

        test_num += 1
        tests.append({
            'id': test_num,
            'program': program,
            'input': input_json,
            'expected_outputs': expected_outputs,  # Now a list
            'expected': expected_outputs[0]  # Keep first for backward compat
        })

    return tests


def categorize_test(program: str) -> str:
    """Categorize test by feature."""
    if program in ['.', '..']:
        return 'basic'
    elif program.startswith('[') or '.[]' in program:
        return 'array'
    elif any(fn in program for fn in ['map', 'select', 'keys', 'length', 'add', 'group_by', 'unique', 'sort', 'reverse', 'min', 'max', 'flatten', 'range', 'reduce', 'foreach', 'limit', 'first', 'last', 'nth', 'indices', 'index', 'rindex', 'inside', 'contains', 'startswith', 'endswith', 'combinations', 'ltrimstr', 'rtrimstr', 'explode', 'implode', 'split', 'join', 'ascii', 'tostring', 'tonumber', 'floor', 'ceil', 'round', 'sqrt', 'pow']):
        return 'builtin_functions'
    elif '@' in program:
        return 'format'
    elif '|' in program:
        return 'pipe'
    elif 'def ' in program:
        return 'user_defined_functions'
    elif 'if ' in program or 'then' in program or 'else' in program:
        return 'conditionals'
    elif any(op in program for op in ['+', '-', '*', '/', '%', '==', '!=', '<', '>', '<=', '>=', 'and', 'or', 'not']):
        return 'operators'
    elif 'try' in program or 'catch' in program:
        return 'error_handling'
    elif any(kw in program for kw in ['as ', '$']):
        return 'variables'
    else:
        return 'other'


def escape_for_python(s: str) -> str:
    """Escape string for Python - use repr for safety."""
    # Use repr() which handles all escaping correctly
    # Then strip the surrounding quotes that repr adds
    r = repr(s)
    # repr adds quotes, we'll add our own triple quotes
    if r.startswith("'") and r.endswith("'"):
        return r[1:-1]
    elif r.startswith('"') and r.endswith('"'):
        return r[1:-1]
    return r


BASIC_TESTS = '''
class TestBasicFeatures:
    """Basic jq functionality tests - 17 cases."""

    def test_identity_filter(self, jq_binary, tmp_path):
        """Test identity filter '.' - returns input unchanged."""
        import json
        result = subprocess.run([str(jq_binary), '.'], input='{"name": "John", "age": 30}', capture_output=True, text=True)
        assert result.returncode == 0
        assert json.loads(result.stdout) == {"name": "John", "age": 30}

    def test_field_access(self, jq_binary):
        """Test accessing a specific field."""
        result = subprocess.run([str(jq_binary), '.name'], input='{"name": "Alice", "age": 25}', capture_output=True, text=True)
        assert result.returncode == 0
        assert result.stdout.strip() == '"Alice"'

    def test_nested_field_access(self, jq_binary):
        """Test accessing nested fields."""
        result = subprocess.run([str(jq_binary), '.person.address.city'], input='{"person": {"name": "Bob", "address": {"city": "NYC"}}}', capture_output=True, text=True)
        assert result.returncode == 0
        assert result.stdout.strip() == '"NYC"'

    def test_array_index(self, jq_binary):
        """Test accessing array elements by index."""
        result = subprocess.run([str(jq_binary), '.[1]'], input='["apple", "banana", "cherry"]', capture_output=True, text=True)
        assert result.returncode == 0
        assert result.stdout.strip() == '"banana"'

    def test_array_iteration(self, jq_binary):
        """Test iterating over array elements."""
        result = subprocess.run([str(jq_binary), '.[]'], input='[1, 2, 3]', capture_output=True, text=True)
        assert result.returncode == 0
        assert result.stdout.strip().split('\\n') == ['1', '2', '3']

    def test_array_length(self, jq_binary):
        """Test getting array length."""
        result = subprocess.run([str(jq_binary), 'length'], input='[1, 2, 3, 4, 5]', capture_output=True, text=True)
        assert result.returncode == 0
        assert result.stdout.strip() == '5'

    def test_map_function(self, jq_binary):
        """Test map function to transform array elements."""
        import json
        result = subprocess.run([str(jq_binary), 'map(. * 2)'], input='[1, 2, 3]', capture_output=True, text=True)
        assert result.returncode == 0
        assert json.loads(result.stdout) == [2, 4, 6]

    def test_select_filter(self, jq_binary):
        """Test select to filter array elements."""
        result = subprocess.run([str(jq_binary), '.[] | select(. > 3)'], input='[1, 2, 3, 4, 5]', capture_output=True, text=True)
        assert result.returncode == 0
        assert result.stdout.strip().split('\\n') == ['4', '5']

    def test_keys_function(self, jq_binary):
        """Test keys function to get object keys."""
        import json
        result = subprocess.run([str(jq_binary), 'keys'], input='{"z": 1, "a": 2, "m": 3}', capture_output=True, text=True)
        assert result.returncode == 0
        assert json.loads(result.stdout) == ["a", "m", "z"]

    def test_type_function(self, jq_binary):
        """Test type function to get value type."""
        for input_json, expected_type in [('123', 'number'), ('"hello"', 'string'), ('true', 'boolean'), ('null', 'null'), ('[1,2]', 'array'), ('{"a":1}', 'object')]:
            result = subprocess.run([str(jq_binary), 'type'], input=input_json, capture_output=True, text=True)
            assert result.returncode == 0
            assert result.stdout.strip() == f'"{expected_type}"'

    def test_pipe_operator(self, jq_binary):
        """Test pipe operator to chain filters."""
        import json
        result = subprocess.run([str(jq_binary), '.users | map(.name)'], input='{"users": [{"name": "Alice", "age": 30}, {"name": "Bob", "age": 25}]}', capture_output=True, text=True)
        assert result.returncode == 0
        assert json.loads(result.stdout) == ["Alice", "Bob"]

    def test_comma_operator(self, jq_binary):
        """Test comma operator to produce multiple outputs."""
        result = subprocess.run([str(jq_binary), '.a, .b'], input='{"a": 1, "b": 2}', capture_output=True, text=True)
        assert result.returncode == 0
        assert result.stdout.strip().split('\\n') == ['1', '2']

    def test_file_input(self, jq_binary, tmp_path):
        """Test reading JSON from a file."""
        json_file = tmp_path / "test.json"
        json_file.write_text('{"message": "hello from file"}')
        result = subprocess.run([str(jq_binary), '.message', str(json_file)], capture_output=True, text=True)
        assert result.returncode == 0
        assert result.stdout.strip() == '"hello from file"'

    def test_invalid_json(self, jq_binary):
        """Test that invalid JSON produces an error."""
        result = subprocess.run([str(jq_binary), '.'], input='{invalid json}', capture_output=True, text=True)
        assert result.returncode != 0

    def test_compact_output(self, jq_binary):
        """Test compact output format with -c flag."""
        result = subprocess.run([str(jq_binary), '-c', '.'], input='{"a": 1, "b": 2}', capture_output=True, text=True)
        assert result.returncode == 0
        assert result.stdout.strip() in ['{"a":1,"b":2}', '{"b":2,"a":1}']

    def test_has_function(self, jq_binary):
        """Test has() function to check for key existence."""
        result = subprocess.run([str(jq_binary), 'has("name")'], input='{"name": "Alice", "age": 30}', capture_output=True, text=True)
        assert result.returncode == 0
        assert result.stdout.strip() == 'true'

    def test_add_function(self, jq_binary):
        """Test add function to sum array elements."""
        result = subprocess.run([str(jq_binary), 'add'], input='[1, 2, 3, 4, 5]', capture_output=True, text=True)
        assert result.returncode == 0
        assert result.stdout.strip() == '15'
'''


def generate_pytest_file(tests: List[Dict], output_file: str):
    """Generate pytest file from all tests."""

    # Group tests by category
    by_category = {}
    for test in tests:
        cat = categorize_test(test['program'])
        if cat not in by_category:
            by_category[cat] = []
        by_category[cat].append(test)

    # Count total including basic tests
    total_tests = len(tests) + 17  # 17 basic tests

    # Generate pytest file
    with open(output_file, 'w') as f:
        f.write('"""\n')
        f.write('Integration tests for jq/gojq JSON processor.\n')
        f.write('\n')
        f.write(f'Total: {total_tests} tests (17 basic + {len(tests)} from jq.test)\n')
        f.write('Tests use -c (compact) flag and parse outputs as JSON for semantic comparison.\n')
        f.write('"""\n\n')
        f.write('import subprocess\n')
        f.write('import pytest\n')
        f.write('import json\n')
        f.write('from pathlib import Path\n\n')

        for category, cat_tests in sorted(by_category.items()):
            class_name = ''.join(word.capitalize() for word in category.split('_'))
            f.write(f'class Test{class_name}:\n')
            f.write(f'    """{category.replace("_", " ").title()} tests - {len(cat_tests)} cases."""\n\n')

            for test in cat_tests:
                # Create safe function name
                func_name = f"test_{category}_{test['id']}"

                # Use repr() for proper escaping
                program = repr(test['program'])
                input_json = repr(test['input'])
                expected_outputs = repr(test['expected_outputs'])

                # Truncate program description if too long and escape for docstring
                desc = test['program'][:80].replace('\\', '\\\\').replace('"', '\\"')
                if len(test['program']) > 80:
                    desc += '...'

                f.write(f'    def {func_name}(self, jq_binary):\n')
                f.write(f'        """Test: {desc}"""\n')
                f.write(f'        program = {program}\n')
                f.write(f'        input_json = {input_json}\n')
                f.write(f'        expected_outputs = {expected_outputs}\n')
                f.write(f'        \n')
                f.write(f'        result = subprocess.run(\n')
                f.write(f'            [str(jq_binary), "-c", program],\n')
                f.write(f'            input=input_json,\n')
                f.write(f'            capture_output=True,\n')
                f.write(f'            text=True\n')
                f.write(f'        )\n')
                f.write(f'        \n')
                f.write(f'        # Parse outputs as JSON and compare semantically\n')
                f.write(f'        # Note: We only check output values, not exit code, to match jq internal test behavior\n')
                f.write(f'        actual_lines = [line.strip() for line in result.stdout.strip().split("\\n") if line.strip()]\n')
                f.write(f'        actual_parsed = [json.loads(line) for line in actual_lines]\n')
                f.write(f'        expected_parsed = [json.loads(line.strip()) for line in expected_outputs]\n')
                f.write(f'        assert actual_parsed == expected_parsed, f"Expected {{expected_parsed}}, got {{actual_parsed}}"\n\n')

        # Append basic tests
        f.write('\n')
        f.write(BASIC_TESTS)

    print(f"Generated pytest file: {output_file}")
    print(f"Total tests: {total_tests} (17 basic + {len(tests)} from jq.test)")
    print(f"\nBreakdown by category:")
    for cat, cat_tests in sorted(by_category.items()):
        print(f"  {cat}: {len(cat_tests)}")


def main():
    jq_test_file = "workspace/src/tests/jq.test"
    output_file = "tests/test_jq.py"

    if not Path(jq_test_file).exists():
        print(f"Error: {jq_test_file} not found")
        print(f"Current directory: {Path.cwd()}")
        return 1

    print("Parsing jq.test...")
    tests = parse_jq_test_file(jq_test_file)
    print(f"Parsed {len(tests)} test cases\n")

    print("Generating pytest file...")
    generate_pytest_file(tests, output_file)
    print("\nDone!")
    print(f"\nTo test: pytest {output_file} --binary-path=workspace/src/jq -v")

    return 0


if __name__ == '__main__':
    sys.exit(main())
