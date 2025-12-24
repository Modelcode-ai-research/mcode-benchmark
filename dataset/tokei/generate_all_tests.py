#!/usr/bin/env python3
"""
Parse tokei test data files and convert to pytest format.

Each test data file has expected counts in the first line as a comment:
- C-style: // 50 lines 33 code 8 comments 9 blanks
- Python-style: # 15 lines, 10 code, 2 comments, 3 blanks
- Other patterns supported

The tests verify that both tokei (Rust) and scc (Go) produce the same counts
for each test file.
"""

import os
import re
import sys
from pathlib import Path
from typing import Dict, List, Optional, Tuple


def parse_expected_counts(filepath: Path) -> Optional[Dict[str, int]]:
    """
    Parse the expected counts from the first line of a test file.

    Returns dict with keys: lines, code, comments, blanks
    Returns None if cannot parse.
    """
    try:
        with open(filepath, 'r', encoding='utf-8', errors='replace') as f:
            first_line = f.readline().strip()
    except Exception as e:
        print(f"Warning: Could not read {filepath}: {e}")
        return None

    # Pattern: X lines Y code Z comments W blanks
    # The pattern may have commas or not, and may have different separators
    patterns = [
        # Standard format: "50 lines 33 code 8 comments 9 blanks"
        r'(\d+)\s+lines?\s+(\d+)\s+code\s+(\d+)\s+comments?\s+(\d+)\s+blanks?',
        # With commas: "15 lines, 10 code, 2 comments, 3 blanks"
        r'(\d+)\s+lines?,?\s+(\d+)\s+code,?\s+(\d+)\s+comments?,?\s+(\d+)\s+blanks?',
    ]

    for pattern in patterns:
        match = re.search(pattern, first_line, re.IGNORECASE)
        if match:
            return {
                'lines': int(match.group(1)),
                'code': int(match.group(2)),
                'comments': int(match.group(3)),
                'blanks': int(match.group(4))
            }

    return None


def get_language_from_file(filepath: Path) -> str:
    """Infer the language name from file extension for test grouping."""
    ext = filepath.suffix.lower()
    name = filepath.stem.lower()

    # Map common extensions to language categories
    ext_to_category = {
        '.c': 'c_family',
        '.h': 'c_family',
        '.cpp': 'c_family',
        '.hpp': 'c_family',
        '.cc': 'c_family',
        '.cxx': 'c_family',
        '.go': 'go',
        '.rs': 'rust',
        '.py': 'python',
        '.rb': 'ruby',
        '.js': 'javascript',
        '.ts': 'typescript',
        '.java': 'java',
        '.cs': 'csharp',
        '.swift': 'swift',
        '.kt': 'kotlin',
        '.scala': 'scala',
        '.php': 'php',
        '.pl': 'perl',
        '.sh': 'shell',
        '.bash': 'shell',
        '.zsh': 'shell',
        '.lua': 'lua',
        '.r': 'r',
        '.sql': 'sql',
        '.html': 'markup',
        '.xml': 'markup',
        '.json': 'data',
        '.yaml': 'data',
        '.yml': 'data',
        '.toml': 'data',
        '.md': 'markdown',
    }

    return ext_to_category.get(ext, 'other')


def sanitize_test_name(name: str) -> str:
    """Convert filename to valid Python test function name."""
    # Remove extension
    name = Path(name).stem
    # Replace non-alphanumeric chars with underscore
    name = re.sub(r'[^a-zA-Z0-9]', '_', name)
    # Ensure it starts with a letter
    if name and name[0].isdigit():
        name = 'test_' + name
    # Remove consecutive underscores
    name = re.sub(r'_+', '_', name)
    # Remove trailing underscores
    name = name.strip('_')
    return name.lower()


