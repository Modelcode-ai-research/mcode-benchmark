#!/usr/bin/env python3
"""
Generate pytest tests from bc test files.

Uses pytest.mark.parametrize to create individual test cases for each expected output,
while running bc with the full test file to maintain state correctly.
"""

import os
import re
from pathlib import Path

# All test categories to include
TEST_CATEGORIES = [
    # Basic arithmetic
    "add",
    "subtract",
    "multiply",
    "divide",
    "modulus",
    "power",

    # Math functions
    "sqrt",
    "length",
    "scale",

    # Boolean and comparison
    "boolean",
    "comp",

    # Variables and assignments
    "assignments",
    "vars",

    # Functions
    "functions",

    # Arrays
    "arrays",

    # Other
    "decimal",
    "abs",
    "trunc",
    "places",
    "scientific",
    "engineering",
    "exponent",
    "log",
    "arctangent",
    "sine",
    "cosine",
    "fib",
    "shift",  # Will be sampled to MAX_TESTS_PER_CATEGORY
]

# Maximum tests per category (to limit very large test suites like shift)
MAX_TESTS_PER_CATEGORY = 250

# Tests to exclude
EXCLUDED_TESTS = [
    "rand", "rand_limits", "lib2_rand",
    "globals", "is_number", "is_string", "asciify_array", "leadingzero",
    "strings", "strings2", "letters",
    "lib2_p", "lib2_r", "lib2_ceil", "lib2_log", "lib2_root",
    "lib2_gcd", "lib2_bytes", "lib2_pi", "lib2_tan", "lib2_a2",
    "lib2_r2d", "lib2_d2r", "lib2_fac", "lib2_perm", "lib2_uint",
    "print2", "bitfuncs", "void", "divmod", "modexp",
    "recursive_arrays", "line_by_line1", "line_by_line2",
    "line_loop_quit1", "line_loop_quit2",
    "misc", "misc1", "misc2", "misc3", "misc4",
    "misc5", "misc6", "misc7", "misc8",
    "pi", "errors", "bessel",
]


def read_test_file(test_path: Path) -> str:
    """Read a bc test file."""
    if not test_path.exists():
        return ""
    return test_path.read_text()


def parse_results_file(results_path: Path) -> list[str]:
    """Parse a bc results file, handling backslash line continuation."""
    if not results_path.exists():
        return []

    content = results_path.read_text()
    results = []
    current_result = ""

    for line in content.split('\n'):
        if line.endswith('\\'):
            current_result += line[:-1]
        else:
            current_result += line
            if current_result:
                results.append(current_result)
            current_result = ""

    if current_result:
        results.append(current_result)

    return results


def generate_tests():
    """Generate pytest tests from bc test files."""

    script_dir = Path(__file__).parent
    tests_src_dir = script_dir / "workspace" / "src" / "tests" / "bc"
    tests_output_dir = script_dir / "tests"

    if not tests_src_dir.exists():
        print(f"Error: Source tests directory not found: {tests_src_dir}")
        return

    # Collect all test data
    test_data = {}
    for test_name in TEST_CATEGORIES:
        if test_name in EXCLUDED_TESTS:
            continue

        test_file = tests_src_dir / f"{test_name}.txt"
        results_file = tests_src_dir / f"{test_name}_results.txt"

        if not (test_file.exists() and results_file.exists()):
            print(f"Skipping {test_name}: files not found")
            continue

        test_input = read_test_file(test_file)
        expected_outputs = parse_results_file(results_file)

        if expected_outputs:
            test_data[test_name] = {
                'input': test_input,
                'outputs': expected_outputs
            }
            print(f"Loaded {test_name}: {len(expected_outputs)} outputs")

    # Generate test file
    total_tests = sum(len(d['outputs']) for d in test_data.values())

    output = f'''"""
Integration tests for bc arbitrary precision calculator.

Total: {total_tests} test cases across {len(test_data)} categories.

Generated from gavinhoward/bc test suite.
Tests use -lq flags (load math library, quiet mode).
BC_LINE_LENGTH=0 is set to disable line wrapping.
"""

import pytest
import subprocess


# Test data: category -> (input, expected_outputs)
TEST_DATA = {{
'''

    # Add test data as Python dict
    for name, data in test_data.items():
        input_repr = repr(data['input'])
        outputs_repr = repr(data['outputs'])
        output += f'    "{name}": ({input_repr}, {outputs_repr}),\n'

    output += '''}


def run_bc(bc_runner, test_input):
    """Run bc with test input and return parsed outputs."""
    result = bc_runner.run("-lq", input_text=test_input + "\\nhalt\\n")

    # Parse outputs (handle backslash continuations)
    actual_outputs = []
    current = ""
    for line in result.stdout.split("\\n"):
        if line.endswith("\\\\"):
            current += line[:-1]
        else:
            current += line
            if current:
                actual_outputs.append(current)
            current = ""
    if current:
        actual_outputs.append(current)

    return actual_outputs


# Cache for bc outputs (run once per category)
_bc_cache = {}


def get_bc_outputs(bc_runner, category):
    """Get bc outputs for a category, caching results."""
    cache_key = (str(bc_runner.work_dir), category)
    if cache_key not in _bc_cache:
        test_input, _ = TEST_DATA[category]
        _bc_cache[cache_key] = run_bc(bc_runner, test_input)
    return _bc_cache[cache_key]


'''

    # Generate parametrized test functions for each category
    actual_test_count = 0
    for name, data in test_data.items():
        num_outputs = len(data['outputs'])

        # Sample indices if category has too many tests
        if num_outputs > MAX_TESTS_PER_CATEGORY:
            # Evenly sample across the range
            step = num_outputs // MAX_TESTS_PER_CATEGORY
            test_indices = list(range(0, num_outputs, step))[:MAX_TESTS_PER_CATEGORY]
            indices_repr = repr(test_indices)
            test_count = len(test_indices)
            sampled_note = f" (sampled {test_count} from {num_outputs})"
        else:
            indices_repr = f"range({num_outputs})"
            test_count = num_outputs
            sampled_note = ""

        actual_test_count += test_count

        output += f'''
class Test{name.title().replace("_", "")}:
    """Tests for {name} ({test_count} cases{sampled_note})."""

    @pytest.mark.parametrize("index", {indices_repr})
    def test_{name}(self, bc_runner, index):
        """Test {name} output {{index}}."""
        _, expected_outputs = TEST_DATA["{name}"]
        actual_outputs = get_bc_outputs(bc_runner, "{name}")

        assert index < len(actual_outputs), \\
            f"Missing output {{index}}, only got {{len(actual_outputs)}} outputs"
        assert actual_outputs[index] == expected_outputs[index], \\
            f"Output {{index}} mismatch:\\nExpected: {{expected_outputs[index]}}\\nActual: {{actual_outputs[index]}}"

'''

    # Write output file
    output_file = tests_output_dir / "test_bc.py"
    output_file.write_text(output)

    print(f"\nGenerated {output_file}")
    print(f"Total: {actual_test_count} test cases across {len(test_data)} categories")
    if actual_test_count < total_tests:
        print(f"  (sampled from {total_tests} total outputs, MAX_TESTS_PER_CATEGORY={MAX_TESTS_PER_CATEGORY})")


if __name__ == "__main__":
    generate_tests()
