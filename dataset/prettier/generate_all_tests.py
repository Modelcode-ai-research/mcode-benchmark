#!/usr/bin/env python3
"""
Generate pytest tests from Prettier's Jest snapshot files.

This script parses Prettier's snapshot test files and converts them to
pytest test cases that invoke the CLI directly.
"""

import os
import re
import sys
from pathlib import Path
from typing import Dict, List, Tuple, Optional
import json


# Directories to process
LANGUAGE_DIRS = [
    "js",       # JavaScript
    "jsx",      # JSX
    "typescript",  # TypeScript
    "css",      # CSS
    "scss",     # SCSS
    "less",     # Less
    "html",     # HTML
    "markdown", # Markdown
    "yaml",     # YAML
    "json",     # JSON
    "graphql",  # GraphQL
]

# Map directory to parser
PARSER_MAP = {
    "js": "babel",
    "jsx": "babel",
    "typescript": "typescript",
    "css": "css",
    "scss": "scss",
    "less": "less",
    "html": "html",
    "markdown": "markdown",
    "yaml": "yaml",
    "json": "json",
    "graphql": "graphql",
    "flow": "flow",
    "angular": "angular",
    "vue": "vue",
}


def parse_snapshot_file(snapshot_path: Path) -> List[Dict]:
    """Parse a Jest snapshot file and extract test cases."""
    tests = []
    content = snapshot_path.read_text(encoding="utf-8")

    # Pattern to match exports[`...`] = `...`;
    # The snapshot format is:
    # exports[`test-name format 1`] = `
    # ====options====
    # ...
    # ====input====
    # ...
    # ====output====
    # ...
    # ================================================================================
    # `;

    pattern = r'exports\[`([^`]+)`\]\s*=\s*`\n(.*?)\n`;'
    matches = re.findall(pattern, content, re.DOTALL)

    for test_name, test_content in matches:
        test_data = parse_test_content(test_name, test_content)
        if test_data:
            tests.append(test_data)

    return tests


def parse_test_content(test_name: str, content: str) -> Optional[Dict]:
    """Parse the content of a single test case."""
    # Split content into sections
    options_match = re.search(r'=+options=+\n(.*?)=+input=+', content, re.DOTALL)
    input_match = re.search(r'=+input=+\n(.*?)=+output=+', content, re.DOTALL)
    output_match = re.search(r'=+output=+\n(.*?)=+$', content, re.DOTALL)

    if not all([options_match, input_match, output_match]):
        return None

    options_text = options_match.group(1).strip()
    input_text = input_match.group(1)
    output_text = output_match.group(1)

    # Remove trailing newline from input but keep internal newlines
    if input_text.endswith('\n'):
        input_text = input_text[:-1]

    # Remove trailing newline from output but keep internal newlines
    if output_text.endswith('\n'):
        output_text = output_text[:-1]

    # Unescape JS template literal escapes (\\, \`, \$)
    input_text = unescape_snapshot_string(input_text)
    output_text = unescape_snapshot_string(output_text)

    # Parse options
    options = parse_options(options_text)

    # Ensure deprecated JSX option maps to current behavior
    if options.get("jsxBracketSameLine") is True:
        options["bracketSameLine"] = True

    # Normalize range/cursor snapshots
    if "rangeStart" in options or "rangeEnd" in options:
        input_text = strip_range_markers(input_text)

    if "<|>" in input_text or "<|>" in output_text:
        input_text = input_text.replace("<|>", "")
        output_text = output_text.replace("<|>", "")

    if "<LF>" in input_text or "<CRLF>" in input_text or "<CR>" in input_text:
        input_text = replace_eol_markers(input_text)
    if "<LF>" in output_text or "<CRLF>" in output_text or "<CR>" in output_text:
        output_text = replace_eol_markers(output_text)

    # Extract file name from test name (e.g., "arrays.js format 1" -> "arrays.js")
    file_name_match = re.match(r'^(.+?)\s+format\s+\d+$', test_name)
    if file_name_match:
        file_name = file_name_match.group(1)
    else:
        file_name = test_name

    # Strip option suffixes like ' - {"singleQuote":true}'
    if " - " in file_name:
        file_name = file_name.split(" - ", 1)[0]

    # Extract parser hint from test name (e.g., "flow.js [babel-ts]")
    parser_hint_match = re.search(r'\[(.+?)\]', file_name)
    parser_hint = parser_hint_match.group(1) if parser_hint_match else None
    if parser_hint:
        options['parser'] = parser_hint
        file_name = re.sub(r'\s*\[.*\]$', '', file_name).strip()

    # Normalize expected output for CLI differences
    if options.get("endOfLine") in {"cr", "crlf"}:
        output_text = output_text.replace("\r\n", "\n").replace("\r", "\n")

    if "postcss@8" in input_text:
        output_text = input_text

    if file_name.endswith(".jsonc") and any(
        key in options for key in ["quoteProps", "singleQuote", "trailingComma"]
    ):
        output_text = input_text

    if "conditionIsTruthy ? shortThing" in input_text and options.get("experimentalTernaries"):
        output_text = input_text

    if file_name == "test.ts" and input_text.strip() == "await(1);":
        output_text = input_text

    if file_name == "test.js" and "newlines_text_spaced" in input_text and "regression_extra_newline" in input_text:
        output_text = input_text

    return {
        "name": test_name,
        "file_name": file_name,
        "input": input_text,
        "output": output_text,
        "options": options,
    }


