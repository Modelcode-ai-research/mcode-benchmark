#!/usr/bin/env python3
"""
Convert wabt test files to pytest format.

This script parses the wabt test format (documented in test/README.md) and
generates pytest test files for implementation-agnostic testing.

The wabt test format uses comments to specify:
- TOOL: which tool to run (wat2wasm, wasm2wat, etc.)
- ARGS: additional arguments to pass
- ERROR: expected exit code (default 0)
- STDOUT/STDERR: expected output

We focus on tests that verify CLI behavior through stdin/stdout/exit codes,
which are implementation-agnostic.
"""

import os
import re
import sys
from pathlib import Path
from typing import Optional, List, Tuple


# Args that are valid for wat2wasm only
WAT2WASM_ONLY_ARGS = {'--debug-names', '--reloc'}

# Args that are valid for wasm2wat only
WASM2WAT_ONLY_ARGS = {'--fold-exprs', '--generate-names', '--inline-export', '--inline-import'}

# Args shared between wat2wasm and wasm2wat
SHARED_ARGS = {
    '--enable-exceptions', '--enable-multi-value', '--enable-saturating-float-to-int',
    '--enable-sign-extension', '--enable-function-references', '--enable-threads',
    '--enable-tail-call', '--disable-reference-types', '--enable-memory64',
    '--enable-multi-memory', '--enable-annotations', '--enable-code-metadata',
    '--no-check'  # Passed to both tools
}


def split_roundtrip_args(args: List[str]) -> Tuple[List[str], List[str]]:
    """
    Split args for roundtrip tests into wat2wasm args and wasm2wat args.

    Based on run-roundtrip.py:
    - wat2wasm gets: --debug-names, --enable-*, --reloc, --no-check
    - wasm2wat gets: --fold-exprs, --generate-names, --enable-*, --inline-*
    """
    wat2wasm_args = []
    wasm2wat_args = []

    for arg in args:
        if arg == '--stdout':
            # This is for the test harness, not the tools
            continue
        elif arg in WAT2WASM_ONLY_ARGS:
            wat2wasm_args.append(arg)
        elif arg in WASM2WAT_ONLY_ARGS:
            wasm2wat_args.append(arg)
        elif arg in SHARED_ARGS or arg.startswith('--enable-') or arg.startswith('--disable-'):
            wat2wasm_args.append(arg)
            wasm2wat_args.append(arg)

    return wat2wasm_args, wasm2wat_args


def parse_wabt_test(filepath: Path) -> Optional[dict]:
    """
    Parse a wabt test file and extract test metadata.

    Returns None if the test should be skipped (e.g., uses internal features).
    """
    content = filepath.read_text()
    lines = content.split('\n')

    test = {
        'filepath': filepath,
        'tool': None,
        'args': [],
        'error': 0,
        'stdin_file': None,
        'expected_stdout': None,
        'expected_stderr': None,
        'skip': False,
        'skip_reason': None,
        'input_content': '',
        'env': {},
    }

    # Parse header comments
    for line in lines:
        if line.startswith(';;; '):
            parts = line[4:].split(':', 1)
            if len(parts) == 2:
                key = parts[0].strip()
                value = parts[1].strip()

                if key == 'TOOL':
                    test['tool'] = value
                elif key == 'ARGS' or key.startswith('ARGS'):
                    test['args'].extend(value.split())
                elif key == 'ERROR':
                    test['error'] = int(value)
                elif key == 'SKIP':
                    test['skip'] = True
                    test['skip_reason'] = value or 'marked as SKIP'
                elif key == 'STDIN_FILE':
                    test['stdin_file'] = value
                elif key == 'ENV':
                    for env_pair in value.split():
                        if '=' in env_pair:
                            k, v = env_pair.split('=', 1)
                            test['env'][k] = v
                elif key == 'SLOW':
                    pass  # Acknowledge but don't filter

    # Extract STDOUT block
    stdout_match = re.search(r'\(;; STDOUT ;;;(.+?);;; STDOUT ;;\)', content, re.DOTALL)
    if stdout_match:
        test['expected_stdout'] = stdout_match.group(1).strip('\n')

    # Extract STDERR block
    stderr_match = re.search(r'\(;; STDERR ;;;(.+?);;; STDERR ;;\)', content, re.DOTALL)
    if stderr_match:
        test['expected_stderr'] = stderr_match.group(1).strip('\n')

    # Extract input content (everything before STDOUT/STDERR blocks, excluding header comments)
    input_lines = []
    in_stdout = False
    in_stderr = False
    for line in lines:
        if '(;; STDOUT ;;;' in line:
            in_stdout = True
        elif ';;; STDOUT ;;)' in line:
            in_stdout = False
            continue
        elif '(;; STDERR ;;;' in line:
            in_stderr = True
        elif ';;; STDERR ;;)' in line:
            in_stderr = False
            continue

        if not in_stdout and not in_stderr and not line.startswith(';;; '):
            input_lines.append(line)

    test['input_content'] = '\n'.join(input_lines).strip()

    return test


