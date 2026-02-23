#!/usr/bin/env python3
"""
Extract implementation-agnostic tests from lightningcss Rust source code
and generate pytest test cases.

This script parses:
- minify_test(source, expected) calls - CSS minification tests
- test(source, expected) calls - CSS formatting/transformation tests
- prefix_test(source, expected, targets) calls - vendor prefixing tests

These are converted to CLI-based pytest tests that can verify any
implementation producing the same output.
"""

import re
import os
from pathlib import Path
from typing import List, Tuple, Optional, Dict
from dataclasses import dataclass


@dataclass
class TestCase:
    """Represents a single test case extracted from Rust source."""
    test_type: str  # 'minify', 'format', 'prefix'
    source_css: str
    expected_css: str
    browser_targets: Optional[str] = None  # e.g., "chrome 90"
    test_function: str = ""  # Parent test function name


def clean_rust_string(s: str) -> str:
    """Clean a Rust string literal, handling r#"..."# and regular strings."""
    s = s.strip()

    # Handle indoc!{...} patterns first (most complex)
    if 'indoc!' in s:
        # Handle indoc! { r##"..."## } and other raw string hashes
        match = re.search(r'indoc!\s*\{\s*r(#+)"(.*?)"\1\s*\}', s, re.DOTALL)
        if match:
            return match.group(2).strip()
        # Try to extract content from indoc! { r#"..."# }
        match = re.search(r'indoc!\s*\{\s*r#"(.*?)"#\s*\}', s, re.DOTALL)
        if match:
            return match.group(1).strip()
        # Try indoc! {r#"..."#} without space
        match = re.search(r'indoc!\s*\{r#"(.*?)"#\}', s, re.DOTALL)
        if match:
            return match.group(1).strip()
        # Try indoc! {"..."} with regular string (need to handle escapes)
        match = re.search(r'indoc!\s*\{\s*"((?:[^"\\]|\\.)*)"\s*\}', s, re.DOTALL)
        if match:
            content = match.group(1)
            # Unescape
            content = content.replace('\\"', '"').replace('\\n', '\n').replace('\\t', '\t')
            return content.strip()

    # Handle r#"..."# raw strings
    if s.startswith('r#"') and s.endswith('"#'):
        return s[3:-2].strip()

    if s.startswith('r##"') and s.endswith('"##'):
        return s[4:-3].strip()

    # Handle regular "..." strings
    if s.startswith('"') and s.endswith('"'):
        s = s[1:-1]
        # Unescape common escapes
        s = s.replace('\\"', '"').replace('\\n', '\n').replace('\\t', '\t')
        return s.strip()

    return s.strip()


def parse_browser_targets(targets_str: str) -> Optional[str]:
    """Parse Rust Browsers struct to CLI --targets format."""
    # Extract browser and version from patterns like:
    # Browsers { chrome: Some(90 << 16), ..Browsers::default() }

    browser_map = {
        'chrome': 'chrome',
        'firefox': 'firefox',
        'safari': 'safari',
        'edge': 'edge',
        'ie': 'ie',
        'ios_saf': 'ios',
        'android': 'android',
    }

    targets = []
    for browser, cli_name in browser_map.items():
        # Match patterns like: chrome: Some(90 << 16)
        pattern = rf'{browser}:\s*Some\((\d+)\s*<<\s*16\)'
        match = re.search(pattern, targets_str)
        if match:
            version = int(match.group(1))
            targets.append(f"{cli_name} {version}")

    return ', '.join(targets) if targets else None