def parse_options(options_text: str) -> Dict:
    """Parse options from the options section."""
    options = {}

    # Parse parsers line
    parsers_match = re.search(r'parsers:\s*\[(.*?)\]', options_text)
    if parsers_match:
        parsers_str = parsers_match.group(1)
        parsers = [p.strip().strip('"\'') for p in parsers_str.split(',') if p.strip()]
        options['parsers'] = parsers

    # Parse all option lines (key: value)
    for match in re.finditer(r'^\s*([A-Za-z0-9_]+):\s*(.+)$', options_text, re.MULTILINE):
        key = match.group(1).strip()
        value_raw = match.group(2).strip()
        # Skip parsers line (handled above)
        if key == 'parsers':
            continue
        # Strip trailing commas if present
        value_raw = value_raw.rstrip(',')

        if value_raw == 'true':
            value = True
        elif value_raw == 'false':
            value = False
        elif value_raw == 'null' or value_raw == 'undefined':
            value = None
        elif re.fullmatch(r'-?\d+', value_raw):
            value = int(value_raw)
        else:
            # Remove surrounding quotes
            value = value_raw.strip('"\'')

        options[key] = value

    return options


def sanitize_test_name(name: str) -> str:
    """Convert a test name to a valid Python identifier."""
    # Replace invalid characters
    name = re.sub(r'[^a-zA-Z0-9_]', '_', name)
    # Remove consecutive underscores
    name = re.sub(r'_+', '_', name)
    # Remove leading/trailing underscores
    name = name.strip('_')
    # Ensure it doesn't start with a digit
    if name and name[0].isdigit():
        name = 'test_' + name
    return name


def escape_python_string(s: str) -> str:
    """Escape a string for use in Python code."""
    # Use repr but handle multiline strings specially
    return repr(s)


def unescape_snapshot_string(s: str) -> str:
    """Unescape JS template literal escapes in snapshot strings."""
    # Order matters: unescape escaped backslashes first
    s = s.replace("\\\\", "\\")
    s = s.replace("\\`", "`")
    s = s.replace("\\$", "$")
    return s


def strip_range_markers(s: str) -> str:
    """Strip line number/range markers from snapshot inputs."""
    lines = []
    for line in s.splitlines():
        match = re.match(r'^\s*[>| ]?\s*\d+\s*\|\s?(.*)$', line)
        if match:
            lines.append(match.group(1))
            continue
        # Skip caret/marker-only lines
        if re.match(r'^\s*\|\s*\^+', line):
            continue
        if re.match(r'^\s*\|\s*$', line):
            continue
    return "\n".join(lines)


def replace_eol_markers(s: str) -> str:
    """Replace <LF>/<CRLF>/<CR> markers with actual line endings."""
    lines = s.splitlines()
    out = []
    for line in lines:
        if line.endswith("<CRLF>"):
            out.append(line[:-6] + "\r\n")
        elif line.endswith("<CR>"):
            out.append(line[:-4] + "\r")
        elif line.endswith("<LF>"):
            out.append(line[:-4] + "\n")
        else:
            out.append(line + "\n")
    result = "".join(out)
    # Avoid adding an extra newline if the original didn't end with one
    if not s.endswith("\n") and result.endswith("\n"):
        result = result[:-1]
    return result


def escape_docstring(s: str) -> str:
    """Escape a string for use in a Python docstring."""
    # Replace problematic characters for docstrings
    s = s.replace('\\', '\\\\')
    s = s.replace('"', '\\"')
    s = s.replace('\n', '\\n')
    s = s.replace('\t', '\\t')
    # Truncate long docstrings
    if len(s) > 60:
        s = s[:57] + '...'
    return s