def generate_pytest_file(test_files: List[Tuple[Path, Dict[str, int]]], output_file: str):
    """Generate pytest file from test data files."""

    # Group by category
    by_category = {}
    for filepath, expected in test_files:
        category = get_language_from_file(filepath)
        if category not in by_category:
            by_category[category] = []
        by_category[category].append((filepath, expected))

    with open(output_file, 'w') as f:
        f.write('"""\n')
        f.write('Integration tests for tokei/scc code statistics CLI.\n')
        f.write('\n')
        f.write(f'Total: {len(test_files)} tests\n')
        f.write('Tests verify that the CLI correctly counts lines, code, comments, and blanks.\n')
        f.write('\n')
        f.write('Each test file has expected counts embedded in its first line.\n')
        f.write('The tests run the CLI with JSON output and compare counts.\n')
        f.write('"""\n\n')
        f.write('import subprocess\n')
        f.write('import pytest\n')
        f.write('import json\n')
        f.write('import re\n')
        f.write('from pathlib import Path\n\n')

        # Add helper function to parse CLI output
        f.write('''
def parse_cli_output(stdout: str, is_tokei: bool) -> dict:
    """
    Parse JSON output from tokei or scc.

    tokei format: {"Language": {...}, "Total": {"blanks": N, "code": N, "comments": N, ...}}
    scc format: [{"Name": "Language", "Lines": N, "Code": N, "Comment": N, "Blank": N, ...}]

    Returns dict with: lines, code, comments, blanks
    """
    try:
        data = json.loads(stdout)
    except json.JSONDecodeError:
        return None

    if is_tokei:
        # tokei format: dict with "Total" key containing aggregate stats
        if isinstance(data, dict) and 'Total' in data:
            stats = data['Total']
            code = stats.get('code', 0)
            comments = stats.get('comments', 0)
            blanks = stats.get('blanks', 0)
            # tokei doesn't report total lines directly, calculate it
            return {
                'lines': code + comments + blanks,
                'code': code,
                'comments': comments,
                'blanks': blanks
            }
    else:
        # scc format: list of languages
        if isinstance(data, list):
            total = {'lines': 0, 'code': 0, 'comments': 0, 'blanks': 0}
            for lang in data:
                if isinstance(lang, dict):
                    total['lines'] += lang.get('Lines', 0)
                    total['code'] += lang.get('Code', 0)
                    total['comments'] += lang.get('Comment', 0)
                    total['blanks'] += lang.get('Blank', 0)
            return total

    return None


def detect_cli_type(run_cmd: str) -> bool:
    """Detect if we're running tokei (True) or scc (False)."""
    return 'tokei' in run_cmd.lower()


''')

        # Generate test classes by category
        for category, tests in sorted(by_category.items()):
            class_name = ''.join(word.capitalize() for word in category.split('_'))
            f.write(f'class Test{class_name}:\n')
            f.write(f'    """{category.replace("_", " ").title()} language tests - {len(tests)} cases."""\n\n')

            for filepath, expected in tests:
                test_name = sanitize_test_name(filepath.name)
                func_name = f"test_{test_name}"

                # Relative path from tests/ directory
                rel_path = filepath.name

                f.write(f'    def {func_name}(self, tokei_binary, test_data_dir):\n')
                f.write(f'        """Test counting {filepath.name}: {expected["lines"]} lines, {expected["code"]} code, {expected["comments"]} comments, {expected["blanks"]} blanks"""\n')
                f.write(f'        test_file = test_data_dir / "{rel_path}"\n')
                f.write(f'        expected = {expected}\n')
                f.write(f'        \n')
                f.write(f'        # Determine CLI type and output format\n')
                f.write(f'        is_tokei = detect_cli_type(str(tokei_binary))\n')
                f.write(f'        \n')
                f.write(f'        if is_tokei:\n')
                f.write(f'            # tokei uses --output json\n')
                f.write(f'            result = tokei_binary.run("--output", "json", str(test_file), capture_output=True, text=True)\n')
                f.write(f'        else:\n')
                f.write(f'            # scc uses -f json\n')
                f.write(f'            result = tokei_binary.run("-f", "json", str(test_file), capture_output=True, text=True)\n')
                f.write(f'        \n')
                f.write(f'        assert result.returncode == 0, f"CLI failed: {{result.stderr}}"\n')
                f.write(f'        \n')
                f.write(f'        actual = parse_cli_output(result.stdout, is_tokei)\n')
                f.write(f'        assert actual is not None, f"Failed to parse output: {{result.stdout[:200]}}"\n')
                f.write(f'        \n')
                f.write(f'        assert actual["lines"] == expected["lines"], f\'Lines: expected {{expected["lines"]}}, got {{actual["lines"]}}\'\n')
                f.write(f'        assert actual["code"] == expected["code"], f\'Code: expected {{expected["code"]}}, got {{actual["code"]}}\'\n')
                f.write(f'        assert actual["comments"] == expected["comments"], f\'Comments: expected {{expected["comments"]}}, got {{actual["comments"]}}\'\n')
                f.write(f'        assert actual["blanks"] == expected["blanks"], f\'Blanks: expected {{expected["blanks"]}}, got {{actual["blanks"]}}\'\n\n')

    print(f"Generated pytest file: {output_file}")
    print(f"Total tests: {len(test_files)}")
    print(f"\nBreakdown by category:")
    for cat, tests in sorted(by_category.items()):
        print(f"  {cat}: {len(tests)}")


def main():
    test_data_dir = Path("tests/data")
    output_file = "tests/test_tokei.py"

    if not test_data_dir.exists():
        print(f"Error: {test_data_dir} not found")
        print(f"Current directory: {Path.cwd()}")
        return 1

    print("Scanning test data files...")
    test_files = []
    skipped = []

    for filepath in sorted(test_data_dir.iterdir()):
        if filepath.is_file():
            expected = parse_expected_counts(filepath)
            if expected:
                test_files.append((filepath, expected))
            else:
                skipped.append(filepath.name)

    print(f"Found {len(test_files)} valid test files")
    if skipped:
        print(f"Skipped {len(skipped)} files (could not parse expected counts):")
        for name in skipped[:10]:
            print(f"  - {name}")
        if len(skipped) > 10:
            print(f"  ... and {len(skipped) - 10} more")

    print("\nGenerating pytest file...")
    generate_pytest_file(test_files, output_file)
    print("\nDone!")
    print(f"\nTo test source: pytest {output_file} --work-dir=workspace/src --run-cmd='./target/release/tokei' -v")
    print(f"To test destination: pytest {output_file} --work-dir=workspace/dst --run-cmd='./scc' -v")

    return 0


if __name__ == '__main__':
    sys.exit(main())