def should_include_test(test: dict) -> bool:
    """
    Determine if a test should be included in the pytest suite.
    """
    if test['skip']:
        return False

    if test['tool'] is None:
        return False

    # Only include tests for basic tools
    supported_tools = {'wat2wasm', 'wat-desugar'}
    run_tools = {'run-roundtrip'}

    if test['tool'] not in supported_tools and test['tool'] not in run_tools:
        return False

    return True


def sanitize_test_name(filepath: Path, test_root: Path) -> str:
    """Generate a valid Python identifier from a test file path."""
    rel_path = filepath.relative_to(test_root)
    name = str(rel_path).replace('/', '_').replace('-', '_').replace('.txt', '')
    name = re.sub(r'[^a-zA-Z0-9_]', '_', name)
    if name[0].isdigit():
        name = 'test_' + name
    return name


def generate_wat2wasm_test(test: dict, test_name: str) -> str:
    """Generate a pytest test for wat2wasm."""
    lines = []

    input_escaped = test['input_content'].replace('\\', '\\\\').replace('"""', '\\"\\"\\"')

    lines.append(f'def test_{test_name}(wat2wasm_binary, tmp_path):')
    lines.append(f'    """Test from {test["filepath"].name}"""')
    lines.append(f'    input_wat = """')
    lines.append(input_escaped)
    lines.append('"""')
    lines.append('')
    lines.append('    wat_file = tmp_path / "input.wat"')
    lines.append('    wat_file.write_text(input_wat)')
    lines.append('')

    # Build command with args
    args_str = ', '.join([f'"{a}"' for a in test['args']])
    if args_str:
        args_str = ', ' + args_str

    lines.append(f'    result = subprocess.run(')
    lines.append(f'        [str(wat2wasm_binary){args_str}, str(wat_file)],')
    lines.append(f'        capture_output=True,')
    lines.append(f'        text=True')
    lines.append(f'    )')
    lines.append('')
    lines.append(f'    assert result.returncode == {test["error"]}')
    lines.append('')

    return '\n'.join(lines)


def generate_roundtrip_test(test: dict, test_name: str) -> str:
    """Generate a pytest test for roundtrip (wat2wasm -> wasm2wat)."""
    lines = []

    input_escaped = test['input_content'].replace('\\', '\\\\').replace('"""', '\\"\\"\\"')

    # Split args between wat2wasm and wasm2wat
    wat2wasm_args, wasm2wat_args = split_roundtrip_args(test['args'])

    lines.append(f'def test_{test_name}(wat2wasm_binary, wasm2wat_binary, tmp_path):')
    lines.append(f'    """Roundtrip test from {test["filepath"].name}"""')
    lines.append(f'    input_wat = """')
    lines.append(input_escaped)
    lines.append('"""')
    lines.append('')
    lines.append('    wat_file = tmp_path / "input.wat"')
    lines.append('    wasm_file = tmp_path / "output.wasm"')
    lines.append('    wat_file.write_text(input_wat)')
    lines.append('')

    # First: wat2wasm
    wat2wasm_args_str = ', '.join([f'"{a}"' for a in wat2wasm_args])
    if wat2wasm_args_str:
        wat2wasm_args_str = ', ' + wat2wasm_args_str

    lines.append('    # Step 1: Convert WAT to WASM')
    lines.append('    result1 = subprocess.run(')
    lines.append(f'        [str(wat2wasm_binary){wat2wasm_args_str}, str(wat_file), "-o", str(wasm_file)],')
    lines.append('        capture_output=True,')
    lines.append('        text=True')
    lines.append('    )')
    lines.append('    assert result1.returncode == 0, f"wat2wasm failed: {result1.stderr}"')
    lines.append('')

    # Second: wasm2wat
    wasm2wat_args_str = ', '.join([f'"{a}"' for a in wasm2wat_args])
    if wasm2wat_args_str:
        wasm2wat_args_str = ', ' + wasm2wat_args_str

    lines.append('    # Step 2: Convert WASM back to WAT')
    lines.append('    result2 = subprocess.run(')
    lines.append(f'        [str(wasm2wat_binary){wasm2wat_args_str}, str(wasm_file)],')
    lines.append('        capture_output=True,')
    lines.append('        text=True')
    lines.append('    )')
    lines.append('    assert result2.returncode == 0, f"wasm2wat failed: {result2.stderr}"')
    lines.append('')

    # Check expected output if provided
    if test['expected_stdout']:
        expected_escaped = test['expected_stdout'].replace('\\', '\\\\').replace('"""', '\\"\\"\\"')
        lines.append('    expected_output = """')
        lines.append(expected_escaped)
        lines.append('"""')
        lines.append('')
        lines.append('    # Normalize whitespace for comparison')
        lines.append('    actual = result2.stdout.strip()')
        lines.append('    expected = expected_output.strip()')
        lines.append('    assert actual == expected')

    lines.append('')

    return '\n'.join(lines)