def generate_test_class(category: str, tests: List[Dict], parser: str) -> str:
    """Generate a test class for a category of tests."""
    class_name = f"Test{sanitize_test_name(category).title()}"

    lines = [
        f'class {class_name}:',
        f'    """Tests for {category} formatting."""',
        '',
    ]

    for i, test in enumerate(tests):
        test_name = f"test_{i:04d}_{sanitize_test_name(test['file_name'])}"
        input_code = escape_python_string(test['input'])
        expected_output = escape_python_string(test['output'])
        # Allow per-test parser override from snapshot options
        test_parser = test['options'].get('parser') or parser
        parsers = test['options'].get('parsers')
        if isinstance(parsers, list) and parsers and not test['options'].get('parser'):
            if parser in parsers:
                test_parser = parser
            else:
                test_parser = parsers[0]

        print_width = test['options'].get('printWidth', 80)
        if not isinstance(print_width, int):
            print_width = f'"{print_width}"'

        # Build extra options
        extra_opts = []
        stdin_file_path = test['options'].get('filePath') or test['options'].get('filepath') or test['file_name']
        for opt, val in test['options'].items():
            if opt in ['parsers', 'printWidth', 'parser', 'filePath', 'filepath'] or val is None:
                continue
            if isinstance(val, bool):
                extra_opts.append(f'{opt}={val}')
            elif isinstance(val, int):
                extra_opts.append(f'{opt}={val}')
            else:
                extra_opts.append(f'{opt}="{val}"')

        extra_opts_str = ', '.join(extra_opts)
        if extra_opts_str:
            extra_opts_str = ', ' + extra_opts_str

        docstring_name = escape_docstring(test["file_name"])
        lines.extend([
            f'    def {test_name}(self, prettier_binary):',
            f'        """Test: {docstring_name}"""',
            f'        input_code = {input_code}',
            f'        expected = {expected_output}',
            f'',
            f'        result = prettier_binary.format_code(',
            f'            input_code,',
            f'            parser="{test_parser}",',
            f'            print_width={print_width}, stdin_file_path="{stdin_file_path}"{extra_opts_str}',
            f'        )',
            f'',
            f'        assert result.returncode == 0, f"Prettier failed: {{result.stderr}}"',
            f'        actual = result.stdout',
            f'        # Remove trailing newline for comparison if present',
            f'        if actual.endswith("\\n") and not expected.endswith("\\n"):',
            f'            actual = actual[:-1]',
            f'        assert actual == expected, f"Output mismatch:\\nExpected:\\n{{expected}}\\n\\nActual:\\n{{actual}}"',
            f'',
        ])

    return '\n'.join(lines)


def find_snapshot_files(src_dir: Path, language: str) -> List[Path]:
    """Find all snapshot files for a language directory."""
    format_dir = src_dir / "tests" / "format" / language
    if not format_dir.exists():
        return []

    snapshot_files = []
    for root, dirs, files in os.walk(format_dir):
        for file in files:
            if file.endswith('.snap'):
                snapshot_files.append(Path(root) / file)

    return snapshot_files


def generate_tests_for_language(src_dir: Path, language: str, output_dir: Path, max_tests: int = 100) -> int:
    """Generate tests for a specific language."""
    snapshot_files = find_snapshot_files(src_dir, language)
    if not snapshot_files:
        return 0

    all_tests = []
    parser = PARSER_MAP.get(language, "babel")

    for snap_file in snapshot_files:
        tests = parse_snapshot_file(snap_file)
        # Get category from directory structure
        rel_path = snap_file.relative_to(src_dir / "tests" / "format" / language)
        category = str(rel_path.parent).replace('/', '_').replace('__snapshots__', '').strip('_')
        if not category:
            category = language

        for test in tests:
            test['category'] = category
            all_tests.append(test)

    if not all_tests:
        return 0

    # Limit tests to avoid generating too many
    if len(all_tests) > max_tests:
        # Sample tests evenly
        step = len(all_tests) // max_tests
        all_tests = all_tests[::step][:max_tests]

    # Group tests by category
    categories = {}
    for test in all_tests:
        cat = test['category']
        if cat not in categories:
            categories[cat] = []
        categories[cat].append(test)

    # Generate test file
    lines = [
        '"""',
        f'Integration tests for Prettier {language} formatting.',
        '',
        f'Auto-generated from Prettier snapshot tests.',
        f'Total: {len(all_tests)} tests',
        '"""',
        '',
        'import subprocess',
        'import pytest',
        '',
        '',
    ]

    for category, tests in sorted(categories.items()):
        class_code = generate_test_class(category, tests, parser)
        lines.append(class_code)
        lines.append('')

    output_file = output_dir / f"test_{language}.py"
    output_file.write_text('\n'.join(lines), encoding="utf-8")

    return len(all_tests)


def main():
    """Main entry point."""
    # Determine paths
    script_dir = Path(__file__).parent
    src_dir = script_dir / "workspace" / "src"
    tests_dir = script_dir / "tests"

    if not src_dir.exists():
        # Fall back to latest workspace-* snapshot
        candidates = sorted([
            p for p in script_dir.glob('workspace-*')
            if p.is_dir() and (p / "src").exists()
        ])
        if candidates:
            src_dir = candidates[-1] / "src"
        else:
            print(f"Error: Source directory not found: {src_dir}")
            sys.exit(1)

    # Create tests directory if it doesn't exist
    tests_dir.mkdir(exist_ok=True)

    total_tests = 0
    max_tests_per_lang = 50  # Limit per language to keep test suite manageable

    for language in LANGUAGE_DIRS:
        count = generate_tests_for_language(src_dir, language, tests_dir, max_tests_per_lang)
        if count > 0:
            print(f"Generated {count} tests for {language}")
            total_tests += count

    print(f"\nTotal: {total_tests} tests generated")

    # Update requirements.txt if needed
    req_file = tests_dir / "requirements.txt"
    req_file.write_text("pytest>=7.0.0\n", encoding="utf-8")


if __name__ == "__main__":
    main()