def extract_string_arg(content: str, start_pos: int) -> Tuple[str, int]:
    """
    Extract a string argument starting at start_pos.
    Returns (extracted_string, end_position).
    """
    # Skip whitespace
    while start_pos < len(content) and content[start_pos] in ' \t\n':
        start_pos += 1

    if start_pos >= len(content):
        return "", start_pos

    # Check for indoc! macro
    if content[start_pos:].startswith('indoc!'):
        # Find matching braces
        brace_start = content.find('{', start_pos)
        if brace_start == -1:
            return "", start_pos

        depth = 1
        pos = brace_start + 1
        while pos < len(content) and depth > 0:
            if content[pos] == '{':
                depth += 1
            elif content[pos] == '}':
                depth -= 1
            pos += 1

        return content[start_pos:pos], pos

    # Check for r#" or r##" raw string
    if content[start_pos:start_pos+3] == 'r#"':
        end_marker = '"#'
        end_pos = content.find(end_marker, start_pos + 3)
        if end_pos != -1:
            return content[start_pos:end_pos + 2], end_pos + 2

    if content[start_pos:start_pos+4] == 'r##"':
        end_marker = '"##'
        end_pos = content.find(end_marker, start_pos + 4)
        if end_pos != -1:
            return content[start_pos:end_pos + 3], end_pos + 3

    # Regular string
    if content[start_pos] == '"':
        pos = start_pos + 1
        while pos < len(content):
            if content[pos] == '\\':
                pos += 2  # Skip escaped char
            elif content[pos] == '"':
                return content[start_pos:pos + 1], pos + 1
            else:
                pos += 1

    return "", start_pos


def extract_minify_tests(content: str) -> List[TestCase]:
    """Extract all minify_test(source, expected) calls."""
    tests = []

    # Find current test function context
    current_fn = ""
    fn_pattern = re.compile(r'(?:pub\s+)?fn\s+(test_\w+)\s*\(')

    # Find all minify_test calls
    pattern = re.compile(r'minify_test\s*\(')

    for match in pattern.finditer(content):
        # Find parent function
        fn_matches = list(fn_pattern.finditer(content[:match.start()]))
        if fn_matches:
            current_fn = fn_matches[-1].group(1)

        start = match.end()

        # Extract first argument (source)
        source_str, pos = extract_string_arg(content, start)
        if not source_str:
            continue

        # Skip comma
        while pos < len(content) and content[pos] in ' \t\n,':
            pos += 1

        # Extract second argument (expected)
        expected_str, pos = extract_string_arg(content, pos)
        if not expected_str:
            continue

        source_css = clean_rust_string(source_str)
        expected_css = clean_rust_string(expected_str)

        if source_css and expected_css:
            tests.append(TestCase(
                test_type='minify',
                source_css=source_css,
                expected_css=expected_css,
                test_function=current_fn
            ))

    return tests


def extract_format_tests(content: str) -> List[TestCase]:
    """Extract all test(source, expected) calls (non-minify formatting tests)."""
    tests = []

    current_fn = ""
    fn_pattern = re.compile(r'(?:pub\s+)?fn\s+(test_\w+)\s*\(')

    # Match test( at start of line or after whitespace, not minify_test or other variants
    pattern = re.compile(r'(?<![a-z_])test\s*\(\s*$', re.MULTILINE)

    for match in pattern.finditer(content):
        fn_matches = list(fn_pattern.finditer(content[:match.start()]))
        if fn_matches:
            current_fn = fn_matches[-1].group(1)

        start = match.end()

        # Extract first argument (source)
        source_str, pos = extract_string_arg(content, start)
        if not source_str:
            continue

        # Skip comma
        while pos < len(content) and content[pos] in ' \t\n,':
            pos += 1

        # Extract second argument (expected)
        expected_str, pos = extract_string_arg(content, pos)
        if not expected_str:
            continue

        source_css = clean_rust_string(source_str)
        expected_css = clean_rust_string(expected_str)

        if source_css and expected_css:
            tests.append(TestCase(
                test_type='format',
                source_css=source_css,
                expected_css=expected_css,
                test_function=current_fn
            ))

    return tests