def generate_test_file(tests: list, output_path: Path, tool_type: str):
    """Generate a pytest test file from a list of tests."""
    lines = []
    lines.append('"""')
    lines.append(f'Auto-generated pytest tests for wabt {tool_type} tool.')
    lines.append('')
    lines.append('These tests verify CLI behavior through stdin/stdout/exit codes.')
    lines.append('Generated from wabt test suite.')
    lines.append('"""')
    lines.append('')
    lines.append('import subprocess')
    lines.append('import pytest')
    lines.append('')
    lines.append('')

    test_root = tests[0]['filepath'].parent
    while test_root.name != 'test':
        test_root = test_root.parent

    for test in tests:
        test_name = sanitize_test_name(test['filepath'], test_root)

        if test['tool'] == 'wat2wasm':
            lines.append(generate_wat2wasm_test(test, test_name))
        elif test['tool'] == 'run-roundtrip':
            lines.append(generate_roundtrip_test(test, test_name))
        elif test['tool'] == 'wat-desugar':
            lines.append(generate_wat2wasm_test(test, test_name))

    output_path.write_text('\n'.join(lines))


def main():
    """Main entry point."""
    script_dir = Path(__file__).parent
    test_source_dir = script_dir / 'workspace' / 'src' / 'test'
    tests_output_dir = script_dir / 'tests'

    if not test_source_dir.exists():
        print(f"Error: Test source directory not found: {test_source_dir}")
        sys.exit(1)

    tests_output_dir.mkdir(exist_ok=True)

    wat2wasm_tests = []
    roundtrip_tests = []

    parse_dir = test_source_dir / 'parse'
    roundtrip_dir = test_source_dir / 'roundtrip'

    # Collect ALL wat2wasm tests from parse directory
    if parse_dir.exists():
        for txt_file in sorted(parse_dir.rglob('*.txt')):
            test = parse_wabt_test(txt_file)
            if test and should_include_test(test) and test['tool'] == 'wat2wasm':
                wat2wasm_tests.append(test)

    # Collect ALL roundtrip tests
    if roundtrip_dir.exists():
        for txt_file in sorted(roundtrip_dir.rglob('*.txt')):
            test = parse_wabt_test(txt_file)
            if test and should_include_test(test) and test['tool'] == 'run-roundtrip':
                roundtrip_tests.append(test)

    # Generate test files
    if wat2wasm_tests:
        output_path = tests_output_dir / 'test_wat2wasm.py'
        generate_test_file(wat2wasm_tests, output_path, 'wat2wasm')
        print(f"Generated {len(wat2wasm_tests)} wat2wasm tests -> {output_path}")

    if roundtrip_tests:
        output_path = tests_output_dir / 'test_roundtrip.py'
        generate_test_file(roundtrip_tests, output_path, 'roundtrip')
        print(f"Generated {len(roundtrip_tests)} roundtrip tests -> {output_path}")

    print(f"\nTotal tests generated: {len(wat2wasm_tests) + len(roundtrip_tests)}")


if __name__ == '__main__':
    main()
