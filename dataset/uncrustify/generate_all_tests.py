#!/usr/bin/env python3
"""
Generate pytest test cases from uncrustify's .test files.

This script parses the uncrustify test definition files (*.test) and generates
parametrized pytest tests that compare actual output against expected output.

The tests are implementation-agnostic and only verify that formatting produces
the correct output for given input and configuration.
"""

import os
import re
import sys
from pathlib import Path
from typing import List, Tuple, Optional

# Directory structure
WORKSPACE_SRC = Path(__file__).parent / "workspace" / "src"
TESTS_DIR = WORKSPACE_SRC / "tests"
OUTPUT_DIR = Path(__file__).parent / "tests"

# Regex to parse test declarations
# Format: <test_num>[~!] <config_file> <input_file> [language]
# ~ = expected to fail (xfail)
# ! = rerun test (run twice to check stability)
RE_TEST_DECLARATION = re.compile(
    r'^(?P<num>\d+)(?P<mark>[~!]*)\s+'
    r'(?P<config>\S+)\s+(?P<input>\S+)'
    r'(?:\s+(?P<lang>\S+))?$'
)

# Languages to include in the test suite (all supported languages)
LANGUAGES_TO_INCLUDE = [
    "c",
    "cpp",
    "c-sharp",
    "java",
    "objective-c",
    "d",
    "pawn",
    "vala",
    "ecma",
]

# Tests to exclude (encoding-specific tests that aren't implementation-agnostic)
# These tests use non-UTF-8 encodings which test encoding handling, not formatting
EXCLUDED_TESTS = {
    "c:02000",      # i2c-core.c - encoding issues
    "c:02100",      # i2c-core.c - encoding issues
    "c-sharp:10070",  # utf16le.cs - UTF-16 LE encoding test
    "c-sharp:10071",  # utf16be.cs - UTF-16 BE encoding test
    "c-sharp:10072",  # utf16le_no_bom.cs - UTF-16 LE no BOM test
    "c-sharp:10073",  # utf16be_no_bom.cs - UTF-16 BE no BOM test
}


def parse_test_file(test_file: Path) -> List[Tuple[str, str, str, str, bool, bool]]:
    """
    Parse a .test file and return list of test tuples.

    Returns:
        List of (test_id, config_file, input_file, language, is_xfail, is_rerun)
    """
    tests = []
    group = test_file.stem  # e.g., "c" from "c.test"

    with open(test_file, 'r') as f:
        for line_num, line in enumerate(f, 1):
            line = line.strip()
            # Skip empty lines and comments
            if not line or line.startswith('#'):
                continue

            match = RE_TEST_DECLARATION.match(line)
            if match:
                num = match.group('num')
                mark = match.group('mark') or ''
                config = match.group('config')
                input_file = match.group('input')
                lang = match.group('lang')

                is_xfail = '~' in mark
                is_rerun = '!' in mark

                # Infer language from input path if not specified
                if lang is None:
                    lang = input_file.split('/')[0] if '/' in input_file else group

                # Build expected output path
                # Format: expected/<lang>/<num>-<filename>
                test_dir = os.path.dirname(input_file)
                test_filename = os.path.basename(input_file)
                expected_file = os.path.join(test_dir, f"{num}-{test_filename}")

                test_id = f"{group}:{num}"
                tests.append((test_id, config, input_file, expected_file, lang, is_xfail, is_rerun))

    return tests


def generate_test_class(language: str, tests: List[Tuple]) -> str:
    """Generate a pytest test class for a language."""

    # Skip xfail, rerun, and excluded tests (not implementation-agnostic)
    filtered_tests = [
        t for t in tests
        if not t[5] and not t[6] and t[0] not in EXCLUDED_TESTS
    ]

    # Create valid Python class name (replace hyphens, capitalize properly)
    class_name = "".join(word.capitalize() for word in language.replace("-", "_").split("_"))

    lines = []
    lines.append(f"class Test{class_name}Formatting:")
    lines.append(f'    """Test {language} code formatting ({len(filtered_tests)} tests)."""')
    lines.append("")

    # Generate test data
    lines.append("    TEST_DATA = [")
    for test_id, config, input_file, expected_file, lang, _, _ in filtered_tests:
        # Escape strings properly
        lines.append(f'        ("{test_id}", "{config}", "{input_file}", "{expected_file}", "{lang}"),')
    lines.append("    ]")
    lines.append("")

    # Generate parametrized test
    lines.append('    @pytest.mark.parametrize("test_id,config,input_file,expected_file,lang", TEST_DATA)')
    lines.append("    def test_formatting(self, uncrustify_runner, test_id, config, input_file, expected_file, lang):")
    lines.append('        """Test that formatting produces expected output."""')
    lines.append("        result = uncrustify_runner.format_file(input_file, config, lang)")
    lines.append("")
    lines.append("        # Check execution succeeded")
    lines.append(f'        assert result.returncode == 0, f"Formatting failed for {{test_id}}: {{result.stderr}}"')
    lines.append("")
    lines.append("        # Load expected output")
    lines.append("        expected_path = uncrustify_runner.expected_dir / expected_file")
    lines.append('        with open(expected_path, "r") as f:')
    lines.append("            expected_output = f.read()")
    lines.append("")
    lines.append("        # Compare outputs")
    lines.append(f'        assert result.stdout == expected_output, f"Output mismatch for {{test_id}}"')
    lines.append("")

    return "\n".join(lines)


def main():
    """Generate test files."""

    # Collect all tests by language
    all_tests = {}
    test_files = list(TESTS_DIR.glob("*.test"))

    print(f"Found {len(test_files)} test definition files")

    for test_file in test_files:
        lang = test_file.stem
        if lang in LANGUAGES_TO_INCLUDE:
            tests = parse_test_file(test_file)
            all_tests[lang] = tests
            print(f"  {lang}: {len(tests)} tests")

    # Generate the main test file
    output_lines = []
    output_lines.append('"""')
    output_lines.append("Integration tests for uncrustify code formatter.")
    output_lines.append("")
    output_lines.append("Generated from uncrustify test suite.")
    output_lines.append("Tests verify that formatting produces expected output for various configurations.")
    output_lines.append('"""')
    output_lines.append("")
    output_lines.append("import pytest")
    output_lines.append("")
    output_lines.append("")

    total_tests = 0
    for lang in LANGUAGES_TO_INCLUDE:
        if lang in all_tests:
            tests = all_tests[lang]
            filtered = [
                t for t in tests
                if not t[5] and not t[6] and t[0] not in EXCLUDED_TESTS
            ]
            total_tests += len(filtered)
            output_lines.append(generate_test_class(lang, tests))
            output_lines.append("")

    # Write the test file
    output_file = OUTPUT_DIR / "test_uncrustify.py"
    with open(output_file, 'w') as f:
        f.write("\n".join(output_lines))

    print(f"\nGenerated {output_file}")
    print(f"Total tests: {total_tests}")


if __name__ == "__main__":
    main()