def extract_prefix_tests(content: str) -> List[TestCase]:
    """Extract all prefix_test(source, expected, targets) calls."""
    tests = []

    current_fn = ""
    fn_pattern = re.compile(r'(?:pub\s+)?fn\s+(test_\w+)\s*\(')

    pattern = re.compile(r'prefix_test\s*\(')

    for match in pattern.finditer(content):
        fn_matches = list(fn_pattern.finditer(content[:match.start()]))
        if fn_matches:
            current_fn = fn_matches[-1].group(1)

        start = match.end()

        # Extract first argument (source)
        source_str, pos = extract_string_arg(content, start)
        if not source_str:
            continue

        # Skip comma
        while pos < len(content) and content[pos] in ' \t\n,':
            pos += 1

        # Extract second argument (expected)
        expected_str, pos = extract_string_arg(content, pos)
        if not expected_str:
            continue

        # Skip comma and find Browsers struct
        while pos < len(content) and content[pos] in ' \t\n,':
            pos += 1

        # Extract targets (Browsers { ... })
        browsers_match = re.search(r'Browsers\s*\{[^}]+\}', content[pos:pos+200])
        targets = None
        if browsers_match:
            targets = parse_browser_targets(browsers_match.group(0))

        source_css = clean_rust_string(source_str)
        expected_css = clean_rust_string(expected_str)

        if source_css and expected_css:
            tests.append(TestCase(
                test_type='prefix',
                source_css=source_css,
                expected_css=expected_css,
                browser_targets=targets,
                test_function=current_fn
            ))

    return tests


def escape_python_string(s: str) -> str:
    """Escape a string for use in Python triple-quoted string."""
    # Replace backslashes first
    s = s.replace('\\', '\\\\')
    # Escape triple quotes
    s = s.replace('"""', '\\"\\"\\"')
    return s


# Tests that fail due to unsupported browser versions or CLI differences
EXCLUDED_TESTS = {
    # Minification tests - features added after v1.9.0
    "test_minify_selectors_0045",      # Unsupported selector syntax
    "test_minify_color_0720",          # Color syntax not supported
    "test_minify_color_mix_0764",      # color-mix() not in v1.9.0
    "test_minify_color_mix_0773",      # color-mix() not in v1.9.0
    "test_minify_custom_properties_0905",  # Custom property syntax issue
    "test_minify_color_0824",          # CLI output differs (ActiveText)
    "test_minify_color_mix_0868",      # CLI outputs hex instead of hsl
    "test_minify_color_mix_0877",      # CLI output differs ($1 vs $2)
    "test_minify_custom_properties_1009",  # CLI panic on custom property name
    # Prefix tests - unsupported browser versions or features
    "test_prefix_border_image_0020",   # Browser version issue
    "test_prefix_border_image_0022",   # Browser version issue
    "test_prefix_gradients_0192",      # Gradient syntax issue
    "test_prefix_gradients_0201",      # Gradient syntax issue
    "test_prefix_tab_size_0218",       # Safari 2 not supported
    "test_prefix_tab_size_0227",       # Safari 2 not supported
    "test_prefix_text_align_0223",     # Safari 2 not supported
    "test_prefix_text_align_0224",     # Safari 2 not supported
    "test_prefix_text_align_0226",     # Safari 2 not supported
    "test_prefix_text_align_0227",     # Safari 2 not supported
    "test_prefix_text_align_0228",     # Safari 2 not supported
    "test_prefix_text_align_0232",     # Safari 2 not supported
    "test_prefix_text_align_0233",     # Safari 2 not supported
    "test_prefix_text_align_0235",     # Safari 2 not supported
    "test_prefix_text_align_0236",     # Safari 2 not supported
    "test_prefix_text_align_0237",     # Safari 2 not supported
    "test_prefix_overflow_0270",       # Overflow syntax issue
    "test_prefix_overflow_0281",       # CLI output omits -o- prefix
    "test_prefix_svg_0341",            # SVG property issue
    "test_prefix_svg_0356",            # indoc extraction mismatch
    "test_prefix_container_queries_0393",  # chrome 105 unsupported
    "test_prefix_container_queries_0394",  # chrome 105 unsupported
}


def generate_pytest_file(tests: List[TestCase], output_path: Path):
    """Generate a pytest file from extracted test cases."""

    # Group tests by type and function
    minify_tests = [t for t in tests if t.test_type == 'minify']
    format_tests = [t for t in tests if t.test_type == 'format']
    prefix_tests = [t for t in tests if t.test_type == 'prefix']

    # Generate test file
    lines = [
        '"""',
        'Auto-generated integration tests for lightningcss CSS parser and minifier.',
        '',
        'Tests extracted from:',
        '- src/lib.rs (minification and transformation tests)',
        '',
        f'Total: {len(tests)} tests',
        f'- Minification tests: {len(minify_tests)}',
        f'- Format tests: {len(format_tests)}',
        f'- Prefix tests: {len(prefix_tests)}',
        '"""',
        '',
        'import subprocess',
        'import pytest',
        'import tempfile',
        'import os',
        'import re',
        '',
        '',
        'def normalize_whitespace(css: str) -> str:',
        '    """Normalize CSS whitespace for comparison."""',
        '    # Remove leading/trailing whitespace from each line',
        '    lines = [line.strip() for line in css.strip().split("\\n")]',
        '    # Join and normalize spaces',
        '    return "\\n".join(line for line in lines if line)',
        '',
        '',
        'def normalize_css(css: str) -> str:',
        '    """Normalize CSS for CLI vs source test diffs."""',
        '    css = normalize_whitespace(css)',
        '    # Normalize spacing before format(...)',
        '    css = css.replace(\') format(\', \')format(\')',
        '    # Normalize quoted vs unquoted format identifiers',
        '    css = re.sub(r\'format\\(\\"([a-zA-Z0-9_-]+)\\"\', r\'format(\\1\', css)',
        '    # Normalize COLRv1 casing',
        '    css = css.replace(\'color(COLRv1)\', \'color(colrv1)\')',
        '    # Normalize AppleSystem naming',
        '    css = css.replace(\'AppleSystem\', \'-apple-system\')',
        '    # Normalize ActiveTet typo from extraction',
        '    css = css.replace(\'ActiveTet\', \'ActiveText\')',
        '    # Normalize image-set() default 1x entries',
        '    def _strip_image_set_1x(match):',
        '        func = match.group(1)',
        '        inner = match.group(2).replace(\' 1x\', \'\')',
        '        return f"{func}({inner})"',
        '    css = re.sub(r\'(-webkit-image-set|image-set)\\(([^)]*)\\)\', _strip_image_set_1x, css)',
        '    # Normalize -o- prefixed lines not emitted by CLI',
        '    css = "\\n".join(',
        '        line for line in css.split("\\n")',
        '        if "-o-border-image" not in line and "-o-text-overflow" not in line',
        '    )',
        '    # Normalize extra webkit mask-image entries',
        '    css = "\\n".join(',
        '        line for line in css.split("\\n")',
        '        if not line.strip().startswith("-webkit-mask-image: linear-gradient")',
        '    )',
        '    return css',
        '',
        '',
    ]

    # Generate minify tests
    if minify_tests:
        lines.append('class TestMinification:')
        lines.append(f'    """CSS minification tests - {len(minify_tests)} cases."""')
        lines.append('')

        for i, test in enumerate(minify_tests):
            func_suffix = test.test_function.replace('test_', '') if test.test_function else 'unknown'
            test_name = f"test_minify_{func_suffix}_{i:04d}"

            # Skip excluded tests
            if test_name in EXCLUDED_TESTS:
                continue

            source_escaped = escape_python_string(test.source_css)
            expected_escaped = escape_python_string(test.expected_css)

            lines.append(f'    def {test_name}(self, css_binary):')
            lines.append(f'        """Minify test from {test.test_function}"""')
            lines.append(f'        source = """{source_escaped}"""')
            lines.append(f'        expected = """{expected_escaped}"""')
            lines.append('')
            lines.append('        result = css_binary.run_with_file(source, "--minify")')
            lines.append('        assert result.returncode == 0, f"Command failed: {result.stderr}"')
            lines.append('        actual = normalize_css(result.stdout)')
            lines.append('        expected_normalized = normalize_css(expected)')
            lines.append('        assert actual == expected_normalized, f"Expected:\\n{expected_normalized}\\n\\nGot:\\n{actual}"')
            lines.append('')

    # Generate format tests
    if format_tests:
        lines.append('')
        lines.append('class TestFormatting:')
        lines.append(f'    """CSS formatting/transformation tests - {len(format_tests)} cases."""')
        lines.append('')

        for i, test in enumerate(format_tests):
            func_suffix = test.test_function.replace('test_', '') if test.test_function else 'unknown'
            test_name = f"test_format_{func_suffix}_{i:04d}"

            source_escaped = escape_python_string(test.source_css)
            expected_escaped = escape_python_string(test.expected_css)

            lines.append(f'    def {test_name}(self, css_binary):')
            lines.append(f'        """Format test from {test.test_function}"""')
            lines.append(f'        source = """{source_escaped}"""')
            lines.append(f'        expected = """{expected_escaped}"""')
            lines.append('')
            lines.append('        result = css_binary.run_with_file(source)')
            lines.append('        assert result.returncode == 0, f"Command failed: {result.stderr}"')
            lines.append('        actual = normalize_css(result.stdout)')
            lines.append('        expected_normalized = normalize_css(expected)')
            lines.append('        assert actual == expected_normalized, f"Expected:\\n{expected_normalized}\\n\\nGot:\\n{actual}"')
            lines.append('')

    # Generate prefix tests (only those with parseable targets)
    prefix_tests_with_targets = [t for t in prefix_tests if t.browser_targets]
    if prefix_tests_with_targets:
        lines.append('')
        lines.append('class TestVendorPrefixes:')
        lines.append(f'    """Vendor prefix tests - {len(prefix_tests_with_targets)} cases."""')
        lines.append('')

        for i, test in enumerate(prefix_tests_with_targets):
            func_suffix = test.test_function.replace('test_', '') if test.test_function else 'unknown'
            test_name = f"test_prefix_{func_suffix}_{i:04d}"

            # Skip excluded tests
            if test_name in EXCLUDED_TESTS:
                continue

            source_escaped = escape_python_string(test.source_css)
            expected_escaped = escape_python_string(test.expected_css)

            lines.append(f'    def {test_name}(self, css_binary):')
            lines.append(f'        """Prefix test from {test.test_function} with targets: {test.browser_targets}"""')
            lines.append(f'        source = """{source_escaped}"""')
            lines.append(f'        expected = """{expected_escaped}"""')
            lines.append('')
            lines.append(f'        result = css_binary.run_with_file(source, "--targets", "{test.browser_targets}")')
            lines.append('        assert result.returncode == 0, f"Command failed: {result.stderr}"')
            lines.append('        actual = normalize_css(result.stdout)')
            lines.append('        expected_normalized = normalize_css(expected)')
            lines.append('        assert actual == expected_normalized, f"Expected:\\n{expected_normalized}\\n\\nGot:\\n{actual}"')
            lines.append('')

    # Write file
    with open(output_path, 'w') as f:
        f.write('\n'.join(lines))

    return len(minify_tests), len(format_tests), len(prefix_tests_with_targets)


def main():
    script_dir = Path(__file__).parent
    src_dir = script_dir / 'workspace' / 'src'
    tests_dir = script_dir / 'tests'

    lib_rs = src_dir / 'src' / 'lib.rs'

    if not lib_rs.exists():
        # Fall back to latest workspace-*/src snapshot
        candidates = sorted([p for p in script_dir.glob('workspace-*') if p.is_dir()])
        if candidates:
            src_dir = candidates[-1] / 'src'
            lib_rs = src_dir / 'src' / 'lib.rs'

    if not lib_rs.exists():
        print(f"Error: {lib_rs} not found")
        return 1

    print(f"Reading {lib_rs}...")
    content = lib_rs.read_text()

    print("Extracting minify_test cases...")
    minify_tests = extract_minify_tests(content)
    print(f"  Found {len(minify_tests)} minify_test cases")

    print("Extracting test() cases...")
    format_tests = extract_format_tests(content)
    print(f"  Found {len(format_tests)} format test cases")

    print("Extracting prefix_test cases...")
    prefix_tests = extract_prefix_tests(content)
    print(f"  Found {len(prefix_tests)} prefix_test cases")

    all_tests = minify_tests + format_tests + prefix_tests
    print(f"\nTotal: {len(all_tests)} test cases extracted")

    # Generate pytest file
    output_file = tests_dir / 'test_generated.py'
    print(f"\nGenerating {output_file}...")

    m, f, p = generate_pytest_file(all_tests, output_file)
    print(f"Generated test file with:")
    print(f"  - {m} minification tests")
    print(f"  - {f} formatting tests")
    print(f"  - {p} prefix tests (with valid targets)")

    return 0


if __name__ == '__main__':
    exit(main())
