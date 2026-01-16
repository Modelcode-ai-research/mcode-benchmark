"""
Integration tests for tokei/scc code statistics CLI.

Total: 196 tests
Tests verify that the CLI correctly counts lines, code, comments, and blanks.

Each test file has expected counts embedded in its first line.
The tests run the CLI with JSON output and compare counts.
"""

import subprocess
import pytest
import json
import re
from pathlib import Path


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


class TestCFamily:
    """C Family language tests - 3 cases."""

    def test_c(self, tokei_binary, test_data_dir):
        """Test counting c.c: 50 lines, 33 code, 8 comments, 9 blanks"""
        test_file = test_data_dir / "c.c"
        expected = {'lines': 50, 'code': 33, 'comments': 8, 'blanks': 9}
        
        # Determine CLI type and output format
        is_tokei = detect_cli_type(str(tokei_binary))
        
        if is_tokei:
            # tokei uses --output json
            result = tokei_binary.run("--output", "json", str(test_file), capture_output=True, text=True)
        else:
            # scc uses -f json
            result = tokei_binary.run("-f", "json", str(test_file), capture_output=True, text=True)
        
        assert result.returncode == 0, f"CLI failed: {result.stderr}"
        
        actual = parse_cli_output(result.stdout, is_tokei)
        assert actual is not None, f"Failed to parse output: {result.stdout[:200]}"
        
        assert actual["lines"] == expected["lines"], f'Lines: expected {expected["lines"]}, got {actual["lines"]}'
        assert actual["code"] == expected["code"], f'Code: expected {expected["code"]}, got {actual["code"]}'
        assert actual["comments"] == expected["comments"], f'Comments: expected {expected["comments"]}, got {actual["comments"]}'
        assert actual["blanks"] == expected["blanks"], f'Blanks: expected {expected["blanks"]}, got {actual["blanks"]}'

    def test_cpp(self, tokei_binary, test_data_dir):
        """Test counting cpp.cpp: 46 lines, 37 code, 3 comments, 6 blanks"""
        test_file = test_data_dir / "cpp.cpp"
        expected = {'lines': 46, 'code': 37, 'comments': 3, 'blanks': 6}
        
        # Determine CLI type and output format
        is_tokei = detect_cli_type(str(tokei_binary))
        
        if is_tokei:
            # tokei uses --output json
            result = tokei_binary.run("--output", "json", str(test_file), capture_output=True, text=True)
        else:
            # scc uses -f json
            result = tokei_binary.run("-f", "json", str(test_file), capture_output=True, text=True)
        
        assert result.returncode == 0, f"CLI failed: {result.stderr}"
        
        actual = parse_cli_output(result.stdout, is_tokei)
        assert actual is not None, f"Failed to parse output: {result.stdout[:200]}"
        
        assert actual["lines"] == expected["lines"], f'Lines: expected {expected["lines"]}, got {actual["lines"]}'
        assert actual["code"] == expected["code"], f'Code: expected {expected["code"]}, got {actual["code"]}'
        assert actual["comments"] == expected["comments"], f'Comments: expected {expected["comments"]}, got {actual["comments"]}'
        assert actual["blanks"] == expected["blanks"], f'Blanks: expected {expected["blanks"]}, got {actual["blanks"]}'

    def test_hpp(self, tokei_binary, test_data_dir):
        """Test counting hpp.hpp: 21 lines, 11 code, 5 comments, 5 blanks"""
        test_file = test_data_dir / "hpp.hpp"
        expected = {'lines': 21, 'code': 11, 'comments': 5, 'blanks': 5}
        
        # Determine CLI type and output format
        is_tokei = detect_cli_type(str(tokei_binary))
        
        if is_tokei:
            # tokei uses --output json
            result = tokei_binary.run("--output", "json", str(test_file), capture_output=True, text=True)
        else:
            # scc uses -f json
            result = tokei_binary.run("-f", "json", str(test_file), capture_output=True, text=True)
        
        assert result.returncode == 0, f"CLI failed: {result.stderr}"
        
        actual = parse_cli_output(result.stdout, is_tokei)
        assert actual is not None, f"Failed to parse output: {result.stdout[:200]}"
        
        assert actual["lines"] == expected["lines"], f'Lines: expected {expected["lines"]}, got {actual["lines"]}'
        assert actual["code"] == expected["code"], f'Code: expected {expected["code"]}, got {actual["code"]}'
        assert actual["comments"] == expected["comments"], f'Comments: expected {expected["comments"]}, got {actual["comments"]}'
        assert actual["blanks"] == expected["blanks"], f'Blanks: expected {expected["blanks"]}, got {actual["blanks"]}'

class TestCsharp:
    """Csharp language tests - 1 cases."""

    def test_csharp(self, tokei_binary, test_data_dir):
        """Test counting csharp.cs: 26 lines, 14 code, 9 comments, 3 blanks"""
        test_file = test_data_dir / "csharp.cs"
        expected = {'lines': 26, 'code': 14, 'comments': 9, 'blanks': 3}
        
        # Determine CLI type and output format
        is_tokei = detect_cli_type(str(tokei_binary))
        
        if is_tokei:
            # tokei uses --output json
            result = tokei_binary.run("--output", "json", str(test_file), capture_output=True, text=True)
        else:
            # scc uses -f json
            result = tokei_binary.run("-f", "json", str(test_file), capture_output=True, text=True)
        
        assert result.returncode == 0, f"CLI failed: {result.stderr}"
        
        actual = parse_cli_output(result.stdout, is_tokei)
        assert actual is not None, f"Failed to parse output: {result.stdout[:200]}"
        
        assert actual["lines"] == expected["lines"], f'Lines: expected {expected["lines"]}, got {actual["lines"]}'
        assert actual["code"] == expected["code"], f'Code: expected {expected["code"]}, got {actual["code"]}'
        assert actual["comments"] == expected["comments"], f'Comments: expected {expected["comments"]}, got {actual["comments"]}'
        assert actual["blanks"] == expected["blanks"], f'Blanks: expected {expected["blanks"]}, got {actual["blanks"]}'

class TestData:
    """Data language tests - 1 cases."""

    def test_yaml(self, tokei_binary, test_data_dir):
        """Test counting yaml.yaml: 34 lines, 29 code, 3 comments, 2 blanks"""
        test_file = test_data_dir / "yaml.yaml"
        expected = {'lines': 34, 'code': 29, 'comments': 3, 'blanks': 2}
        
        # Determine CLI type and output format
        is_tokei = detect_cli_type(str(tokei_binary))
        
        if is_tokei:
            # tokei uses --output json
            result = tokei_binary.run("--output", "json", str(test_file), capture_output=True, text=True)
        else:
            # scc uses -f json
            result = tokei_binary.run("-f", "json", str(test_file), capture_output=True, text=True)
        
        assert result.returncode == 0, f"CLI failed: {result.stderr}"
        
        actual = parse_cli_output(result.stdout, is_tokei)
        assert actual is not None, f"Failed to parse output: {result.stdout[:200]}"
        
        assert actual["lines"] == expected["lines"], f'Lines: expected {expected["lines"]}, got {actual["lines"]}'
        assert actual["code"] == expected["code"], f'Code: expected {expected["code"]}, got {actual["code"]}'
        assert actual["comments"] == expected["comments"], f'Comments: expected {expected["comments"]}, got {actual["comments"]}'
        assert actual["blanks"] == expected["blanks"], f'Blanks: expected {expected["blanks"]}, got {actual["blanks"]}'

class TestGo:
    """Go language tests - 1 cases."""

    def test_go(self, tokei_binary, test_data_dir):
        """Test counting go.go: 37 lines, 24 code, 6 comments, 7 blanks"""
        test_file = test_data_dir / "go.go"
        expected = {'lines': 37, 'code': 24, 'comments': 6, 'blanks': 7}
        
        # Determine CLI type and output format
        is_tokei = detect_cli_type(str(tokei_binary))
        
        if is_tokei:
            # tokei uses --output json
            result = tokei_binary.run("--output", "json", str(test_file), capture_output=True, text=True)
        else:
            # scc uses -f json
            result = tokei_binary.run("-f", "json", str(test_file), capture_output=True, text=True)
        
        assert result.returncode == 0, f"CLI failed: {result.stderr}"
        
        actual = parse_cli_output(result.stdout, is_tokei)
        assert actual is not None, f"Failed to parse output: {result.stdout[:200]}"
        
        assert actual["lines"] == expected["lines"], f'Lines: expected {expected["lines"]}, got {actual["lines"]}'
        assert actual["code"] == expected["code"], f'Code: expected {expected["code"]}, got {actual["code"]}'
        assert actual["comments"] == expected["comments"], f'Comments: expected {expected["comments"]}, got {actual["comments"]}'
        assert actual["blanks"] == expected["blanks"], f'Blanks: expected {expected["blanks"]}, got {actual["blanks"]}'

class TestJava:
    """Java language tests - 1 cases."""

    def test_java(self, tokei_binary, test_data_dir):
        """Test counting java.java: 37 lines, 23 code, 5 comments, 9 blanks"""
        test_file = test_data_dir / "java.java"
        expected = {'lines': 37, 'code': 23, 'comments': 5, 'blanks': 9}
        
        # Determine CLI type and output format
        is_tokei = detect_cli_type(str(tokei_binary))
        
        if is_tokei:
            # tokei uses --output json
            result = tokei_binary.run("--output", "json", str(test_file), capture_output=True, text=True)
        else:
            # scc uses -f json
            result = tokei_binary.run("-f", "json", str(test_file), capture_output=True, text=True)
        
        assert result.returncode == 0, f"CLI failed: {result.stderr}"
        
        actual = parse_cli_output(result.stdout, is_tokei)
        assert actual is not None, f"Failed to parse output: {result.stdout[:200]}"
        
        assert actual["lines"] == expected["lines"], f'Lines: expected {expected["lines"]}, got {actual["lines"]}'
        assert actual["code"] == expected["code"], f'Code: expected {expected["code"]}, got {actual["code"]}'
        assert actual["comments"] == expected["comments"], f'Comments: expected {expected["comments"]}, got {actual["comments"]}'
        assert actual["blanks"] == expected["blanks"], f'Blanks: expected {expected["blanks"]}, got {actual["blanks"]}'

class TestJavascript:
    """Javascript language tests - 1 cases."""

    def test_javascript(self, tokei_binary, test_data_dir):
        """Test counting javascript.js: 33 lines, 14 code, 12 comments, 7 blanks"""
        test_file = test_data_dir / "javascript.js"
        expected = {'lines': 33, 'code': 14, 'comments': 12, 'blanks': 7}
        
        # Determine CLI type and output format
        is_tokei = detect_cli_type(str(tokei_binary))
        
        if is_tokei:
            # tokei uses --output json
            result = tokei_binary.run("--output", "json", str(test_file), capture_output=True, text=True)
        else:
            # scc uses -f json
            result = tokei_binary.run("-f", "json", str(test_file), capture_output=True, text=True)
        
        assert result.returncode == 0, f"CLI failed: {result.stderr}"
        
        actual = parse_cli_output(result.stdout, is_tokei)
        assert actual is not None, f"Failed to parse output: {result.stdout[:200]}"
        
        assert actual["lines"] == expected["lines"], f'Lines: expected {expected["lines"]}, got {actual["lines"]}'
        assert actual["code"] == expected["code"], f'Code: expected {expected["code"]}, got {actual["code"]}'
        assert actual["comments"] == expected["comments"], f'Comments: expected {expected["comments"]}, got {actual["comments"]}'
        assert actual["blanks"] == expected["blanks"], f'Blanks: expected {expected["blanks"]}, got {actual["blanks"]}'

class TestMarkup:
    """Markup language tests - 1 cases."""

    def test_html(self, tokei_binary, test_data_dir):
        """Test counting html.html: 46 lines, 23 code, 19 comments, 4 blanks"""
        test_file = test_data_dir / "html.html"
        expected = {'lines': 46, 'code': 23, 'comments': 19, 'blanks': 4}
        
        # Determine CLI type and output format
        is_tokei = detect_cli_type(str(tokei_binary))
        
        if is_tokei:
            # tokei uses --output json
            result = tokei_binary.run("--output", "json", str(test_file), capture_output=True, text=True)
        else:
            # scc uses -f json
            result = tokei_binary.run("-f", "json", str(test_file), capture_output=True, text=True)
        
        assert result.returncode == 0, f"CLI failed: {result.stderr}"
        
        actual = parse_cli_output(result.stdout, is_tokei)
        assert actual is not None, f"Failed to parse output: {result.stdout[:200]}"
        
        assert actual["lines"] == expected["lines"], f'Lines: expected {expected["lines"]}, got {actual["lines"]}'
        assert actual["code"] == expected["code"], f'Code: expected {expected["code"]}, got {actual["code"]}'
        assert actual["comments"] == expected["comments"], f'Comments: expected {expected["comments"]}, got {actual["comments"]}'
        assert actual["blanks"] == expected["blanks"], f'Blanks: expected {expected["blanks"]}, got {actual["blanks"]}'

class TestOther:
    """Other language tests - 181 cases."""

    def test_daml(self, tokei_binary, test_data_dir):
        """Test counting Daml.daml: 42 lines, 24 code, 9 comments, 9 blanks"""
        test_file = test_data_dir / "Daml.daml"
        expected = {'lines': 42, 'code': 24, 'comments': 9, 'blanks': 9}
        
        # Determine CLI type and output format
        is_tokei = detect_cli_type(str(tokei_binary))
        
        if is_tokei:
            # tokei uses --output json
            result = tokei_binary.run("--output", "json", str(test_file), capture_output=True, text=True)
        else:
            # scc uses -f json
            result = tokei_binary.run("-f", "json", str(test_file), capture_output=True, text=True)
        
        assert result.returncode == 0, f"CLI failed: {result.stderr}"
        
        actual = parse_cli_output(result.stdout, is_tokei)
        assert actual is not None, f"Failed to parse output: {result.stdout[:200]}"
        
        assert actual["lines"] == expected["lines"], f'Lines: expected {expected["lines"]}, got {actual["lines"]}'
        assert actual["code"] == expected["code"], f'Code: expected {expected["code"]}, got {actual["code"]}'
        assert actual["comments"] == expected["comments"], f'Comments: expected {expected["comments"]}, got {actual["comments"]}'
        assert actual["blanks"] == expected["blanks"], f'Blanks: expected {expected["blanks"]}, got {actual["blanks"]}'

    def test_dockerfile(self, tokei_binary, test_data_dir):
        """Test counting Dockerfile: 17 lines, 7 code, 3 comments, 7 blanks"""
        test_file = test_data_dir / "Dockerfile"
        expected = {'lines': 17, 'code': 7, 'comments': 3, 'blanks': 7}
        
        # Determine CLI type and output format
        is_tokei = detect_cli_type(str(tokei_binary))
        
        if is_tokei:
            # tokei uses --output json
            result = tokei_binary.run("--output", "json", str(test_file), capture_output=True, text=True)
        else:
            # scc uses -f json
            result = tokei_binary.run("-f", "json", str(test_file), capture_output=True, text=True)
        
        assert result.returncode == 0, f"CLI failed: {result.stderr}"
        
        actual = parse_cli_output(result.stdout, is_tokei)
        assert actual is not None, f"Failed to parse output: {result.stdout[:200]}"
        
        assert actual["lines"] == expected["lines"], f'Lines: expected {expected["lines"]}, got {actual["lines"]}'
        assert actual["code"] == expected["code"], f'Code: expected {expected["code"]}, got {actual["code"]}'
        assert actual["comments"] == expected["comments"], f'Comments: expected {expected["comments"]}, got {actual["comments"]}'
        assert actual["blanks"] == expected["blanks"], f'Blanks: expected {expected["blanks"]}, got {actual["blanks"]}'

    def test_msbuild(self, tokei_binary, test_data_dir):
        """Test counting MSBuild.csproj: 12 lines, 10 code, 1 comments, 1 blanks"""
        test_file = test_data_dir / "MSBuild.csproj"
        expected = {'lines': 12, 'code': 10, 'comments': 1, 'blanks': 1}
        
        # Determine CLI type and output format
        is_tokei = detect_cli_type(str(tokei_binary))
        
        if is_tokei:
            # tokei uses --output json
            result = tokei_binary.run("--output", "json", str(test_file), capture_output=True, text=True)
        else:
            # scc uses -f json
            result = tokei_binary.run("-f", "json", str(test_file), capture_output=True, text=True)
        
        assert result.returncode == 0, f"CLI failed: {result.stderr}"
        
        actual = parse_cli_output(result.stdout, is_tokei)
        assert actual is not None, f"Failed to parse output: {result.stdout[:200]}"
        
        assert actual["lines"] == expected["lines"], f'Lines: expected {expected["lines"]}, got {actual["lines"]}'
        assert actual["code"] == expected["code"], f'Code: expected {expected["code"]}, got {actual["code"]}'
        assert actual["comments"] == expected["comments"], f'Comments: expected {expected["comments"]}, got {actual["comments"]}'
        assert actual["blanks"] == expected["blanks"], f'Blanks: expected {expected["blanks"]}, got {actual["blanks"]}'

    def test_makefile(self, tokei_binary, test_data_dir):
        """Test counting Makefile: 24 lines, 11 code, 5 comments, 8 blanks"""
        test_file = test_data_dir / "Makefile"
        expected = {'lines': 24, 'code': 11, 'comments': 5, 'blanks': 8}
        
        # Determine CLI type and output format
        is_tokei = detect_cli_type(str(tokei_binary))
        
        if is_tokei:
            # tokei uses --output json
            result = tokei_binary.run("--output", "json", str(test_file), capture_output=True, text=True)
        else:
            # scc uses -f json
            result = tokei_binary.run("-f", "json", str(test_file), capture_output=True, text=True)
        
        assert result.returncode == 0, f"CLI failed: {result.stderr}"
        
        actual = parse_cli_output(result.stdout, is_tokei)
        assert actual is not None, f"Failed to parse output: {result.stdout[:200]}"
        
        assert actual["lines"] == expected["lines"], f'Lines: expected {expected["lines"]}, got {actual["lines"]}'
        assert actual["code"] == expected["code"], f'Code: expected {expected["code"]}, got {actual["code"]}'
        assert actual["comments"] == expected["comments"], f'Comments: expected {expected["comments"]}, got {actual["comments"]}'
        assert actual["blanks"] == expected["blanks"], f'Blanks: expected {expected["blanks"]}, got {actual["blanks"]}'

    def test_modelica(self, tokei_binary, test_data_dir):
        """Test counting Modelica.mo: 21 lines, 13 code, 5 comments, 3 blanks"""
        test_file = test_data_dir / "Modelica.mo"
        expected = {'lines': 21, 'code': 13, 'comments': 5, 'blanks': 3}
        
        # Determine CLI type and output format
        is_tokei = detect_cli_type(str(tokei_binary))
        
        if is_tokei:
            # tokei uses --output json
            result = tokei_binary.run("--output", "json", str(test_file), capture_output=True, text=True)
        else:
            # scc uses -f json
            result = tokei_binary.run("-f", "json", str(test_file), capture_output=True, text=True)
        
        assert result.returncode == 0, f"CLI failed: {result.stderr}"
        
        actual = parse_cli_output(result.stdout, is_tokei)
        assert actual is not None, f"Failed to parse output: {result.stdout[:200]}"
        
        assert actual["lines"] == expected["lines"], f'Lines: expected {expected["lines"]}, got {actual["lines"]}'
        assert actual["code"] == expected["code"], f'Code: expected {expected["code"]}, got {actual["code"]}'
        assert actual["comments"] == expected["comments"], f'Comments: expected {expected["comments"]}, got {actual["comments"]}'
        assert actual["blanks"] == expected["blanks"], f'Blanks: expected {expected["blanks"]}, got {actual["blanks"]}'

    def test_nuget(self, tokei_binary, test_data_dir):
        """Test counting NuGet.Config: 24 lines, 13 code, 8 comments, 3 blanks"""
        test_file = test_data_dir / "NuGet.Config"
        expected = {'lines': 24, 'code': 13, 'comments': 8, 'blanks': 3}
        
        # Determine CLI type and output format
        is_tokei = detect_cli_type(str(tokei_binary))
        
        if is_tokei:
            # tokei uses --output json
            result = tokei_binary.run("--output", "json", str(test_file), capture_output=True, text=True)
        else:
            # scc uses -f json
            result = tokei_binary.run("-f", "json", str(test_file), capture_output=True, text=True)
        
        assert result.returncode == 0, f"CLI failed: {result.stderr}"
        
        actual = parse_cli_output(result.stdout, is_tokei)
        assert actual is not None, f"Failed to parse output: {result.stdout[:200]}"
        
        assert actual["lines"] == expected["lines"], f'Lines: expected {expected["lines"]}, got {actual["lines"]}'
        assert actual["code"] == expected["code"], f'Code: expected {expected["code"]}, got {actual["code"]}'
        assert actual["comments"] == expected["comments"], f'Comments: expected {expected["comments"]}, got {actual["comments"]}'
        assert actual["blanks"] == expected["blanks"], f'Blanks: expected {expected["blanks"]}, got {actual["blanks"]}'

    def test_pkgbuild(self, tokei_binary, test_data_dir):
        """Test counting PKGBUILD: 24 lines, 19 code, 3 comments, 2 blanks"""
        test_file = test_data_dir / "PKGBUILD"
        expected = {'lines': 24, 'code': 19, 'comments': 3, 'blanks': 2}
        
        # Determine CLI type and output format
        is_tokei = detect_cli_type(str(tokei_binary))
        
        if is_tokei:
            # tokei uses --output json
            result = tokei_binary.run("--output", "json", str(test_file), capture_output=True, text=True)
        else:
            # scc uses -f json
            result = tokei_binary.run("-f", "json", str(test_file), capture_output=True, text=True)
        
        assert result.returncode == 0, f"CLI failed: {result.stderr}"
        
        actual = parse_cli_output(result.stdout, is_tokei)
        assert actual is not None, f"Failed to parse output: {result.stdout[:200]}"
        
        assert actual["lines"] == expected["lines"], f'Lines: expected {expected["lines"]}, got {actual["lines"]}'
        assert actual["code"] == expected["code"], f'Code: expected {expected["code"]}, got {actual["code"]}'
        assert actual["comments"] == expected["comments"], f'Comments: expected {expected["comments"]}, got {actual["comments"]}'
        assert actual["blanks"] == expected["blanks"], f'Blanks: expected {expected["blanks"]}, got {actual["blanks"]}'

    def test_rakefile(self, tokei_binary, test_data_dir):
        """Test counting Rakefile: 10 lines, 4 code, 2 comments, 4 blanks"""
        test_file = test_data_dir / "Rakefile"
        expected = {'lines': 10, 'code': 4, 'comments': 2, 'blanks': 4}
        
        # Determine CLI type and output format
        is_tokei = detect_cli_type(str(tokei_binary))
        
        if is_tokei:
            # tokei uses --output json
            result = tokei_binary.run("--output", "json", str(test_file), capture_output=True, text=True)
        else:
            # scc uses -f json
            result = tokei_binary.run("-f", "json", str(test_file), capture_output=True, text=True)
        
        assert result.returncode == 0, f"CLI failed: {result.stderr}"
        
        actual = parse_cli_output(result.stdout, is_tokei)
        assert actual is not None, f"Failed to parse output: {result.stdout[:200]}"
        
        assert actual["lines"] == expected["lines"], f'Lines: expected {expected["lines"]}, got {actual["lines"]}'
        assert actual["code"] == expected["code"], f'Code: expected {expected["code"]}, got {actual["code"]}'
        assert actual["comments"] == expected["comments"], f'Comments: expected {expected["comments"]}, got {actual["comments"]}'
        assert actual["blanks"] == expected["blanks"], f'Blanks: expected {expected["blanks"]}, got {actual["blanks"]}'

    def test_snakefile(self, tokei_binary, test_data_dir):
        """Test counting Snakefile: 67 lines, 50 code, 4 comments, 13 blanks"""
        test_file = test_data_dir / "Snakefile"
        expected = {'lines': 67, 'code': 50, 'comments': 4, 'blanks': 13}
        
        # Determine CLI type and output format
        is_tokei = detect_cli_type(str(tokei_binary))
        
        if is_tokei:
            # tokei uses --output json
            result = tokei_binary.run("--output", "json", str(test_file), capture_output=True, text=True)
        else:
            # scc uses -f json
            result = tokei_binary.run("-f", "json", str(test_file), capture_output=True, text=True)
        
        assert result.returncode == 0, f"CLI failed: {result.stderr}"
        
        actual = parse_cli_output(result.stdout, is_tokei)
        assert actual is not None, f"Failed to parse output: {result.stdout[:200]}"
        
        assert actual["lines"] == expected["lines"], f'Lines: expected {expected["lines"]}, got {actual["lines"]}'
        assert actual["code"] == expected["code"], f'Code: expected {expected["code"]}, got {actual["code"]}'
        assert actual["comments"] == expected["comments"], f'Comments: expected {expected["comments"]}, got {actual["comments"]}'
        assert actual["blanks"] == expected["blanks"], f'Blanks: expected {expected["blanks"]}, got {actual["blanks"]}'

    def test_tera(self, tokei_binary, test_data_dir):
        """Test counting Tera.tera: 42 lines, 26 code, 11 comments, 5 blanks"""
        test_file = test_data_dir / "Tera.tera"
        expected = {'lines': 42, 'code': 26, 'comments': 11, 'blanks': 5}
        
        # Determine CLI type and output format
        is_tokei = detect_cli_type(str(tokei_binary))
        
        if is_tokei:
            # tokei uses --output json
            result = tokei_binary.run("--output", "json", str(test_file), capture_output=True, text=True)
        else:
            # scc uses -f json
            result = tokei_binary.run("-f", "json", str(test_file), capture_output=True, text=True)
        
        assert result.returncode == 0, f"CLI failed: {result.stderr}"
        
        actual = parse_cli_output(result.stdout, is_tokei)
        assert actual is not None, f"Failed to parse output: {result.stdout[:200]}"
        
        assert actual["lines"] == expected["lines"], f'Lines: expected {expected["lines"]}, got {actual["lines"]}'
        assert actual["code"] == expected["code"], f'Code: expected {expected["code"]}, got {actual["code"]}'
        assert actual["comments"] == expected["comments"], f'Comments: expected {expected["comments"]}, got {actual["comments"]}'
        assert actual["blanks"] == expected["blanks"], f'Blanks: expected {expected["blanks"]}, got {actual["blanks"]}'

    def test_abnf(self, tokei_binary, test_data_dir):
        """Test counting abnf.abnf: 11 lines, 3 code, 5 comments, 3 blanks"""
        test_file = test_data_dir / "abnf.abnf"
        expected = {'lines': 11, 'code': 3, 'comments': 5, 'blanks': 3}
        
        # Determine CLI type and output format
        is_tokei = detect_cli_type(str(tokei_binary))
        
        if is_tokei:
            # tokei uses --output json
            result = tokei_binary.run("--output", "json", str(test_file), capture_output=True, text=True)
        else:
            # scc uses -f json
            result = tokei_binary.run("-f", "json", str(test_file), capture_output=True, text=True)
        
        assert result.returncode == 0, f"CLI failed: {result.stderr}"
        
        actual = parse_cli_output(result.stdout, is_tokei)
        assert actual is not None, f"Failed to parse output: {result.stdout[:200]}"
        
        assert actual["lines"] == expected["lines"], f'Lines: expected {expected["lines"]}, got {actual["lines"]}'
        assert actual["code"] == expected["code"], f'Code: expected {expected["code"]}, got {actual["code"]}'
        assert actual["comments"] == expected["comments"], f'Comments: expected {expected["comments"]}, got {actual["comments"]}'
        assert actual["blanks"] == expected["blanks"], f'Blanks: expected {expected["blanks"]}, got {actual["blanks"]}'

    def test_alloy(self, tokei_binary, test_data_dir):
        """Test counting alloy.als: 18 lines, 10 code, 3 comments, 5 blanks"""
        test_file = test_data_dir / "alloy.als"
        expected = {'lines': 18, 'code': 10, 'comments': 3, 'blanks': 5}
        
        # Determine CLI type and output format
        is_tokei = detect_cli_type(str(tokei_binary))
        
        if is_tokei:
            # tokei uses --output json
            result = tokei_binary.run("--output", "json", str(test_file), capture_output=True, text=True)
        else:
            # scc uses -f json
            result = tokei_binary.run("-f", "json", str(test_file), capture_output=True, text=True)
        
        assert result.returncode == 0, f"CLI failed: {result.stderr}"
        
        actual = parse_cli_output(result.stdout, is_tokei)
        assert actual is not None, f"Failed to parse output: {result.stdout[:200]}"
        
        assert actual["lines"] == expected["lines"], f'Lines: expected {expected["lines"]}, got {actual["lines"]}'
        assert actual["code"] == expected["code"], f'Code: expected {expected["code"]}, got {actual["code"]}'
        assert actual["comments"] == expected["comments"], f'Comments: expected {expected["comments"]}, got {actual["comments"]}'
        assert actual["blanks"] == expected["blanks"], f'Blanks: expected {expected["blanks"]}, got {actual["blanks"]}'

    def test_apl(self, tokei_binary, test_data_dir):
        """Test counting apl.apl: 10 lines, 3 code, 3 comments, 4 blanks"""
        test_file = test_data_dir / "apl.apl"
        expected = {'lines': 10, 'code': 3, 'comments': 3, 'blanks': 4}
        
        # Determine CLI type and output format
        is_tokei = detect_cli_type(str(tokei_binary))
        
        if is_tokei:
            # tokei uses --output json
            result = tokei_binary.run("--output", "json", str(test_file), capture_output=True, text=True)
        else:
            # scc uses -f json
            result = tokei_binary.run("-f", "json", str(test_file), capture_output=True, text=True)
        
        assert result.returncode == 0, f"CLI failed: {result.stderr}"
        
        actual = parse_cli_output(result.stdout, is_tokei)
        assert actual is not None, f"Failed to parse output: {result.stdout[:200]}"
        
        assert actual["lines"] == expected["lines"], f'Lines: expected {expected["lines"]}, got {actual["lines"]}'
        assert actual["code"] == expected["code"], f'Code: expected {expected["code"]}, got {actual["code"]}'
        assert actual["comments"] == expected["comments"], f'Comments: expected {expected["comments"]}, got {actual["comments"]}'
        assert actual["blanks"] == expected["blanks"], f'Blanks: expected {expected["blanks"]}, got {actual["blanks"]}'

    def test_arduino(self, tokei_binary, test_data_dir):
        """Test counting arduino.ino: 23 lines, 13 code, 6 comments, 4 blanks"""
        test_file = test_data_dir / "arduino.ino"
        expected = {'lines': 23, 'code': 13, 'comments': 6, 'blanks': 4}
        
        # Determine CLI type and output format
        is_tokei = detect_cli_type(str(tokei_binary))
        
        if is_tokei:
            # tokei uses --output json
            result = tokei_binary.run("--output", "json", str(test_file), capture_output=True, text=True)
        else:
            # scc uses -f json
            result = tokei_binary.run("-f", "json", str(test_file), capture_output=True, text=True)
        
        assert result.returncode == 0, f"CLI failed: {result.stderr}"
        
        actual = parse_cli_output(result.stdout, is_tokei)
        assert actual is not None, f"Failed to parse output: {result.stdout[:200]}"
        
        assert actual["lines"] == expected["lines"], f'Lines: expected {expected["lines"]}, got {actual["lines"]}'
        assert actual["code"] == expected["code"], f'Code: expected {expected["code"]}, got {actual["code"]}'
        assert actual["comments"] == expected["comments"], f'Comments: expected {expected["comments"]}, got {actual["comments"]}'
        assert actual["blanks"] == expected["blanks"], f'Blanks: expected {expected["blanks"]}, got {actual["blanks"]}'

    def test_arturo(self, tokei_binary, test_data_dir):
        """Test counting arturo.art: 8 lines, 3 code, 3 comments, 2 blanks"""
        test_file = test_data_dir / "arturo.art"
        expected = {'lines': 8, 'code': 3, 'comments': 3, 'blanks': 2}
        
        # Determine CLI type and output format
        is_tokei = detect_cli_type(str(tokei_binary))
        
        if is_tokei:
            # tokei uses --output json
            result = tokei_binary.run("--output", "json", str(test_file), capture_output=True, text=True)
        else:
            # scc uses -f json
            result = tokei_binary.run("-f", "json", str(test_file), capture_output=True, text=True)
        
        assert result.returncode == 0, f"CLI failed: {result.stderr}"
        
        actual = parse_cli_output(result.stdout, is_tokei)
        assert actual is not None, f"Failed to parse output: {result.stdout[:200]}"
        
        assert actual["lines"] == expected["lines"], f'Lines: expected {expected["lines"]}, got {actual["lines"]}'
        assert actual["code"] == expected["code"], f'Code: expected {expected["code"]}, got {actual["code"]}'
        assert actual["comments"] == expected["comments"], f'Comments: expected {expected["comments"]}, got {actual["comments"]}'
        assert actual["blanks"] == expected["blanks"], f'Blanks: expected {expected["blanks"]}, got {actual["blanks"]}'

    def test_asciidoc(self, tokei_binary, test_data_dir):
        """Test counting asciidoc.adoc: 20 lines, 5 code, 8 comments, 7 blanks"""
        test_file = test_data_dir / "asciidoc.adoc"
        expected = {'lines': 20, 'code': 5, 'comments': 8, 'blanks': 7}
        
        # Determine CLI type and output format
        is_tokei = detect_cli_type(str(tokei_binary))
        
        if is_tokei:
            # tokei uses --output json
            result = tokei_binary.run("--output", "json", str(test_file), capture_output=True, text=True)
        else:
            # scc uses -f json
            result = tokei_binary.run("-f", "json", str(test_file), capture_output=True, text=True)
        
        assert result.returncode == 0, f"CLI failed: {result.stderr}"
        
        actual = parse_cli_output(result.stdout, is_tokei)
        assert actual is not None, f"Failed to parse output: {result.stdout[:200]}"
        
        assert actual["lines"] == expected["lines"], f'Lines: expected {expected["lines"]}, got {actual["lines"]}'
        assert actual["code"] == expected["code"], f'Code: expected {expected["code"]}, got {actual["code"]}'
        assert actual["comments"] == expected["comments"], f'Comments: expected {expected["comments"]}, got {actual["comments"]}'
        assert actual["blanks"] == expected["blanks"], f'Blanks: expected {expected["blanks"]}, got {actual["blanks"]}'

    def test_asn1(self, tokei_binary, test_data_dir):
        """Test counting asn1.asn1: 34 lines, 16 code, 11 comments, 7 blanks"""
        test_file = test_data_dir / "asn1.asn1"
        expected = {'lines': 34, 'code': 16, 'comments': 11, 'blanks': 7}
        
        # Determine CLI type and output format
        is_tokei = detect_cli_type(str(tokei_binary))
        
        if is_tokei:
            # tokei uses --output json
            result = tokei_binary.run("--output", "json", str(test_file), capture_output=True, text=True)
        else:
            # scc uses -f json
            result = tokei_binary.run("-f", "json", str(test_file), capture_output=True, text=True)
        
        assert result.returncode == 0, f"CLI failed: {result.stderr}"
        
        actual = parse_cli_output(result.stdout, is_tokei)
        assert actual is not None, f"Failed to parse output: {result.stdout[:200]}"
        
        assert actual["lines"] == expected["lines"], f'Lines: expected {expected["lines"]}, got {actual["lines"]}'
        assert actual["code"] == expected["code"], f'Code: expected {expected["code"]}, got {actual["code"]}'
        assert actual["comments"] == expected["comments"], f'Comments: expected {expected["comments"]}, got {actual["comments"]}'
        assert actual["blanks"] == expected["blanks"], f'Blanks: expected {expected["blanks"]}, got {actual["blanks"]}'

    def test_ats(self, tokei_binary, test_data_dir):
        """Test counting ats.dats: 42 lines, 25 code, 9 comments, 8 blanks"""
        test_file = test_data_dir / "ats.dats"
        expected = {'lines': 42, 'code': 25, 'comments': 9, 'blanks': 8}
        
        # Determine CLI type and output format
        is_tokei = detect_cli_type(str(tokei_binary))
        
        if is_tokei:
            # tokei uses --output json
            result = tokei_binary.run("--output", "json", str(test_file), capture_output=True, text=True)
        else:
            # scc uses -f json
            result = tokei_binary.run("-f", "json", str(test_file), capture_output=True, text=True)
        
        assert result.returncode == 0, f"CLI failed: {result.stderr}"
        
        actual = parse_cli_output(result.stdout, is_tokei)
        assert actual is not None, f"Failed to parse output: {result.stdout[:200]}"
        
        assert actual["lines"] == expected["lines"], f'Lines: expected {expected["lines"]}, got {actual["lines"]}'
        assert actual["code"] == expected["code"], f'Code: expected {expected["code"]}, got {actual["code"]}'
        assert actual["comments"] == expected["comments"], f'Comments: expected {expected["comments"]}, got {actual["comments"]}'
        assert actual["blanks"] == expected["blanks"], f'Blanks: expected {expected["blanks"]}, got {actual["blanks"]}'

    def test_ballerina(self, tokei_binary, test_data_dir):
        """Test counting ballerina.bal: 40 lines, 29 code, 6 comments, 5 blanks"""
        test_file = test_data_dir / "ballerina.bal"
        expected = {'lines': 40, 'code': 29, 'comments': 6, 'blanks': 5}
        
        # Determine CLI type and output format
        is_tokei = detect_cli_type(str(tokei_binary))
        
        if is_tokei:
            # tokei uses --output json
            result = tokei_binary.run("--output", "json", str(test_file), capture_output=True, text=True)
        else:
            # scc uses -f json
            result = tokei_binary.run("-f", "json", str(test_file), capture_output=True, text=True)
        
        assert result.returncode == 0, f"CLI failed: {result.stderr}"
        
        actual = parse_cli_output(result.stdout, is_tokei)
        assert actual is not None, f"Failed to parse output: {result.stdout[:200]}"
        
        assert actual["lines"] == expected["lines"], f'Lines: expected {expected["lines"]}, got {actual["lines"]}'
        assert actual["code"] == expected["code"], f'Code: expected {expected["code"]}, got {actual["code"]}'
        assert actual["comments"] == expected["comments"], f'Comments: expected {expected["comments"]}, got {actual["comments"]}'
        assert actual["blanks"] == expected["blanks"], f'Blanks: expected {expected["blanks"]}, got {actual["blanks"]}'

    def test_bazel(self, tokei_binary, test_data_dir):
        """Test counting bazel.bzl: 18 lines, 13 code, 3 comments, 2 blanks"""
        test_file = test_data_dir / "bazel.bzl"
        expected = {'lines': 18, 'code': 13, 'comments': 3, 'blanks': 2}
        
        # Determine CLI type and output format
        is_tokei = detect_cli_type(str(tokei_binary))
        
        if is_tokei:
            # tokei uses --output json
            result = tokei_binary.run("--output", "json", str(test_file), capture_output=True, text=True)
        else:
            # scc uses -f json
            result = tokei_binary.run("-f", "json", str(test_file), capture_output=True, text=True)
        
        assert result.returncode == 0, f"CLI failed: {result.stderr}"
        
        actual = parse_cli_output(result.stdout, is_tokei)
        assert actual is not None, f"Failed to parse output: {result.stdout[:200]}"
        
        assert actual["lines"] == expected["lines"], f'Lines: expected {expected["lines"]}, got {actual["lines"]}'
        assert actual["code"] == expected["code"], f'Code: expected {expected["code"]}, got {actual["code"]}'
        assert actual["comments"] == expected["comments"], f'Comments: expected {expected["comments"]}, got {actual["comments"]}'
        assert actual["blanks"] == expected["blanks"], f'Blanks: expected {expected["blanks"]}, got {actual["blanks"]}'

    def test_bean(self, tokei_binary, test_data_dir):
        """Test counting bean.bean: 27 lines, 13 code, 6 comments, 8 blanks"""
        test_file = test_data_dir / "bean.bean"
        expected = {'lines': 27, 'code': 13, 'comments': 6, 'blanks': 8}
        
        # Determine CLI type and output format
        is_tokei = detect_cli_type(str(tokei_binary))
        
        if is_tokei:
            # tokei uses --output json
            result = tokei_binary.run("--output", "json", str(test_file), capture_output=True, text=True)
        else:
            # scc uses -f json
            result = tokei_binary.run("-f", "json", str(test_file), capture_output=True, text=True)
        
        assert result.returncode == 0, f"CLI failed: {result.stderr}"
        
        actual = parse_cli_output(result.stdout, is_tokei)
        assert actual is not None, f"Failed to parse output: {result.stdout[:200]}"
        
        assert actual["lines"] == expected["lines"], f'Lines: expected {expected["lines"]}, got {actual["lines"]}'
        assert actual["code"] == expected["code"], f'Code: expected {expected["code"]}, got {actual["code"]}'
        assert actual["comments"] == expected["comments"], f'Comments: expected {expected["comments"]}, got {actual["comments"]}'
        assert actual["blanks"] == expected["blanks"], f'Blanks: expected {expected["blanks"]}, got {actual["blanks"]}'

    def test_bicep(self, tokei_binary, test_data_dir):
        """Test counting bicep.bicep: 50 lines, 35 code, 8 comments, 7 blanks"""
        test_file = test_data_dir / "bicep.bicep"
        expected = {'lines': 50, 'code': 35, 'comments': 8, 'blanks': 7}
        
        # Determine CLI type and output format
        is_tokei = detect_cli_type(str(tokei_binary))
        
        if is_tokei:
            # tokei uses --output json
            result = tokei_binary.run("--output", "json", str(test_file), capture_output=True, text=True)
        else:
            # scc uses -f json
            result = tokei_binary.run("-f", "json", str(test_file), capture_output=True, text=True)
        
        assert result.returncode == 0, f"CLI failed: {result.stderr}"
        
        actual = parse_cli_output(result.stdout, is_tokei)
        assert actual is not None, f"Failed to parse output: {result.stdout[:200]}"
        
        assert actual["lines"] == expected["lines"], f'Lines: expected {expected["lines"]}, got {actual["lines"]}'
        assert actual["code"] == expected["code"], f'Code: expected {expected["code"]}, got {actual["code"]}'
        assert actual["comments"] == expected["comments"], f'Comments: expected {expected["comments"]}, got {actual["comments"]}'
        assert actual["blanks"] == expected["blanks"], f'Blanks: expected {expected["blanks"]}, got {actual["blanks"]}'

    def test_bitbake(self, tokei_binary, test_data_dir):
        """Test counting bitbake.bb: 23 lines, 13 code, 5 comments, 5 blanks"""
        test_file = test_data_dir / "bitbake.bb"
        expected = {'lines': 23, 'code': 13, 'comments': 5, 'blanks': 5}
        
        # Determine CLI type and output format
        is_tokei = detect_cli_type(str(tokei_binary))
        
        if is_tokei:
            # tokei uses --output json
            result = tokei_binary.run("--output", "json", str(test_file), capture_output=True, text=True)
        else:
            # scc uses -f json
            result = tokei_binary.run("-f", "json", str(test_file), capture_output=True, text=True)
        
        assert result.returncode == 0, f"CLI failed: {result.stderr}"
        
        actual = parse_cli_output(result.stdout, is_tokei)
        assert actual is not None, f"Failed to parse output: {result.stdout[:200]}"
        
        assert actual["lines"] == expected["lines"], f'Lines: expected {expected["lines"]}, got {actual["lines"]}'
        assert actual["code"] == expected["code"], f'Code: expected {expected["code"]}, got {actual["code"]}'
        assert actual["comments"] == expected["comments"], f'Comments: expected {expected["comments"]}, got {actual["comments"]}'
        assert actual["blanks"] == expected["blanks"], f'Blanks: expected {expected["blanks"]}, got {actual["blanks"]}'

    def test_bqn(self, tokei_binary, test_data_dir):
        """Test counting bqn.bqn: 10 lines, 3 code, 3 comments, 4 blanks"""
        test_file = test_data_dir / "bqn.bqn"
        expected = {'lines': 10, 'code': 3, 'comments': 3, 'blanks': 4}
        
        # Determine CLI type and output format
        is_tokei = detect_cli_type(str(tokei_binary))
        
        if is_tokei:
            # tokei uses --output json
            result = tokei_binary.run("--output", "json", str(test_file), capture_output=True, text=True)
        else:
            # scc uses -f json
            result = tokei_binary.run("-f", "json", str(test_file), capture_output=True, text=True)
        
        assert result.returncode == 0, f"CLI failed: {result.stderr}"
        
        actual = parse_cli_output(result.stdout, is_tokei)
        assert actual is not None, f"Failed to parse output: {result.stdout[:200]}"
        
        assert actual["lines"] == expected["lines"], f'Lines: expected {expected["lines"]}, got {actual["lines"]}'
        assert actual["code"] == expected["code"], f'Code: expected {expected["code"]}, got {actual["code"]}'
        assert actual["comments"] == expected["comments"], f'Comments: expected {expected["comments"]}, got {actual["comments"]}'
        assert actual["blanks"] == expected["blanks"], f'Blanks: expected {expected["blanks"]}, got {actual["blanks"]}'

    def test_brightscript(self, tokei_binary, test_data_dir):
        """Test counting brightscript.brs: 26 lines, 10 code, 13 comments, 3 blanks"""
        test_file = test_data_dir / "brightscript.brs"
        expected = {'lines': 26, 'code': 10, 'comments': 13, 'blanks': 3}
        
        # Determine CLI type and output format
        is_tokei = detect_cli_type(str(tokei_binary))
        
        if is_tokei:
            # tokei uses --output json
            result = tokei_binary.run("--output", "json", str(test_file), capture_output=True, text=True)
        else:
            # scc uses -f json
            result = tokei_binary.run("-f", "json", str(test_file), capture_output=True, text=True)
        
        assert result.returncode == 0, f"CLI failed: {result.stderr}"
        
        actual = parse_cli_output(result.stdout, is_tokei)
        assert actual is not None, f"Failed to parse output: {result.stdout[:200]}"
        
        assert actual["lines"] == expected["lines"], f'Lines: expected {expected["lines"]}, got {actual["lines"]}'
        assert actual["code"] == expected["code"], f'Code: expected {expected["code"]}, got {actual["code"]}'
        assert actual["comments"] == expected["comments"], f'Comments: expected {expected["comments"]}, got {actual["comments"]}'
        assert actual["blanks"] == expected["blanks"], f'Blanks: expected {expected["blanks"]}, got {actual["blanks"]}'

    def test_cairo(self, tokei_binary, test_data_dir):
        """Test counting cairo.cairo: 51 lines, 32 code, 13 comments, 6 blanks"""
        test_file = test_data_dir / "cairo.cairo"
        expected = {'lines': 51, 'code': 32, 'comments': 13, 'blanks': 6}
        
        # Determine CLI type and output format
        is_tokei = detect_cli_type(str(tokei_binary))
        
        if is_tokei:
            # tokei uses --output json
            result = tokei_binary.run("--output", "json", str(test_file), capture_output=True, text=True)
        else:
            # scc uses -f json
            result = tokei_binary.run("-f", "json", str(test_file), capture_output=True, text=True)
        
        assert result.returncode == 0, f"CLI failed: {result.stderr}"
        
        actual = parse_cli_output(result.stdout, is_tokei)
        assert actual is not None, f"Failed to parse output: {result.stdout[:200]}"
        
        assert actual["lines"] == expected["lines"], f'Lines: expected {expected["lines"]}, got {actual["lines"]}'
        assert actual["code"] == expected["code"], f'Code: expected {expected["code"]}, got {actual["code"]}'
        assert actual["comments"] == expected["comments"], f'Comments: expected {expected["comments"]}, got {actual["comments"]}'
        assert actual["blanks"] == expected["blanks"], f'Blanks: expected {expected["blanks"]}, got {actual["blanks"]}'

    def test_cangjie(self, tokei_binary, test_data_dir):
        """Test counting cangjie.cj: 50 lines, 34 code, 8 comments, 8 blanks"""
        test_file = test_data_dir / "cangjie.cj"
        expected = {'lines': 50, 'code': 34, 'comments': 8, 'blanks': 8}
        
        # Determine CLI type and output format
        is_tokei = detect_cli_type(str(tokei_binary))
        
        if is_tokei:
            # tokei uses --output json
            result = tokei_binary.run("--output", "json", str(test_file), capture_output=True, text=True)
        else:
            # scc uses -f json
            result = tokei_binary.run("-f", "json", str(test_file), capture_output=True, text=True)
        
        assert result.returncode == 0, f"CLI failed: {result.stderr}"
        
        actual = parse_cli_output(result.stdout, is_tokei)
        assert actual is not None, f"Failed to parse output: {result.stdout[:200]}"
        
        assert actual["lines"] == expected["lines"], f'Lines: expected {expected["lines"]}, got {actual["lines"]}'
        assert actual["code"] == expected["code"], f'Code: expected {expected["code"]}, got {actual["code"]}'
        assert actual["comments"] == expected["comments"], f'Comments: expected {expected["comments"]}, got {actual["comments"]}'
        assert actual["blanks"] == expected["blanks"], f'Blanks: expected {expected["blanks"]}, got {actual["blanks"]}'

    def test_chapel(self, tokei_binary, test_data_dir):
        """Test counting chapel.chpl: 24 lines, 9 code, 9 comments, 6 blanks"""
        test_file = test_data_dir / "chapel.chpl"
        expected = {'lines': 24, 'code': 9, 'comments': 9, 'blanks': 6}
        
        # Determine CLI type and output format
        is_tokei = detect_cli_type(str(tokei_binary))
        
        if is_tokei:
            # tokei uses --output json
            result = tokei_binary.run("--output", "json", str(test_file), capture_output=True, text=True)
        else:
            # scc uses -f json
            result = tokei_binary.run("-f", "json", str(test_file), capture_output=True, text=True)
        
        assert result.returncode == 0, f"CLI failed: {result.stderr}"
        
        actual = parse_cli_output(result.stdout, is_tokei)
        assert actual is not None, f"Failed to parse output: {result.stdout[:200]}"
        
        assert actual["lines"] == expected["lines"], f'Lines: expected {expected["lines"]}, got {actual["lines"]}'
        assert actual["code"] == expected["code"], f'Code: expected {expected["code"]}, got {actual["code"]}'
        assert actual["comments"] == expected["comments"], f'Comments: expected {expected["comments"]}, got {actual["comments"]}'
        assert actual["blanks"] == expected["blanks"], f'Blanks: expected {expected["blanks"]}, got {actual["blanks"]}'

    def test_cil(self, tokei_binary, test_data_dir):
        """Test counting cil.cil: 20 lines, 15 code, 3 comments, 2 blanks"""
        test_file = test_data_dir / "cil.cil"
        expected = {'lines': 20, 'code': 15, 'comments': 3, 'blanks': 2}
        
        # Determine CLI type and output format
        is_tokei = detect_cli_type(str(tokei_binary))
        
        if is_tokei:
            # tokei uses --output json
            result = tokei_binary.run("--output", "json", str(test_file), capture_output=True, text=True)
        else:
            # scc uses -f json
            result = tokei_binary.run("-f", "json", str(test_file), capture_output=True, text=True)
        
        assert result.returncode == 0, f"CLI failed: {result.stderr}"
        
        actual = parse_cli_output(result.stdout, is_tokei)
        assert actual is not None, f"Failed to parse output: {result.stdout[:200]}"
        
        assert actual["lines"] == expected["lines"], f'Lines: expected {expected["lines"]}, got {actual["lines"]}'
        assert actual["code"] == expected["code"], f'Code: expected {expected["code"]}, got {actual["code"]}'
        assert actual["comments"] == expected["comments"], f'Comments: expected {expected["comments"]}, got {actual["comments"]}'
        assert actual["blanks"] == expected["blanks"], f'Blanks: expected {expected["blanks"]}, got {actual["blanks"]}'

    def test_circom(self, tokei_binary, test_data_dir):
        """Test counting circom.circom: 34 lines, 23 code, 7 comments, 4 blanks"""
        test_file = test_data_dir / "circom.circom"
        expected = {'lines': 34, 'code': 23, 'comments': 7, 'blanks': 4}
        
        # Determine CLI type and output format
        is_tokei = detect_cli_type(str(tokei_binary))
        
        if is_tokei:
            # tokei uses --output json
            result = tokei_binary.run("--output", "json", str(test_file), capture_output=True, text=True)
        else:
            # scc uses -f json
            result = tokei_binary.run("-f", "json", str(test_file), capture_output=True, text=True)
        
        assert result.returncode == 0, f"CLI failed: {result.stderr}"
        
        actual = parse_cli_output(result.stdout, is_tokei)
        assert actual is not None, f"Failed to parse output: {result.stdout[:200]}"
        
        assert actual["lines"] == expected["lines"], f'Lines: expected {expected["lines"]}, got {actual["lines"]}'
        assert actual["code"] == expected["code"], f'Code: expected {expected["code"]}, got {actual["code"]}'
        assert actual["comments"] == expected["comments"], f'Comments: expected {expected["comments"]}, got {actual["comments"]}'
        assert actual["blanks"] == expected["blanks"], f'Blanks: expected {expected["blanks"]}, got {actual["blanks"]}'

    def test_clojure(self, tokei_binary, test_data_dir):
        """Test counting clojure.clj: 19 lines, 13 code, 3 comments, 3 blanks"""
        test_file = test_data_dir / "clojure.clj"
        expected = {'lines': 19, 'code': 13, 'comments': 3, 'blanks': 3}
        
        # Determine CLI type and output format
        is_tokei = detect_cli_type(str(tokei_binary))
        
        if is_tokei:
            # tokei uses --output json
            result = tokei_binary.run("--output", "json", str(test_file), capture_output=True, text=True)
        else:
            # scc uses -f json
            result = tokei_binary.run("-f", "json", str(test_file), capture_output=True, text=True)
        
        assert result.returncode == 0, f"CLI failed: {result.stderr}"
        
        actual = parse_cli_output(result.stdout, is_tokei)
        assert actual is not None, f"Failed to parse output: {result.stdout[:200]}"
        
        assert actual["lines"] == expected["lines"], f'Lines: expected {expected["lines"]}, got {actual["lines"]}'
        assert actual["code"] == expected["code"], f'Code: expected {expected["code"]}, got {actual["code"]}'
        assert actual["comments"] == expected["comments"], f'Comments: expected {expected["comments"]}, got {actual["comments"]}'
        assert actual["blanks"] == expected["blanks"], f'Blanks: expected {expected["blanks"]}, got {actual["blanks"]}'

    def test_clojurec(self, tokei_binary, test_data_dir):
        """Test counting clojurec.cljc: 19 lines, 13 code, 3 comments, 3 blanks"""
        test_file = test_data_dir / "clojurec.cljc"
        expected = {'lines': 19, 'code': 13, 'comments': 3, 'blanks': 3}
        
        # Determine CLI type and output format
        is_tokei = detect_cli_type(str(tokei_binary))
        
        if is_tokei:
            # tokei uses --output json
            result = tokei_binary.run("--output", "json", str(test_file), capture_output=True, text=True)
        else:
            # scc uses -f json
            result = tokei_binary.run("-f", "json", str(test_file), capture_output=True, text=True)
        
        assert result.returncode == 0, f"CLI failed: {result.stderr}"
        
        actual = parse_cli_output(result.stdout, is_tokei)
        assert actual is not None, f"Failed to parse output: {result.stdout[:200]}"
        
        assert actual["lines"] == expected["lines"], f'Lines: expected {expected["lines"]}, got {actual["lines"]}'
        assert actual["code"] == expected["code"], f'Code: expected {expected["code"]}, got {actual["code"]}'
        assert actual["comments"] == expected["comments"], f'Comments: expected {expected["comments"]}, got {actual["comments"]}'
        assert actual["blanks"] == expected["blanks"], f'Blanks: expected {expected["blanks"]}, got {actual["blanks"]}'

    def test_clojurescript(self, tokei_binary, test_data_dir):
        """Test counting clojurescript.cljs: 19 lines, 13 code, 3 comments, 3 blanks"""
        test_file = test_data_dir / "clojurescript.cljs"
        expected = {'lines': 19, 'code': 13, 'comments': 3, 'blanks': 3}
        
        # Determine CLI type and output format
        is_tokei = detect_cli_type(str(tokei_binary))
        
        if is_tokei:
            # tokei uses --output json
            result = tokei_binary.run("--output", "json", str(test_file), capture_output=True, text=True)
        else:
            # scc uses -f json
            result = tokei_binary.run("-f", "json", str(test_file), capture_output=True, text=True)
        
        assert result.returncode == 0, f"CLI failed: {result.stderr}"
        
        actual = parse_cli_output(result.stdout, is_tokei)
        assert actual is not None, f"Failed to parse output: {result.stdout[:200]}"
        
        assert actual["lines"] == expected["lines"], f'Lines: expected {expected["lines"]}, got {actual["lines"]}'
        assert actual["code"] == expected["code"], f'Code: expected {expected["code"]}, got {actual["code"]}'
        assert actual["comments"] == expected["comments"], f'Comments: expected {expected["comments"]}, got {actual["comments"]}'
        assert actual["blanks"] == expected["blanks"], f'Blanks: expected {expected["blanks"]}, got {actual["blanks"]}'

    def test_cmake(self, tokei_binary, test_data_dir):
        """Test counting cmake.cmake: 25 lines, 16 code, 3 comments, 6 blanks"""
        test_file = test_data_dir / "cmake.cmake"
        expected = {'lines': 25, 'code': 16, 'comments': 3, 'blanks': 6}
        
        # Determine CLI type and output format
        is_tokei = detect_cli_type(str(tokei_binary))
        
        if is_tokei:
            # tokei uses --output json
            result = tokei_binary.run("--output", "json", str(test_file), capture_output=True, text=True)
        else:
            # scc uses -f json
            result = tokei_binary.run("-f", "json", str(test_file), capture_output=True, text=True)
        
        assert result.returncode == 0, f"CLI failed: {result.stderr}"
        
        actual = parse_cli_output(result.stdout, is_tokei)
        assert actual is not None, f"Failed to parse output: {result.stdout[:200]}"
        
        assert actual["lines"] == expected["lines"], f'Lines: expected {expected["lines"]}, got {actual["lines"]}'
        assert actual["code"] == expected["code"], f'Code: expected {expected["code"]}, got {actual["code"]}'
        assert actual["comments"] == expected["comments"], f'Comments: expected {expected["comments"]}, got {actual["comments"]}'
        assert actual["blanks"] == expected["blanks"], f'Blanks: expected {expected["blanks"]}, got {actual["blanks"]}'

    def test_codeql(self, tokei_binary, test_data_dir):
        """Test counting codeql.ql: 40 lines, 17 code, 15 comments, 8 blanks"""
        test_file = test_data_dir / "codeql.ql"
        expected = {'lines': 40, 'code': 17, 'comments': 15, 'blanks': 8}
        
        # Determine CLI type and output format
        is_tokei = detect_cli_type(str(tokei_binary))
        
        if is_tokei:
            # tokei uses --output json
            result = tokei_binary.run("--output", "json", str(test_file), capture_output=True, text=True)
        else:
            # scc uses -f json
            result = tokei_binary.run("-f", "json", str(test_file), capture_output=True, text=True)
        
        assert result.returncode == 0, f"CLI failed: {result.stderr}"
        
        actual = parse_cli_output(result.stdout, is_tokei)
        assert actual is not None, f"Failed to parse output: {result.stdout[:200]}"
        
        assert actual["lines"] == expected["lines"], f'Lines: expected {expected["lines"]}, got {actual["lines"]}'
        assert actual["code"] == expected["code"], f'Code: expected {expected["code"]}, got {actual["code"]}'
        assert actual["comments"] == expected["comments"], f'Comments: expected {expected["comments"]}, got {actual["comments"]}'
        assert actual["blanks"] == expected["blanks"], f'Blanks: expected {expected["blanks"]}, got {actual["blanks"]}'

    def test_cogent(self, tokei_binary, test_data_dir):
        """Test counting cogent.cogent: 7 lines, 2 code, 2 comments, 3 blanks"""
        test_file = test_data_dir / "cogent.cogent"
        expected = {'lines': 7, 'code': 2, 'comments': 2, 'blanks': 3}
        
        # Determine CLI type and output format
        is_tokei = detect_cli_type(str(tokei_binary))
        
        if is_tokei:
            # tokei uses --output json
            result = tokei_binary.run("--output", "json", str(test_file), capture_output=True, text=True)
        else:
            # scc uses -f json
            result = tokei_binary.run("-f", "json", str(test_file), capture_output=True, text=True)
        
        assert result.returncode == 0, f"CLI failed: {result.stderr}"
        
        actual = parse_cli_output(result.stdout, is_tokei)
        assert actual is not None, f"Failed to parse output: {result.stdout[:200]}"
        
        assert actual["lines"] == expected["lines"], f'Lines: expected {expected["lines"]}, got {actual["lines"]}'
        assert actual["code"] == expected["code"], f'Code: expected {expected["code"]}, got {actual["code"]}'
        assert actual["comments"] == expected["comments"], f'Comments: expected {expected["comments"]}, got {actual["comments"]}'
        assert actual["blanks"] == expected["blanks"], f'Blanks: expected {expected["blanks"]}, got {actual["blanks"]}'

    def test_cppm(self, tokei_binary, test_data_dir):
        """Test counting cppm.cppm: 46 lines, 37 code, 3 comments, 6 blanks"""
        test_file = test_data_dir / "cppm.cppm"
        expected = {'lines': 46, 'code': 37, 'comments': 3, 'blanks': 6}
        
        # Determine CLI type and output format
        is_tokei = detect_cli_type(str(tokei_binary))
        
        if is_tokei:
            # tokei uses --output json
            result = tokei_binary.run("--output", "json", str(test_file), capture_output=True, text=True)
        else:
            # scc uses -f json
            result = tokei_binary.run("-f", "json", str(test_file), capture_output=True, text=True)
        
        assert result.returncode == 0, f"CLI failed: {result.stderr}"
        
        actual = parse_cli_output(result.stdout, is_tokei)
        assert actual is not None, f"Failed to parse output: {result.stdout[:200]}"
        
        assert actual["lines"] == expected["lines"], f'Lines: expected {expected["lines"]}, got {actual["lines"]}'
        assert actual["code"] == expected["code"], f'Code: expected {expected["code"]}, got {actual["code"]}'
        assert actual["comments"] == expected["comments"], f'Comments: expected {expected["comments"]}, got {actual["comments"]}'
        assert actual["blanks"] == expected["blanks"], f'Blanks: expected {expected["blanks"]}, got {actual["blanks"]}'

    def test_crystal(self, tokei_binary, test_data_dir):
        """Test counting crystal.cr: 20 lines, 14 code, 2 comments, 4 blanks"""
        test_file = test_data_dir / "crystal.cr"
        expected = {'lines': 20, 'code': 14, 'comments': 2, 'blanks': 4}
        
        # Determine CLI type and output format
        is_tokei = detect_cli_type(str(tokei_binary))
        
        if is_tokei:
            # tokei uses --output json
            result = tokei_binary.run("--output", "json", str(test_file), capture_output=True, text=True)
        else:
            # scc uses -f json
            result = tokei_binary.run("-f", "json", str(test_file), capture_output=True, text=True)
        
        assert result.returncode == 0, f"CLI failed: {result.stderr}"
        
        actual = parse_cli_output(result.stdout, is_tokei)
        assert actual is not None, f"Failed to parse output: {result.stdout[:200]}"
        
        assert actual["lines"] == expected["lines"], f'Lines: expected {expected["lines"]}, got {actual["lines"]}'
        assert actual["code"] == expected["code"], f'Code: expected {expected["code"]}, got {actual["code"]}'
        assert actual["comments"] == expected["comments"], f'Comments: expected {expected["comments"]}, got {actual["comments"]}'
        assert actual["blanks"] == expected["blanks"], f'Blanks: expected {expected["blanks"]}, got {actual["blanks"]}'

    def test_cuda(self, tokei_binary, test_data_dir):
        """Test counting cuda.cu: 7 lines, 4 code, 2 comments, 1 blanks"""
        test_file = test_data_dir / "cuda.cu"
        expected = {'lines': 7, 'code': 4, 'comments': 2, 'blanks': 1}
        
        # Determine CLI type and output format
        is_tokei = detect_cli_type(str(tokei_binary))
        
        if is_tokei:
            # tokei uses --output json
            result = tokei_binary.run("--output", "json", str(test_file), capture_output=True, text=True)
        else:
            # scc uses -f json
            result = tokei_binary.run("-f", "json", str(test_file), capture_output=True, text=True)
        
        assert result.returncode == 0, f"CLI failed: {result.stderr}"
        
        actual = parse_cli_output(result.stdout, is_tokei)
        assert actual is not None, f"Failed to parse output: {result.stdout[:200]}"
        
        assert actual["lines"] == expected["lines"], f'Lines: expected {expected["lines"]}, got {actual["lines"]}'
        assert actual["code"] == expected["code"], f'Code: expected {expected["code"]}, got {actual["code"]}'
        assert actual["comments"] == expected["comments"], f'Comments: expected {expected["comments"]}, got {actual["comments"]}'
        assert actual["blanks"] == expected["blanks"], f'Blanks: expected {expected["blanks"]}, got {actual["blanks"]}'

    def test_cue(self, tokei_binary, test_data_dir):
        """Test counting cue.cue: 12 lines, 8 code, 2 comments, 2 blanks"""
        test_file = test_data_dir / "cue.cue"
        expected = {'lines': 12, 'code': 8, 'comments': 2, 'blanks': 2}
        
        # Determine CLI type and output format
        is_tokei = detect_cli_type(str(tokei_binary))
        
        if is_tokei:
            # tokei uses --output json
            result = tokei_binary.run("--output", "json", str(test_file), capture_output=True, text=True)
        else:
            # scc uses -f json
            result = tokei_binary.run("-f", "json", str(test_file), capture_output=True, text=True)
        
        assert result.returncode == 0, f"CLI failed: {result.stderr}"
        
        actual = parse_cli_output(result.stdout, is_tokei)
        assert actual is not None, f"Failed to parse output: {result.stdout[:200]}"
        
        assert actual["lines"] == expected["lines"], f'Lines: expected {expected["lines"]}, got {actual["lines"]}'
        assert actual["code"] == expected["code"], f'Code: expected {expected["code"]}, got {actual["code"]}'
        assert actual["comments"] == expected["comments"], f'Comments: expected {expected["comments"]}, got {actual["comments"]}'
        assert actual["blanks"] == expected["blanks"], f'Blanks: expected {expected["blanks"]}, got {actual["blanks"]}'

    def test_cython(self, tokei_binary, test_data_dir):
        """Test counting cython.pyx: 29 lines, 21 code, 3 comments, 5 blanks"""
        test_file = test_data_dir / "cython.pyx"
        expected = {'lines': 29, 'code': 21, 'comments': 3, 'blanks': 5}
        
        # Determine CLI type and output format
        is_tokei = detect_cli_type(str(tokei_binary))
        
        if is_tokei:
            # tokei uses --output json
            result = tokei_binary.run("--output", "json", str(test_file), capture_output=True, text=True)
        else:
            # scc uses -f json
            result = tokei_binary.run("-f", "json", str(test_file), capture_output=True, text=True)
        
        assert result.returncode == 0, f"CLI failed: {result.stderr}"
        
        actual = parse_cli_output(result.stdout, is_tokei)
        assert actual is not None, f"Failed to parse output: {result.stdout[:200]}"
        
        assert actual["lines"] == expected["lines"], f'Lines: expected {expected["lines"]}, got {actual["lines"]}'
        assert actual["code"] == expected["code"], f'Code: expected {expected["code"]}, got {actual["code"]}'
        assert actual["comments"] == expected["comments"], f'Comments: expected {expected["comments"]}, got {actual["comments"]}'
        assert actual["blanks"] == expected["blanks"], f'Blanks: expected {expected["blanks"]}, got {actual["blanks"]}'

    def test_d(self, tokei_binary, test_data_dir):
        """Test counting d.d: 8 lines, 5 code, 1 comments, 2 blanks"""
        test_file = test_data_dir / "d.d"
        expected = {'lines': 8, 'code': 5, 'comments': 1, 'blanks': 2}
        
        # Determine CLI type and output format
        is_tokei = detect_cli_type(str(tokei_binary))
        
        if is_tokei:
            # tokei uses --output json
            result = tokei_binary.run("--output", "json", str(test_file), capture_output=True, text=True)
        else:
            # scc uses -f json
            result = tokei_binary.run("-f", "json", str(test_file), capture_output=True, text=True)
        
        assert result.returncode == 0, f"CLI failed: {result.stderr}"
        
        actual = parse_cli_output(result.stdout, is_tokei)
        assert actual is not None, f"Failed to parse output: {result.stdout[:200]}"
        
        assert actual["lines"] == expected["lines"], f'Lines: expected {expected["lines"]}, got {actual["lines"]}'
        assert actual["code"] == expected["code"], f'Code: expected {expected["code"]}, got {actual["code"]}'
        assert actual["comments"] == expected["comments"], f'Comments: expected {expected["comments"]}, got {actual["comments"]}'
        assert actual["blanks"] == expected["blanks"], f'Blanks: expected {expected["blanks"]}, got {actual["blanks"]}'

    def test_d2(self, tokei_binary, test_data_dir):
        """Test counting d2.d2: 15 lines, 4 code, 6 comments, 5 blanks"""
        test_file = test_data_dir / "d2.d2"
        expected = {'lines': 15, 'code': 4, 'comments': 6, 'blanks': 5}
        
        # Determine CLI type and output format
        is_tokei = detect_cli_type(str(tokei_binary))
        
        if is_tokei:
            # tokei uses --output json
            result = tokei_binary.run("--output", "json", str(test_file), capture_output=True, text=True)
        else:
            # scc uses -f json
            result = tokei_binary.run("-f", "json", str(test_file), capture_output=True, text=True)
        
        assert result.returncode == 0, f"CLI failed: {result.stderr}"
        
        actual = parse_cli_output(result.stdout, is_tokei)
        assert actual is not None, f"Failed to parse output: {result.stdout[:200]}"
        
        assert actual["lines"] == expected["lines"], f'Lines: expected {expected["lines"]}, got {actual["lines"]}'
        assert actual["code"] == expected["code"], f'Code: expected {expected["code"]}, got {actual["code"]}'
        assert actual["comments"] == expected["comments"], f'Comments: expected {expected["comments"]}, got {actual["comments"]}'
        assert actual["blanks"] == expected["blanks"], f'Blanks: expected {expected["blanks"]}, got {actual["blanks"]}'

    def test_dhall(self, tokei_binary, test_data_dir):
        """Test counting dhall.dhall: 16 lines, 9 code, 5 comments, 2 blanks"""
        test_file = test_data_dir / "dhall.dhall"
        expected = {'lines': 16, 'code': 9, 'comments': 5, 'blanks': 2}
        
        # Determine CLI type and output format
        is_tokei = detect_cli_type(str(tokei_binary))
        
        if is_tokei:
            # tokei uses --output json
            result = tokei_binary.run("--output", "json", str(test_file), capture_output=True, text=True)
        else:
            # scc uses -f json
            result = tokei_binary.run("-f", "json", str(test_file), capture_output=True, text=True)
        
        assert result.returncode == 0, f"CLI failed: {result.stderr}"
        
        actual = parse_cli_output(result.stdout, is_tokei)
        assert actual is not None, f"Failed to parse output: {result.stdout[:200]}"
        
        assert actual["lines"] == expected["lines"], f'Lines: expected {expected["lines"]}, got {actual["lines"]}'
        assert actual["code"] == expected["code"], f'Code: expected {expected["code"]}, got {actual["code"]}'
        assert actual["comments"] == expected["comments"], f'Comments: expected {expected["comments"]}, got {actual["comments"]}'
        assert actual["blanks"] == expected["blanks"], f'Blanks: expected {expected["blanks"]}, got {actual["blanks"]}'

    def test_dreammaker(self, tokei_binary, test_data_dir):
        """Test counting dreammaker.dm: 17 lines, 7 code, 6 comments, 4 blanks"""
        test_file = test_data_dir / "dreammaker.dm"
        expected = {'lines': 17, 'code': 7, 'comments': 6, 'blanks': 4}
        
        # Determine CLI type and output format
        is_tokei = detect_cli_type(str(tokei_binary))
        
        if is_tokei:
            # tokei uses --output json
            result = tokei_binary.run("--output", "json", str(test_file), capture_output=True, text=True)
        else:
            # scc uses -f json
            result = tokei_binary.run("-f", "json", str(test_file), capture_output=True, text=True)
        
        assert result.returncode == 0, f"CLI failed: {result.stderr}"
        
        actual = parse_cli_output(result.stdout, is_tokei)
        assert actual is not None, f"Failed to parse output: {result.stdout[:200]}"
        
        assert actual["lines"] == expected["lines"], f'Lines: expected {expected["lines"]}, got {actual["lines"]}'
        assert actual["code"] == expected["code"], f'Code: expected {expected["code"]}, got {actual["code"]}'
        assert actual["comments"] == expected["comments"], f'Comments: expected {expected["comments"]}, got {actual["comments"]}'
        assert actual["blanks"] == expected["blanks"], f'Blanks: expected {expected["blanks"]}, got {actual["blanks"]}'

    def test_dust(self, tokei_binary, test_data_dir):
        """Test counting dust.dust: 10 lines, 2 code, 5 comments, 3 blanks"""
        test_file = test_data_dir / "dust.dust"
        expected = {'lines': 10, 'code': 2, 'comments': 5, 'blanks': 3}
        
        # Determine CLI type and output format
        is_tokei = detect_cli_type(str(tokei_binary))
        
        if is_tokei:
            # tokei uses --output json
            result = tokei_binary.run("--output", "json", str(test_file), capture_output=True, text=True)
        else:
            # scc uses -f json
            result = tokei_binary.run("-f", "json", str(test_file), capture_output=True, text=True)
        
        assert result.returncode == 0, f"CLI failed: {result.stderr}"
        
        actual = parse_cli_output(result.stdout, is_tokei)
        assert actual is not None, f"Failed to parse output: {result.stdout[:200]}"
        
        assert actual["lines"] == expected["lines"], f'Lines: expected {expected["lines"]}, got {actual["lines"]}'
        assert actual["code"] == expected["code"], f'Code: expected {expected["code"]}, got {actual["code"]}'
        assert actual["comments"] == expected["comments"], f'Comments: expected {expected["comments"]}, got {actual["comments"]}'
        assert actual["blanks"] == expected["blanks"], f'Blanks: expected {expected["blanks"]}, got {actual["blanks"]}'

    def test_ebuild(self, tokei_binary, test_data_dir):
        """Test counting ebuild.ebuild: 16 lines, 9 code, 2 comments, 5 blanks"""
        test_file = test_data_dir / "ebuild.ebuild"
        expected = {'lines': 16, 'code': 9, 'comments': 2, 'blanks': 5}
        
        # Determine CLI type and output format
        is_tokei = detect_cli_type(str(tokei_binary))
        
        if is_tokei:
            # tokei uses --output json
            result = tokei_binary.run("--output", "json", str(test_file), capture_output=True, text=True)
        else:
            # scc uses -f json
            result = tokei_binary.run("-f", "json", str(test_file), capture_output=True, text=True)
        
        assert result.returncode == 0, f"CLI failed: {result.stderr}"
        
        actual = parse_cli_output(result.stdout, is_tokei)
        assert actual is not None, f"Failed to parse output: {result.stdout[:200]}"
        
        assert actual["lines"] == expected["lines"], f'Lines: expected {expected["lines"]}, got {actual["lines"]}'
        assert actual["code"] == expected["code"], f'Code: expected {expected["code"]}, got {actual["code"]}'
        assert actual["comments"] == expected["comments"], f'Comments: expected {expected["comments"]}, got {actual["comments"]}'
        assert actual["blanks"] == expected["blanks"], f'Blanks: expected {expected["blanks"]}, got {actual["blanks"]}'

    def test_edgeql(self, tokei_binary, test_data_dir):
        """Test counting edgeql.edgeql: 28 lines, 21 code, 3 comments, 4 blanks"""
        test_file = test_data_dir / "edgeql.edgeql"
        expected = {'lines': 28, 'code': 21, 'comments': 3, 'blanks': 4}
        
        # Determine CLI type and output format
        is_tokei = detect_cli_type(str(tokei_binary))
        
        if is_tokei:
            # tokei uses --output json
            result = tokei_binary.run("--output", "json", str(test_file), capture_output=True, text=True)
        else:
            # scc uses -f json
            result = tokei_binary.run("-f", "json", str(test_file), capture_output=True, text=True)
        
        assert result.returncode == 0, f"CLI failed: {result.stderr}"
        
        actual = parse_cli_output(result.stdout, is_tokei)
        assert actual is not None, f"Failed to parse output: {result.stdout[:200]}"
        
        assert actual["lines"] == expected["lines"], f'Lines: expected {expected["lines"]}, got {actual["lines"]}'
        assert actual["code"] == expected["code"], f'Code: expected {expected["code"]}, got {actual["code"]}'
        assert actual["comments"] == expected["comments"], f'Comments: expected {expected["comments"]}, got {actual["comments"]}'
        assert actual["blanks"] == expected["blanks"], f'Blanks: expected {expected["blanks"]}, got {actual["blanks"]}'

    def test_edn(self, tokei_binary, test_data_dir):
        """Test counting edn.edn: 11 lines, 6 code, 2 comments, 3 blanks"""
        test_file = test_data_dir / "edn.edn"
        expected = {'lines': 11, 'code': 6, 'comments': 2, 'blanks': 3}
        
        # Determine CLI type and output format
        is_tokei = detect_cli_type(str(tokei_binary))
        
        if is_tokei:
            # tokei uses --output json
            result = tokei_binary.run("--output", "json", str(test_file), capture_output=True, text=True)
        else:
            # scc uses -f json
            result = tokei_binary.run("-f", "json", str(test_file), capture_output=True, text=True)
        
        assert result.returncode == 0, f"CLI failed: {result.stderr}"
        
        actual = parse_cli_output(result.stdout, is_tokei)
        assert actual is not None, f"Failed to parse output: {result.stdout[:200]}"
        
        assert actual["lines"] == expected["lines"], f'Lines: expected {expected["lines"]}, got {actual["lines"]}'
        assert actual["code"] == expected["code"], f'Code: expected {expected["code"]}, got {actual["code"]}'
        assert actual["comments"] == expected["comments"], f'Comments: expected {expected["comments"]}, got {actual["comments"]}'
        assert actual["blanks"] == expected["blanks"], f'Blanks: expected {expected["blanks"]}, got {actual["blanks"]}'

    def test_eight(self, tokei_binary, test_data_dir):
        """Test counting eight.8th: 22 lines, 9 code, 8 comments, 5 blanks"""
        test_file = test_data_dir / "eight.8th"
        expected = {'lines': 22, 'code': 9, 'comments': 8, 'blanks': 5}
        
        # Determine CLI type and output format
        is_tokei = detect_cli_type(str(tokei_binary))
        
        if is_tokei:
            # tokei uses --output json
            result = tokei_binary.run("--output", "json", str(test_file), capture_output=True, text=True)
        else:
            # scc uses -f json
            result = tokei_binary.run("-f", "json", str(test_file), capture_output=True, text=True)
        
        assert result.returncode == 0, f"CLI failed: {result.stderr}"
        
        actual = parse_cli_output(result.stdout, is_tokei)
        assert actual is not None, f"Failed to parse output: {result.stdout[:200]}"
        
        assert actual["lines"] == expected["lines"], f'Lines: expected {expected["lines"]}, got {actual["lines"]}'
        assert actual["code"] == expected["code"], f'Code: expected {expected["code"]}, got {actual["code"]}'
        assert actual["comments"] == expected["comments"], f'Comments: expected {expected["comments"]}, got {actual["comments"]}'
        assert actual["blanks"] == expected["blanks"], f'Blanks: expected {expected["blanks"]}, got {actual["blanks"]}'

    def test_emacs_dev_env(self, tokei_binary, test_data_dir):
        """Test counting emacs_dev_env.ede: 16 lines, 6 code, 7 comments, 3 blanks"""
        test_file = test_data_dir / "emacs_dev_env.ede"
        expected = {'lines': 16, 'code': 6, 'comments': 7, 'blanks': 3}
        
        # Determine CLI type and output format
        is_tokei = detect_cli_type(str(tokei_binary))
        
        if is_tokei:
            # tokei uses --output json
            result = tokei_binary.run("--output", "json", str(test_file), capture_output=True, text=True)
        else:
            # scc uses -f json
            result = tokei_binary.run("-f", "json", str(test_file), capture_output=True, text=True)
        
        assert result.returncode == 0, f"CLI failed: {result.stderr}"
        
        actual = parse_cli_output(result.stdout, is_tokei)
        assert actual is not None, f"Failed to parse output: {result.stdout[:200]}"
        
        assert actual["lines"] == expected["lines"], f'Lines: expected {expected["lines"]}, got {actual["lines"]}'
        assert actual["code"] == expected["code"], f'Code: expected {expected["code"]}, got {actual["code"]}'
        assert actual["comments"] == expected["comments"], f'Comments: expected {expected["comments"]}, got {actual["comments"]}'
        assert actual["blanks"] == expected["blanks"], f'Blanks: expected {expected["blanks"]}, got {actual["blanks"]}'

    def test_emacs_lisp(self, tokei_binary, test_data_dir):
        """Test counting emacs_lisp.el: 21 lines, 11 code, 6 comments, 4 blanks"""
        test_file = test_data_dir / "emacs_lisp.el"
        expected = {'lines': 21, 'code': 11, 'comments': 6, 'blanks': 4}
        
        # Determine CLI type and output format
        is_tokei = detect_cli_type(str(tokei_binary))
        
        if is_tokei:
            # tokei uses --output json
            result = tokei_binary.run("--output", "json", str(test_file), capture_output=True, text=True)
        else:
            # scc uses -f json
            result = tokei_binary.run("-f", "json", str(test_file), capture_output=True, text=True)
        
        assert result.returncode == 0, f"CLI failed: {result.stderr}"
        
        actual = parse_cli_output(result.stdout, is_tokei)
        assert actual is not None, f"Failed to parse output: {result.stdout[:200]}"
        
        assert actual["lines"] == expected["lines"], f'Lines: expected {expected["lines"]}, got {actual["lines"]}'
        assert actual["code"] == expected["code"], f'Code: expected {expected["code"]}, got {actual["code"]}'
        assert actual["comments"] == expected["comments"], f'Comments: expected {expected["comments"]}, got {actual["comments"]}'
        assert actual["blanks"] == expected["blanks"], f'Blanks: expected {expected["blanks"]}, got {actual["blanks"]}'

    def test_emojicode(self, tokei_binary, test_data_dir):
        """Test counting emojicode.🍇: 24 lines, 10 code, 10 comments, 4 blanks"""
        test_file = test_data_dir / "emojicode.🍇"
        expected = {'lines': 24, 'code': 10, 'comments': 10, 'blanks': 4}
        
        # Determine CLI type and output format
        is_tokei = detect_cli_type(str(tokei_binary))
        
        if is_tokei:
            # tokei uses --output json
            result = tokei_binary.run("--output", "json", str(test_file), capture_output=True, text=True)
        else:
            # scc uses -f json
            result = tokei_binary.run("-f", "json", str(test_file), capture_output=True, text=True)
        
        assert result.returncode == 0, f"CLI failed: {result.stderr}"
        
        actual = parse_cli_output(result.stdout, is_tokei)
        assert actual is not None, f"Failed to parse output: {result.stdout[:200]}"
        
        assert actual["lines"] == expected["lines"], f'Lines: expected {expected["lines"]}, got {actual["lines"]}'
        assert actual["code"] == expected["code"], f'Code: expected {expected["code"]}, got {actual["code"]}'
        assert actual["comments"] == expected["comments"], f'Comments: expected {expected["comments"]}, got {actual["comments"]}'
        assert actual["blanks"] == expected["blanks"], f'Blanks: expected {expected["blanks"]}, got {actual["blanks"]}'

    def test_esdl(self, tokei_binary, test_data_dir):
        """Test counting esdl.esdl: 20 lines, 13 code, 4 comments, 3 blanks"""
        test_file = test_data_dir / "esdl.esdl"
        expected = {'lines': 20, 'code': 13, 'comments': 4, 'blanks': 3}
        
        # Determine CLI type and output format
        is_tokei = detect_cli_type(str(tokei_binary))
        
        if is_tokei:
            # tokei uses --output json
            result = tokei_binary.run("--output", "json", str(test_file), capture_output=True, text=True)
        else:
            # scc uses -f json
            result = tokei_binary.run("-f", "json", str(test_file), capture_output=True, text=True)
        
        assert result.returncode == 0, f"CLI failed: {result.stderr}"
        
        actual = parse_cli_output(result.stdout, is_tokei)
        assert actual is not None, f"Failed to parse output: {result.stdout[:200]}"
        
        assert actual["lines"] == expected["lines"], f'Lines: expected {expected["lines"]}, got {actual["lines"]}'
        assert actual["code"] == expected["code"], f'Code: expected {expected["code"]}, got {actual["code"]}'
        assert actual["comments"] == expected["comments"], f'Comments: expected {expected["comments"]}, got {actual["comments"]}'
        assert actual["blanks"] == expected["blanks"], f'Blanks: expected {expected["blanks"]}, got {actual["blanks"]}'

    def test_example(self, tokei_binary, test_data_dir):
        """Test counting example.umpl: 68 lines, 58 code, 2 comments, 8 blanks"""
        test_file = test_data_dir / "example.umpl"
        expected = {'lines': 68, 'code': 58, 'comments': 2, 'blanks': 8}
        
        # Determine CLI type and output format
        is_tokei = detect_cli_type(str(tokei_binary))
        
        if is_tokei:
            # tokei uses --output json
            result = tokei_binary.run("--output", "json", str(test_file), capture_output=True, text=True)
        else:
            # scc uses -f json
            result = tokei_binary.run("-f", "json", str(test_file), capture_output=True, text=True)
        
        assert result.returncode == 0, f"CLI failed: {result.stderr}"
        
        actual = parse_cli_output(result.stdout, is_tokei)
        assert actual is not None, f"Failed to parse output: {result.stdout[:200]}"
        
        assert actual["lines"] == expected["lines"], f'Lines: expected {expected["lines"]}, got {actual["lines"]}'
        assert actual["code"] == expected["code"], f'Code: expected {expected["code"]}, got {actual["code"]}'
        assert actual["comments"] == expected["comments"], f'Comments: expected {expected["comments"]}, got {actual["comments"]}'
        assert actual["blanks"] == expected["blanks"], f'Blanks: expected {expected["blanks"]}, got {actual["blanks"]}'

    def test_factor(self, tokei_binary, test_data_dir):
        """Test counting factor.factor: 14 lines, 5 code, 6 comments, 3 blanks"""
        test_file = test_data_dir / "factor.factor"
        expected = {'lines': 14, 'code': 5, 'comments': 6, 'blanks': 3}
        
        # Determine CLI type and output format
        is_tokei = detect_cli_type(str(tokei_binary))
        
        if is_tokei:
            # tokei uses --output json
            result = tokei_binary.run("--output", "json", str(test_file), capture_output=True, text=True)
        else:
            # scc uses -f json
            result = tokei_binary.run("-f", "json", str(test_file), capture_output=True, text=True)
        
        assert result.returncode == 0, f"CLI failed: {result.stderr}"
        
        actual = parse_cli_output(result.stdout, is_tokei)
        assert actual is not None, f"Failed to parse output: {result.stdout[:200]}"
        
        assert actual["lines"] == expected["lines"], f'Lines: expected {expected["lines"]}, got {actual["lines"]}'
        assert actual["code"] == expected["code"], f'Code: expected {expected["code"]}, got {actual["code"]}'
        assert actual["comments"] == expected["comments"], f'Comments: expected {expected["comments"]}, got {actual["comments"]}'
        assert actual["blanks"] == expected["blanks"], f'Blanks: expected {expected["blanks"]}, got {actual["blanks"]}'

    def test_fennel(self, tokei_binary, test_data_dir):
        """Test counting fennel.fnl: 18 lines, 8 code, 5 comments, 5 blanks"""
        test_file = test_data_dir / "fennel.fnl"
        expected = {'lines': 18, 'code': 8, 'comments': 5, 'blanks': 5}
        
        # Determine CLI type and output format
        is_tokei = detect_cli_type(str(tokei_binary))
        
        if is_tokei:
            # tokei uses --output json
            result = tokei_binary.run("--output", "json", str(test_file), capture_output=True, text=True)
        else:
            # scc uses -f json
            result = tokei_binary.run("-f", "json", str(test_file), capture_output=True, text=True)
        
        assert result.returncode == 0, f"CLI failed: {result.stderr}"
        
        actual = parse_cli_output(result.stdout, is_tokei)
        assert actual is not None, f"Failed to parse output: {result.stdout[:200]}"
        
        assert actual["lines"] == expected["lines"], f'Lines: expected {expected["lines"]}, got {actual["lines"]}'
        assert actual["code"] == expected["code"], f'Code: expected {expected["code"]}, got {actual["code"]}'
        assert actual["comments"] == expected["comments"], f'Comments: expected {expected["comments"]}, got {actual["comments"]}'
        assert actual["blanks"] == expected["blanks"], f'Blanks: expected {expected["blanks"]}, got {actual["blanks"]}'

    def test_flatbuffers(self, tokei_binary, test_data_dir):
        """Test counting flatbuffers.fbs: 34 lines, 21 code, 6 comments, 7 blanks"""
        test_file = test_data_dir / "flatbuffers.fbs"
        expected = {'lines': 34, 'code': 21, 'comments': 6, 'blanks': 7}
        
        # Determine CLI type and output format
        is_tokei = detect_cli_type(str(tokei_binary))
        
        if is_tokei:
            # tokei uses --output json
            result = tokei_binary.run("--output", "json", str(test_file), capture_output=True, text=True)
        else:
            # scc uses -f json
            result = tokei_binary.run("-f", "json", str(test_file), capture_output=True, text=True)
        
        assert result.returncode == 0, f"CLI failed: {result.stderr}"
        
        actual = parse_cli_output(result.stdout, is_tokei)
        assert actual is not None, f"Failed to parse output: {result.stdout[:200]}"
        
        assert actual["lines"] == expected["lines"], f'Lines: expected {expected["lines"]}, got {actual["lines"]}'
        assert actual["code"] == expected["code"], f'Code: expected {expected["code"]}, got {actual["code"]}'
        assert actual["comments"] == expected["comments"], f'Comments: expected {expected["comments"]}, got {actual["comments"]}'
        assert actual["blanks"] == expected["blanks"], f'Blanks: expected {expected["blanks"]}, got {actual["blanks"]}'

    def test_forgecfg(self, tokei_binary, test_data_dir):
        """Test counting forgecfg.cfg: 79 lines, 20 code, 40 comments, 19 blanks"""
        test_file = test_data_dir / "forgecfg.cfg"
        expected = {'lines': 79, 'code': 20, 'comments': 40, 'blanks': 19}
        
        # Determine CLI type and output format
        is_tokei = detect_cli_type(str(tokei_binary))
        
        if is_tokei:
            # tokei uses --output json
            result = tokei_binary.run("--output", "json", str(test_file), capture_output=True, text=True)
        else:
            # scc uses -f json
            result = tokei_binary.run("-f", "json", str(test_file), capture_output=True, text=True)
        
        assert result.returncode == 0, f"CLI failed: {result.stderr}"
        
        actual = parse_cli_output(result.stdout, is_tokei)
        assert actual is not None, f"Failed to parse output: {result.stdout[:200]}"
        
        assert actual["lines"] == expected["lines"], f'Lines: expected {expected["lines"]}, got {actual["lines"]}'
        assert actual["code"] == expected["code"], f'Code: expected {expected["code"]}, got {actual["code"]}'
        assert actual["comments"] == expected["comments"], f'Comments: expected {expected["comments"]}, got {actual["comments"]}'
        assert actual["blanks"] == expected["blanks"], f'Blanks: expected {expected["blanks"]}, got {actual["blanks"]}'

    def test_fsharp(self, tokei_binary, test_data_dir):
        """Test counting fsharp.fs: 15 lines, 6 code, 5 comments, 4 blanks"""
        test_file = test_data_dir / "fsharp.fs"
        expected = {'lines': 15, 'code': 6, 'comments': 5, 'blanks': 4}
        
        # Determine CLI type and output format
        is_tokei = detect_cli_type(str(tokei_binary))
        
        if is_tokei:
            # tokei uses --output json
            result = tokei_binary.run("--output", "json", str(test_file), capture_output=True, text=True)
        else:
            # scc uses -f json
            result = tokei_binary.run("-f", "json", str(test_file), capture_output=True, text=True)
        
        assert result.returncode == 0, f"CLI failed: {result.stderr}"
        
        actual = parse_cli_output(result.stdout, is_tokei)
        assert actual is not None, f"Failed to parse output: {result.stdout[:200]}"
        
        assert actual["lines"] == expected["lines"], f'Lines: expected {expected["lines"]}, got {actual["lines"]}'
        assert actual["code"] == expected["code"], f'Code: expected {expected["code"]}, got {actual["code"]}'
        assert actual["comments"] == expected["comments"], f'Comments: expected {expected["comments"]}, got {actual["comments"]}'
        assert actual["blanks"] == expected["blanks"], f'Blanks: expected {expected["blanks"]}, got {actual["blanks"]}'

    def test_fstar(self, tokei_binary, test_data_dir):
        """Test counting fstar.fst: 11 lines, 3 code, 5 comments, 3 blanks"""
        test_file = test_data_dir / "fstar.fst"
        expected = {'lines': 11, 'code': 3, 'comments': 5, 'blanks': 3}
        
        # Determine CLI type and output format
        is_tokei = detect_cli_type(str(tokei_binary))
        
        if is_tokei:
            # tokei uses --output json
            result = tokei_binary.run("--output", "json", str(test_file), capture_output=True, text=True)
        else:
            # scc uses -f json
            result = tokei_binary.run("-f", "json", str(test_file), capture_output=True, text=True)
        
        assert result.returncode == 0, f"CLI failed: {result.stderr}"
        
        actual = parse_cli_output(result.stdout, is_tokei)
        assert actual is not None, f"Failed to parse output: {result.stdout[:200]}"
        
        assert actual["lines"] == expected["lines"], f'Lines: expected {expected["lines"]}, got {actual["lines"]}'
        assert actual["code"] == expected["code"], f'Code: expected {expected["code"]}, got {actual["code"]}'
        assert actual["comments"] == expected["comments"], f'Comments: expected {expected["comments"]}, got {actual["comments"]}'
        assert actual["blanks"] == expected["blanks"], f'Blanks: expected {expected["blanks"]}, got {actual["blanks"]}'

    def test_ftl(self, tokei_binary, test_data_dir):
        """Test counting ftl.ftl: 10 lines, 5 code, 3 comments, 2 blanks"""
        test_file = test_data_dir / "ftl.ftl"
        expected = {'lines': 10, 'code': 5, 'comments': 3, 'blanks': 2}
        
        # Determine CLI type and output format
        is_tokei = detect_cli_type(str(tokei_binary))
        
        if is_tokei:
            # tokei uses --output json
            result = tokei_binary.run("--output", "json", str(test_file), capture_output=True, text=True)
        else:
            # scc uses -f json
            result = tokei_binary.run("-f", "json", str(test_file), capture_output=True, text=True)
        
        assert result.returncode == 0, f"CLI failed: {result.stderr}"
        
        actual = parse_cli_output(result.stdout, is_tokei)
        assert actual is not None, f"Failed to parse output: {result.stdout[:200]}"
        
        assert actual["lines"] == expected["lines"], f'Lines: expected {expected["lines"]}, got {actual["lines"]}'
        assert actual["code"] == expected["code"], f'Code: expected {expected["code"]}, got {actual["code"]}'
        assert actual["comments"] == expected["comments"], f'Comments: expected {expected["comments"]}, got {actual["comments"]}'
        assert actual["blanks"] == expected["blanks"], f'Blanks: expected {expected["blanks"]}, got {actual["blanks"]}'

    def test_futhark(self, tokei_binary, test_data_dir):
        """Test counting futhark.fut: 8 lines, 2 code, 3 comments, 3 blanks"""
        test_file = test_data_dir / "futhark.fut"
        expected = {'lines': 8, 'code': 2, 'comments': 3, 'blanks': 3}
        
        # Determine CLI type and output format
        is_tokei = detect_cli_type(str(tokei_binary))
        
        if is_tokei:
            # tokei uses --output json
            result = tokei_binary.run("--output", "json", str(test_file), capture_output=True, text=True)
        else:
            # scc uses -f json
            result = tokei_binary.run("-f", "json", str(test_file), capture_output=True, text=True)
        
        assert result.returncode == 0, f"CLI failed: {result.stderr}"
        
        actual = parse_cli_output(result.stdout, is_tokei)
        assert actual is not None, f"Failed to parse output: {result.stdout[:200]}"
        
        assert actual["lines"] == expected["lines"], f'Lines: expected {expected["lines"]}, got {actual["lines"]}'
        assert actual["code"] == expected["code"], f'Code: expected {expected["code"]}, got {actual["code"]}'
        assert actual["comments"] == expected["comments"], f'Comments: expected {expected["comments"]}, got {actual["comments"]}'
        assert actual["blanks"] == expected["blanks"], f'Blanks: expected {expected["blanks"]}, got {actual["blanks"]}'

    def test_gas(self, tokei_binary, test_data_dir):
        """Test counting gas.S: 67 lines, 46 code, 10 comments, 11 blanks"""
        test_file = test_data_dir / "gas.S"
        expected = {'lines': 67, 'code': 46, 'comments': 10, 'blanks': 11}
        
        # Determine CLI type and output format
        is_tokei = detect_cli_type(str(tokei_binary))
        
        if is_tokei:
            # tokei uses --output json
            result = tokei_binary.run("--output", "json", str(test_file), capture_output=True, text=True)
        else:
            # scc uses -f json
            result = tokei_binary.run("-f", "json", str(test_file), capture_output=True, text=True)
        
        assert result.returncode == 0, f"CLI failed: {result.stderr}"
        
        actual = parse_cli_output(result.stdout, is_tokei)
        assert actual is not None, f"Failed to parse output: {result.stdout[:200]}"
        
        assert actual["lines"] == expected["lines"], f'Lines: expected {expected["lines"]}, got {actual["lines"]}'
        assert actual["code"] == expected["code"], f'Code: expected {expected["code"]}, got {actual["code"]}'
        assert actual["comments"] == expected["comments"], f'Comments: expected {expected["comments"]}, got {actual["comments"]}'
        assert actual["blanks"] == expected["blanks"], f'Blanks: expected {expected["blanks"]}, got {actual["blanks"]}'

    def test_gdb(self, tokei_binary, test_data_dir):
        """Test counting gdb.gdb: 15 lines, 7 code, 5 comments, 3 blanks"""
        test_file = test_data_dir / "gdb.gdb"
        expected = {'lines': 15, 'code': 7, 'comments': 5, 'blanks': 3}
        
        # Determine CLI type and output format
        is_tokei = detect_cli_type(str(tokei_binary))
        
        if is_tokei:
            # tokei uses --output json
            result = tokei_binary.run("--output", "json", str(test_file), capture_output=True, text=True)
        else:
            # scc uses -f json
            result = tokei_binary.run("-f", "json", str(test_file), capture_output=True, text=True)
        
        assert result.returncode == 0, f"CLI failed: {result.stderr}"
        
        actual = parse_cli_output(result.stdout, is_tokei)
        assert actual is not None, f"Failed to parse output: {result.stdout[:200]}"
        
        assert actual["lines"] == expected["lines"], f'Lines: expected {expected["lines"]}, got {actual["lines"]}'
        assert actual["code"] == expected["code"], f'Code: expected {expected["code"]}, got {actual["code"]}'
        assert actual["comments"] == expected["comments"], f'Comments: expected {expected["comments"]}, got {actual["comments"]}'
        assert actual["blanks"] == expected["blanks"], f'Blanks: expected {expected["blanks"]}, got {actual["blanks"]}'

    def test_gdshader(self, tokei_binary, test_data_dir):
        """Test counting gdshader.gdshader: 24 lines, 6 code, 13 comments, 5 blanks"""
        test_file = test_data_dir / "gdshader.gdshader"
        expected = {'lines': 24, 'code': 6, 'comments': 13, 'blanks': 5}
        
        # Determine CLI type and output format
        is_tokei = detect_cli_type(str(tokei_binary))
        
        if is_tokei:
            # tokei uses --output json
            result = tokei_binary.run("--output", "json", str(test_file), capture_output=True, text=True)
        else:
            # scc uses -f json
            result = tokei_binary.run("-f", "json", str(test_file), capture_output=True, text=True)
        
        assert result.returncode == 0, f"CLI failed: {result.stderr}"
        
        actual = parse_cli_output(result.stdout, is_tokei)
        assert actual is not None, f"Failed to parse output: {result.stdout[:200]}"
        
        assert actual["lines"] == expected["lines"], f'Lines: expected {expected["lines"]}, got {actual["lines"]}'
        assert actual["code"] == expected["code"], f'Code: expected {expected["code"]}, got {actual["code"]}'
        assert actual["comments"] == expected["comments"], f'Comments: expected {expected["comments"]}, got {actual["comments"]}'
        assert actual["blanks"] == expected["blanks"], f'Blanks: expected {expected["blanks"]}, got {actual["blanks"]}'

    def test_gherkin(self, tokei_binary, test_data_dir):
        """Test counting gherkin.feature: 13 lines, 8 code, 3 comments, 2 blanks"""
        test_file = test_data_dir / "gherkin.feature"
        expected = {'lines': 13, 'code': 8, 'comments': 3, 'blanks': 2}
        
        # Determine CLI type and output format
        is_tokei = detect_cli_type(str(tokei_binary))
        
        if is_tokei:
            # tokei uses --output json
            result = tokei_binary.run("--output", "json", str(test_file), capture_output=True, text=True)
        else:
            # scc uses -f json
            result = tokei_binary.run("-f", "json", str(test_file), capture_output=True, text=True)
        
        assert result.returncode == 0, f"CLI failed: {result.stderr}"
        
        actual = parse_cli_output(result.stdout, is_tokei)
        assert actual is not None, f"Failed to parse output: {result.stdout[:200]}"
        
        assert actual["lines"] == expected["lines"], f'Lines: expected {expected["lines"]}, got {actual["lines"]}'
        assert actual["code"] == expected["code"], f'Code: expected {expected["code"]}, got {actual["code"]}'
        assert actual["comments"] == expected["comments"], f'Comments: expected {expected["comments"]}, got {actual["comments"]}'
        assert actual["blanks"] == expected["blanks"], f'Blanks: expected {expected["blanks"]}, got {actual["blanks"]}'

    def test_gleam(self, tokei_binary, test_data_dir):
        """Test counting gleam.gleam: 34 lines, 24 code, 4 comments, 6 blanks"""
        test_file = test_data_dir / "gleam.gleam"
        expected = {'lines': 34, 'code': 24, 'comments': 4, 'blanks': 6}
        
        # Determine CLI type and output format
        is_tokei = detect_cli_type(str(tokei_binary))
        
        if is_tokei:
            # tokei uses --output json
            result = tokei_binary.run("--output", "json", str(test_file), capture_output=True, text=True)
        else:
            # scc uses -f json
            result = tokei_binary.run("-f", "json", str(test_file), capture_output=True, text=True)
        
        assert result.returncode == 0, f"CLI failed: {result.stderr}"
        
        actual = parse_cli_output(result.stdout, is_tokei)
        assert actual is not None, f"Failed to parse output: {result.stdout[:200]}"
        
        assert actual["lines"] == expected["lines"], f'Lines: expected {expected["lines"]}, got {actual["lines"]}'
        assert actual["code"] == expected["code"], f'Code: expected {expected["code"]}, got {actual["code"]}'
        assert actual["comments"] == expected["comments"], f'Comments: expected {expected["comments"]}, got {actual["comments"]}'
        assert actual["blanks"] == expected["blanks"], f'Blanks: expected {expected["blanks"]}, got {actual["blanks"]}'

    def test_glimmer_js(self, tokei_binary, test_data_dir):
        """Test counting glimmer_js.gjs: 27 lines, 18 code, 6 comments, 3 blanks"""
        test_file = test_data_dir / "glimmer_js.gjs"
        expected = {'lines': 27, 'code': 18, 'comments': 6, 'blanks': 3}
        
        # Determine CLI type and output format
        is_tokei = detect_cli_type(str(tokei_binary))
        
        if is_tokei:
            # tokei uses --output json
            result = tokei_binary.run("--output", "json", str(test_file), capture_output=True, text=True)
        else:
            # scc uses -f json
            result = tokei_binary.run("-f", "json", str(test_file), capture_output=True, text=True)
        
        assert result.returncode == 0, f"CLI failed: {result.stderr}"
        
        actual = parse_cli_output(result.stdout, is_tokei)
        assert actual is not None, f"Failed to parse output: {result.stdout[:200]}"
        
        assert actual["lines"] == expected["lines"], f'Lines: expected {expected["lines"]}, got {actual["lines"]}'
        assert actual["code"] == expected["code"], f'Code: expected {expected["code"]}, got {actual["code"]}'
        assert actual["comments"] == expected["comments"], f'Comments: expected {expected["comments"]}, got {actual["comments"]}'
        assert actual["blanks"] == expected["blanks"], f'Blanks: expected {expected["blanks"]}, got {actual["blanks"]}'

    def test_glimmer_ts(self, tokei_binary, test_data_dir):
        """Test counting glimmer_ts.gts: 18 lines, 10 code, 6 comments, 2 blanks"""
        test_file = test_data_dir / "glimmer_ts.gts"
        expected = {'lines': 18, 'code': 10, 'comments': 6, 'blanks': 2}
        
        # Determine CLI type and output format
        is_tokei = detect_cli_type(str(tokei_binary))
        
        if is_tokei:
            # tokei uses --output json
            result = tokei_binary.run("--output", "json", str(test_file), capture_output=True, text=True)
        else:
            # scc uses -f json
            result = tokei_binary.run("-f", "json", str(test_file), capture_output=True, text=True)
        
        assert result.returncode == 0, f"CLI failed: {result.stderr}"
        
        actual = parse_cli_output(result.stdout, is_tokei)
        assert actual is not None, f"Failed to parse output: {result.stdout[:200]}"
        
        assert actual["lines"] == expected["lines"], f'Lines: expected {expected["lines"]}, got {actual["lines"]}'
        assert actual["code"] == expected["code"], f'Code: expected {expected["code"]}, got {actual["code"]}'
        assert actual["comments"] == expected["comments"], f'Comments: expected {expected["comments"]}, got {actual["comments"]}'
        assert actual["blanks"] == expected["blanks"], f'Blanks: expected {expected["blanks"]}, got {actual["blanks"]}'

    def test_gml(self, tokei_binary, test_data_dir):
        """Test counting gml.gml: 17 lines, 5 code, 9 comments, 3 blanks"""
        test_file = test_data_dir / "gml.gml"
        expected = {'lines': 17, 'code': 5, 'comments': 9, 'blanks': 3}
        
        # Determine CLI type and output format
        is_tokei = detect_cli_type(str(tokei_binary))
        
        if is_tokei:
            # tokei uses --output json
            result = tokei_binary.run("--output", "json", str(test_file), capture_output=True, text=True)
        else:
            # scc uses -f json
            result = tokei_binary.run("-f", "json", str(test_file), capture_output=True, text=True)
        
        assert result.returncode == 0, f"CLI failed: {result.stderr}"
        
        actual = parse_cli_output(result.stdout, is_tokei)
        assert actual is not None, f"Failed to parse output: {result.stdout[:200]}"
        
        assert actual["lines"] == expected["lines"], f'Lines: expected {expected["lines"]}, got {actual["lines"]}'
        assert actual["code"] == expected["code"], f'Code: expected {expected["code"]}, got {actual["code"]}'
        assert actual["comments"] == expected["comments"], f'Comments: expected {expected["comments"]}, got {actual["comments"]}'
        assert actual["blanks"] == expected["blanks"], f'Blanks: expected {expected["blanks"]}, got {actual["blanks"]}'

    def test_gohtml(self, tokei_binary, test_data_dir):
        """Test counting gohtml.gohtml: 41 lines, 20 code, 14 comments, 7 blanks"""
        test_file = test_data_dir / "gohtml.gohtml"
        expected = {'lines': 41, 'code': 20, 'comments': 14, 'blanks': 7}
        
        # Determine CLI type and output format
        is_tokei = detect_cli_type(str(tokei_binary))
        
        if is_tokei:
            # tokei uses --output json
            result = tokei_binary.run("--output", "json", str(test_file), capture_output=True, text=True)
        else:
            # scc uses -f json
            result = tokei_binary.run("-f", "json", str(test_file), capture_output=True, text=True)
        
        assert result.returncode == 0, f"CLI failed: {result.stderr}"
        
        actual = parse_cli_output(result.stdout, is_tokei)
        assert actual is not None, f"Failed to parse output: {result.stdout[:200]}"
        
        assert actual["lines"] == expected["lines"], f'Lines: expected {expected["lines"]}, got {actual["lines"]}'
        assert actual["code"] == expected["code"], f'Code: expected {expected["code"]}, got {actual["code"]}'
        assert actual["comments"] == expected["comments"], f'Comments: expected {expected["comments"]}, got {actual["comments"]}'
        assert actual["blanks"] == expected["blanks"], f'Blanks: expected {expected["blanks"]}, got {actual["blanks"]}'

    def test_graphql(self, tokei_binary, test_data_dir):
        """Test counting graphql.gql: 89 lines, 71 code, 3 comments, 15 blanks"""
        test_file = test_data_dir / "graphql.gql"
        expected = {'lines': 89, 'code': 71, 'comments': 3, 'blanks': 15}
        
        # Determine CLI type and output format
        is_tokei = detect_cli_type(str(tokei_binary))
        
        if is_tokei:
            # tokei uses --output json
            result = tokei_binary.run("--output", "json", str(test_file), capture_output=True, text=True)
        else:
            # scc uses -f json
            result = tokei_binary.run("-f", "json", str(test_file), capture_output=True, text=True)
        
        assert result.returncode == 0, f"CLI failed: {result.stderr}"
        
        actual = parse_cli_output(result.stdout, is_tokei)
        assert actual is not None, f"Failed to parse output: {result.stdout[:200]}"
        
        assert actual["lines"] == expected["lines"], f'Lines: expected {expected["lines"]}, got {actual["lines"]}'
        assert actual["code"] == expected["code"], f'Code: expected {expected["code"]}, got {actual["code"]}'
        assert actual["comments"] == expected["comments"], f'Comments: expected {expected["comments"]}, got {actual["comments"]}'
        assert actual["blanks"] == expected["blanks"], f'Blanks: expected {expected["blanks"]}, got {actual["blanks"]}'

    def test_gwion(self, tokei_binary, test_data_dir):
        """Test counting gwion.gw: 10 lines, 8 code, 1 comments, 1 blanks"""
        test_file = test_data_dir / "gwion.gw"
        expected = {'lines': 10, 'code': 8, 'comments': 1, 'blanks': 1}
        
        # Determine CLI type and output format
        is_tokei = detect_cli_type(str(tokei_binary))
        
        if is_tokei:
            # tokei uses --output json
            result = tokei_binary.run("--output", "json", str(test_file), capture_output=True, text=True)
        else:
            # scc uses -f json
            result = tokei_binary.run("-f", "json", str(test_file), capture_output=True, text=True)
        
        assert result.returncode == 0, f"CLI failed: {result.stderr}"
        
        actual = parse_cli_output(result.stdout, is_tokei)
        assert actual is not None, f"Failed to parse output: {result.stdout[:200]}"
        
        assert actual["lines"] == expected["lines"], f'Lines: expected {expected["lines"]}, got {actual["lines"]}'
        assert actual["code"] == expected["code"], f'Code: expected {expected["code"]}, got {actual["code"]}'
        assert actual["comments"] == expected["comments"], f'Comments: expected {expected["comments"]}, got {actual["comments"]}'
        assert actual["blanks"] == expected["blanks"], f'Blanks: expected {expected["blanks"]}, got {actual["blanks"]}'

    def test_haml(self, tokei_binary, test_data_dir):
        """Test counting haml.haml: 18 lines, 11 code, 2 comments, 5 blanks"""
        test_file = test_data_dir / "haml.haml"
        expected = {'lines': 18, 'code': 11, 'comments': 2, 'blanks': 5}
        
        # Determine CLI type and output format
        is_tokei = detect_cli_type(str(tokei_binary))
        
        if is_tokei:
            # tokei uses --output json
            result = tokei_binary.run("--output", "json", str(test_file), capture_output=True, text=True)
        else:
            # scc uses -f json
            result = tokei_binary.run("-f", "json", str(test_file), capture_output=True, text=True)
        
        assert result.returncode == 0, f"CLI failed: {result.stderr}"
        
        actual = parse_cli_output(result.stdout, is_tokei)
        assert actual is not None, f"Failed to parse output: {result.stdout[:200]}"
        
        assert actual["lines"] == expected["lines"], f'Lines: expected {expected["lines"]}, got {actual["lines"]}'
        assert actual["code"] == expected["code"], f'Code: expected {expected["code"]}, got {actual["code"]}'
        assert actual["comments"] == expected["comments"], f'Comments: expected {expected["comments"]}, got {actual["comments"]}'
        assert actual["blanks"] == expected["blanks"], f'Blanks: expected {expected["blanks"]}, got {actual["blanks"]}'

    def test_hcl(self, tokei_binary, test_data_dir):
        """Test counting hcl.tf: 22 lines, 11 code, 7 comments, 4 blanks"""
        test_file = test_data_dir / "hcl.tf"
        expected = {'lines': 22, 'code': 11, 'comments': 7, 'blanks': 4}
        
        # Determine CLI type and output format
        is_tokei = detect_cli_type(str(tokei_binary))
        
        if is_tokei:
            # tokei uses --output json
            result = tokei_binary.run("--output", "json", str(test_file), capture_output=True, text=True)
        else:
            # scc uses -f json
            result = tokei_binary.run("-f", "json", str(test_file), capture_output=True, text=True)
        
        assert result.returncode == 0, f"CLI failed: {result.stderr}"
        
        actual = parse_cli_output(result.stdout, is_tokei)
        assert actual is not None, f"Failed to parse output: {result.stdout[:200]}"
        
        assert actual["lines"] == expected["lines"], f'Lines: expected {expected["lines"]}, got {actual["lines"]}'
        assert actual["code"] == expected["code"], f'Code: expected {expected["code"]}, got {actual["code"]}'
        assert actual["comments"] == expected["comments"], f'Comments: expected {expected["comments"]}, got {actual["comments"]}'
        assert actual["blanks"] == expected["blanks"], f'Blanks: expected {expected["blanks"]}, got {actual["blanks"]}'

    def test_headache(self, tokei_binary, test_data_dir):
        """Test counting headache.ha: 13 lines, 9 code, 3 comments, 1 blanks"""
        test_file = test_data_dir / "headache.ha"
        expected = {'lines': 13, 'code': 9, 'comments': 3, 'blanks': 1}
        
        # Determine CLI type and output format
        is_tokei = detect_cli_type(str(tokei_binary))
        
        if is_tokei:
            # tokei uses --output json
            result = tokei_binary.run("--output", "json", str(test_file), capture_output=True, text=True)
        else:
            # scc uses -f json
            result = tokei_binary.run("-f", "json", str(test_file), capture_output=True, text=True)
        
        assert result.returncode == 0, f"CLI failed: {result.stderr}"
        
        actual = parse_cli_output(result.stdout, is_tokei)
        assert actual is not None, f"Failed to parse output: {result.stdout[:200]}"
        
        assert actual["lines"] == expected["lines"], f'Lines: expected {expected["lines"]}, got {actual["lines"]}'
        assert actual["code"] == expected["code"], f'Code: expected {expected["code"]}, got {actual["code"]}'
        assert actual["comments"] == expected["comments"], f'Comments: expected {expected["comments"]}, got {actual["comments"]}'
        assert actual["blanks"] == expected["blanks"], f'Blanks: expected {expected["blanks"]}, got {actual["blanks"]}'

    def test_hex0(self, tokei_binary, test_data_dir):
        """Test counting hex0.hex0: 154 lines, 89 code, 34 comments, 31 blanks"""
        test_file = test_data_dir / "hex0.hex0"
        expected = {'lines': 154, 'code': 89, 'comments': 34, 'blanks': 31}
        
        # Determine CLI type and output format
        is_tokei = detect_cli_type(str(tokei_binary))
        
        if is_tokei:
            # tokei uses --output json
            result = tokei_binary.run("--output", "json", str(test_file), capture_output=True, text=True)
        else:
            # scc uses -f json
            result = tokei_binary.run("-f", "json", str(test_file), capture_output=True, text=True)
        
        assert result.returncode == 0, f"CLI failed: {result.stderr}"
        
        actual = parse_cli_output(result.stdout, is_tokei)
        assert actual is not None, f"Failed to parse output: {result.stdout[:200]}"
        
        assert actual["lines"] == expected["lines"], f'Lines: expected {expected["lines"]}, got {actual["lines"]}'
        assert actual["code"] == expected["code"], f'Code: expected {expected["code"]}, got {actual["code"]}'
        assert actual["comments"] == expected["comments"], f'Comments: expected {expected["comments"]}, got {actual["comments"]}'
        assert actual["blanks"] == expected["blanks"], f'Blanks: expected {expected["blanks"]}, got {actual["blanks"]}'

    def test_hex1(self, tokei_binary, test_data_dir):
        """Test counting hex1.hex1: 589 lines, 387 code, 91 comments, 111 blanks"""
        test_file = test_data_dir / "hex1.hex1"
        expected = {'lines': 589, 'code': 387, 'comments': 91, 'blanks': 111}
        
        # Determine CLI type and output format
        is_tokei = detect_cli_type(str(tokei_binary))
        
        if is_tokei:
            # tokei uses --output json
            result = tokei_binary.run("--output", "json", str(test_file), capture_output=True, text=True)
        else:
            # scc uses -f json
            result = tokei_binary.run("-f", "json", str(test_file), capture_output=True, text=True)
        
        assert result.returncode == 0, f"CLI failed: {result.stderr}"
        
        actual = parse_cli_output(result.stdout, is_tokei)
        assert actual is not None, f"Failed to parse output: {result.stdout[:200]}"
        
        assert actual["lines"] == expected["lines"], f'Lines: expected {expected["lines"]}, got {actual["lines"]}'
        assert actual["code"] == expected["code"], f'Code: expected {expected["code"]}, got {actual["code"]}'
        assert actual["comments"] == expected["comments"], f'Comments: expected {expected["comments"]}, got {actual["comments"]}'
        assert actual["blanks"] == expected["blanks"], f'Blanks: expected {expected["blanks"]}, got {actual["blanks"]}'

    def test_hex2(self, tokei_binary, test_data_dir):
        """Test counting hex2.hex2: 110 lines, 78 code, 7 comments, 25 blanks"""
        test_file = test_data_dir / "hex2.hex2"
        expected = {'lines': 110, 'code': 78, 'comments': 7, 'blanks': 25}
        
        # Determine CLI type and output format
        is_tokei = detect_cli_type(str(tokei_binary))
        
        if is_tokei:
            # tokei uses --output json
            result = tokei_binary.run("--output", "json", str(test_file), capture_output=True, text=True)
        else:
            # scc uses -f json
            result = tokei_binary.run("-f", "json", str(test_file), capture_output=True, text=True)
        
        assert result.returncode == 0, f"CLI failed: {result.stderr}"
        
        actual = parse_cli_output(result.stdout, is_tokei)
        assert actual is not None, f"Failed to parse output: {result.stdout[:200]}"
        
        assert actual["lines"] == expected["lines"], f'Lines: expected {expected["lines"]}, got {actual["lines"]}'
        assert actual["code"] == expected["code"], f'Code: expected {expected["code"]}, got {actual["code"]}'
        assert actual["comments"] == expected["comments"], f'Comments: expected {expected["comments"]}, got {actual["comments"]}'
        assert actual["blanks"] == expected["blanks"], f'Blanks: expected {expected["blanks"]}, got {actual["blanks"]}'

    def test_hicad(self, tokei_binary, test_data_dir):
        """Test counting hicad.mac: 10 lines, 4 code, 3 comments, 3 blanks"""
        test_file = test_data_dir / "hicad.mac"
        expected = {'lines': 10, 'code': 4, 'comments': 3, 'blanks': 3}
        
        # Determine CLI type and output format
        is_tokei = detect_cli_type(str(tokei_binary))
        
        if is_tokei:
            # tokei uses --output json
            result = tokei_binary.run("--output", "json", str(test_file), capture_output=True, text=True)
        else:
            # scc uses -f json
            result = tokei_binary.run("-f", "json", str(test_file), capture_output=True, text=True)
        
        assert result.returncode == 0, f"CLI failed: {result.stderr}"
        
        actual = parse_cli_output(result.stdout, is_tokei)
        assert actual is not None, f"Failed to parse output: {result.stdout[:200]}"
        
        assert actual["lines"] == expected["lines"], f'Lines: expected {expected["lines"]}, got {actual["lines"]}'
        assert actual["code"] == expected["code"], f'Code: expected {expected["code"]}, got {actual["code"]}'
        assert actual["comments"] == expected["comments"], f'Comments: expected {expected["comments"]}, got {actual["comments"]}'
        assert actual["blanks"] == expected["blanks"], f'Blanks: expected {expected["blanks"]}, got {actual["blanks"]}'

    def test_hledger(self, tokei_binary, test_data_dir):
        """Test counting hledger.hledger: 18 lines, 6 code, 10 comments, 2 blanks"""
        test_file = test_data_dir / "hledger.hledger"
        expected = {'lines': 18, 'code': 6, 'comments': 10, 'blanks': 2}
        
        # Determine CLI type and output format
        is_tokei = detect_cli_type(str(tokei_binary))
        
        if is_tokei:
            # tokei uses --output json
            result = tokei_binary.run("--output", "json", str(test_file), capture_output=True, text=True)
        else:
            # scc uses -f json
            result = tokei_binary.run("-f", "json", str(test_file), capture_output=True, text=True)
        
        assert result.returncode == 0, f"CLI failed: {result.stderr}"
        
        actual = parse_cli_output(result.stdout, is_tokei)
        assert actual is not None, f"Failed to parse output: {result.stdout[:200]}"
        
        assert actual["lines"] == expected["lines"], f'Lines: expected {expected["lines"]}, got {actual["lines"]}'
        assert actual["code"] == expected["code"], f'Code: expected {expected["code"]}, got {actual["code"]}'
        assert actual["comments"] == expected["comments"], f'Comments: expected {expected["comments"]}, got {actual["comments"]}'
        assert actual["blanks"] == expected["blanks"], f'Blanks: expected {expected["blanks"]}, got {actual["blanks"]}'

    def test_janet(self, tokei_binary, test_data_dir):
        """Test counting janet.janet: 17 lines, 12 code, 3 comments, 2 blanks"""
        test_file = test_data_dir / "janet.janet"
        expected = {'lines': 17, 'code': 12, 'comments': 3, 'blanks': 2}
        
        # Determine CLI type and output format
        is_tokei = detect_cli_type(str(tokei_binary))
        
        if is_tokei:
            # tokei uses --output json
            result = tokei_binary.run("--output", "json", str(test_file), capture_output=True, text=True)
        else:
            # scc uses -f json
            result = tokei_binary.run("-f", "json", str(test_file), capture_output=True, text=True)
        
        assert result.returncode == 0, f"CLI failed: {result.stderr}"
        
        actual = parse_cli_output(result.stdout, is_tokei)
        assert actual is not None, f"Failed to parse output: {result.stdout[:200]}"
        
        assert actual["lines"] == expected["lines"], f'Lines: expected {expected["lines"]}, got {actual["lines"]}'
        assert actual["code"] == expected["code"], f'Code: expected {expected["code"]}, got {actual["code"]}'
        assert actual["comments"] == expected["comments"], f'Comments: expected {expected["comments"]}, got {actual["comments"]}'
        assert actual["blanks"] == expected["blanks"], f'Blanks: expected {expected["blanks"]}, got {actual["blanks"]}'

    def test_jinja2(self, tokei_binary, test_data_dir):
        """Test counting jinja2.j2: 5 lines, 1 code, 2 comments, 2 blanks"""
        test_file = test_data_dir / "jinja2.j2"
        expected = {'lines': 5, 'code': 1, 'comments': 2, 'blanks': 2}
        
        # Determine CLI type and output format
        is_tokei = detect_cli_type(str(tokei_binary))
        
        if is_tokei:
            # tokei uses --output json
            result = tokei_binary.run("--output", "json", str(test_file), capture_output=True, text=True)
        else:
            # scc uses -f json
            result = tokei_binary.run("-f", "json", str(test_file), capture_output=True, text=True)
        
        assert result.returncode == 0, f"CLI failed: {result.stderr}"
        
        actual = parse_cli_output(result.stdout, is_tokei)
        assert actual is not None, f"Failed to parse output: {result.stdout[:200]}"
        
        assert actual["lines"] == expected["lines"], f'Lines: expected {expected["lines"]}, got {actual["lines"]}'
        assert actual["code"] == expected["code"], f'Code: expected {expected["code"]}, got {actual["code"]}'
        assert actual["comments"] == expected["comments"], f'Comments: expected {expected["comments"]}, got {actual["comments"]}'
        assert actual["blanks"] == expected["blanks"], f'Blanks: expected {expected["blanks"]}, got {actual["blanks"]}'

    def test_jq(self, tokei_binary, test_data_dir):
        """Test counting jq.jq: 11 lines, 3 code, 5 comments, 3 blanks"""
        test_file = test_data_dir / "jq.jq"
        expected = {'lines': 11, 'code': 3, 'comments': 5, 'blanks': 3}
        
        # Determine CLI type and output format
        is_tokei = detect_cli_type(str(tokei_binary))
        
        if is_tokei:
            # tokei uses --output json
            result = tokei_binary.run("--output", "json", str(test_file), capture_output=True, text=True)
        else:
            # scc uses -f json
            result = tokei_binary.run("-f", "json", str(test_file), capture_output=True, text=True)
        
        assert result.returncode == 0, f"CLI failed: {result.stderr}"
        
        actual = parse_cli_output(result.stdout, is_tokei)
        assert actual is not None, f"Failed to parse output: {result.stdout[:200]}"
        
        assert actual["lines"] == expected["lines"], f'Lines: expected {expected["lines"]}, got {actual["lines"]}'
        assert actual["code"] == expected["code"], f'Code: expected {expected["code"]}, got {actual["code"]}'
        assert actual["comments"] == expected["comments"], f'Comments: expected {expected["comments"]}, got {actual["comments"]}'
        assert actual["blanks"] == expected["blanks"], f'Blanks: expected {expected["blanks"]}, got {actual["blanks"]}'

    def test_jslt(self, tokei_binary, test_data_dir):
        """Test counting jslt.jslt: 126 lines, 80 code, 20 comments, 26 blanks"""
        test_file = test_data_dir / "jslt.jslt"
        expected = {'lines': 126, 'code': 80, 'comments': 20, 'blanks': 26}
        
        # Determine CLI type and output format
        is_tokei = detect_cli_type(str(tokei_binary))
        
        if is_tokei:
            # tokei uses --output json
            result = tokei_binary.run("--output", "json", str(test_file), capture_output=True, text=True)
        else:
            # scc uses -f json
            result = tokei_binary.run("-f", "json", str(test_file), capture_output=True, text=True)
        
        assert result.returncode == 0, f"CLI failed: {result.stderr}"
        
        actual = parse_cli_output(result.stdout, is_tokei)
        assert actual is not None, f"Failed to parse output: {result.stdout[:200]}"
        
        assert actual["lines"] == expected["lines"], f'Lines: expected {expected["lines"]}, got {actual["lines"]}'
        assert actual["code"] == expected["code"], f'Code: expected {expected["code"]}, got {actual["code"]}'
        assert actual["comments"] == expected["comments"], f'Comments: expected {expected["comments"]}, got {actual["comments"]}'
        assert actual["blanks"] == expected["blanks"], f'Blanks: expected {expected["blanks"]}, got {actual["blanks"]}'

    def test_jsonnet(self, tokei_binary, test_data_dir):
        """Test counting jsonnet.jsonnet: 13 lines, 7 code, 4 comments, 2 blanks"""
        test_file = test_data_dir / "jsonnet.jsonnet"
        expected = {'lines': 13, 'code': 7, 'comments': 4, 'blanks': 2}
        
        # Determine CLI type and output format
        is_tokei = detect_cli_type(str(tokei_binary))
        
        if is_tokei:
            # tokei uses --output json
            result = tokei_binary.run("--output", "json", str(test_file), capture_output=True, text=True)
        else:
            # scc uses -f json
            result = tokei_binary.run("-f", "json", str(test_file), capture_output=True, text=True)
        
        assert result.returncode == 0, f"CLI failed: {result.stderr}"
        
        actual = parse_cli_output(result.stdout, is_tokei)
        assert actual is not None, f"Failed to parse output: {result.stdout[:200]}"
        
        assert actual["lines"] == expected["lines"], f'Lines: expected {expected["lines"]}, got {actual["lines"]}'
        assert actual["code"] == expected["code"], f'Code: expected {expected["code"]}, got {actual["code"]}'
        assert actual["comments"] == expected["comments"], f'Comments: expected {expected["comments"]}, got {actual["comments"]}'
        assert actual["blanks"] == expected["blanks"], f'Blanks: expected {expected["blanks"]}, got {actual["blanks"]}'

    def test_justfile(self, tokei_binary, test_data_dir):
        """Test counting justfile: 215 lines, 154 code, 11 comments, 50 blanks"""
        test_file = test_data_dir / "justfile"
        expected = {'lines': 215, 'code': 154, 'comments': 11, 'blanks': 50}
        
        # Determine CLI type and output format
        is_tokei = detect_cli_type(str(tokei_binary))
        
        if is_tokei:
            # tokei uses --output json
            result = tokei_binary.run("--output", "json", str(test_file), capture_output=True, text=True)
        else:
            # scc uses -f json
            result = tokei_binary.run("-f", "json", str(test_file), capture_output=True, text=True)
        
        assert result.returncode == 0, f"CLI failed: {result.stderr}"
        
        actual = parse_cli_output(result.stdout, is_tokei)
        assert actual is not None, f"Failed to parse output: {result.stdout[:200]}"
        
        assert actual["lines"] == expected["lines"], f'Lines: expected {expected["lines"]}, got {actual["lines"]}'
        assert actual["code"] == expected["code"], f'Code: expected {expected["code"]}, got {actual["code"]}'
        assert actual["comments"] == expected["comments"], f'Comments: expected {expected["comments"]}, got {actual["comments"]}'
        assert actual["blanks"] == expected["blanks"], f'Blanks: expected {expected["blanks"]}, got {actual["blanks"]}'

    def test_k(self, tokei_binary, test_data_dir):
        """Test counting k.k: 8 lines, 2 code, 4 comments, 2 blanks"""
        test_file = test_data_dir / "k.k"
        expected = {'lines': 8, 'code': 2, 'comments': 4, 'blanks': 2}
        
        # Determine CLI type and output format
        is_tokei = detect_cli_type(str(tokei_binary))
        
        if is_tokei:
            # tokei uses --output json
            result = tokei_binary.run("--output", "json", str(test_file), capture_output=True, text=True)
        else:
            # scc uses -f json
            result = tokei_binary.run("-f", "json", str(test_file), capture_output=True, text=True)
        
        assert result.returncode == 0, f"CLI failed: {result.stderr}"
        
        actual = parse_cli_output(result.stdout, is_tokei)
        assert actual is not None, f"Failed to parse output: {result.stdout[:200]}"
        
        assert actual["lines"] == expected["lines"], f'Lines: expected {expected["lines"]}, got {actual["lines"]}'
        assert actual["code"] == expected["code"], f'Code: expected {expected["code"]}, got {actual["code"]}'
        assert actual["comments"] == expected["comments"], f'Comments: expected {expected["comments"]}, got {actual["comments"]}'
        assert actual["blanks"] == expected["blanks"], f'Blanks: expected {expected["blanks"]}, got {actual["blanks"]}'

    def test_kaem(self, tokei_binary, test_data_dir):
        """Test counting kaem.kaem: 43 lines, 2 code, 33 comments, 8 blanks"""
        test_file = test_data_dir / "kaem.kaem"
        expected = {'lines': 43, 'code': 2, 'comments': 33, 'blanks': 8}
        
        # Determine CLI type and output format
        is_tokei = detect_cli_type(str(tokei_binary))
        
        if is_tokei:
            # tokei uses --output json
            result = tokei_binary.run("--output", "json", str(test_file), capture_output=True, text=True)
        else:
            # scc uses -f json
            result = tokei_binary.run("-f", "json", str(test_file), capture_output=True, text=True)
        
        assert result.returncode == 0, f"CLI failed: {result.stderr}"
        
        actual = parse_cli_output(result.stdout, is_tokei)
        assert actual is not None, f"Failed to parse output: {result.stdout[:200]}"
        
        assert actual["lines"] == expected["lines"], f'Lines: expected {expected["lines"]}, got {actual["lines"]}'
        assert actual["code"] == expected["code"], f'Code: expected {expected["code"]}, got {actual["code"]}'
        assert actual["comments"] == expected["comments"], f'Comments: expected {expected["comments"]}, got {actual["comments"]}'
        assert actual["blanks"] == expected["blanks"], f'Blanks: expected {expected["blanks"]}, got {actual["blanks"]}'

    def test_kakoune_script(self, tokei_binary, test_data_dir):
        """Test counting kakoune_script.kak: 13 lines, 8 code, 2 comments, 3 blanks"""
        test_file = test_data_dir / "kakoune_script.kak"
        expected = {'lines': 13, 'code': 8, 'comments': 2, 'blanks': 3}
        
        # Determine CLI type and output format
        is_tokei = detect_cli_type(str(tokei_binary))
        
        if is_tokei:
            # tokei uses --output json
            result = tokei_binary.run("--output", "json", str(test_file), capture_output=True, text=True)
        else:
            # scc uses -f json
            result = tokei_binary.run("-f", "json", str(test_file), capture_output=True, text=True)
        
        assert result.returncode == 0, f"CLI failed: {result.stderr}"
        
        actual = parse_cli_output(result.stdout, is_tokei)
        assert actual is not None, f"Failed to parse output: {result.stdout[:200]}"
        
        assert actual["lines"] == expected["lines"], f'Lines: expected {expected["lines"]}, got {actual["lines"]}'
        assert actual["code"] == expected["code"], f'Code: expected {expected["code"]}, got {actual["code"]}'
        assert actual["comments"] == expected["comments"], f'Comments: expected {expected["comments"]}, got {actual["comments"]}'
        assert actual["blanks"] == expected["blanks"], f'Blanks: expected {expected["blanks"]}, got {actual["blanks"]}'

    def test_koka(self, tokei_binary, test_data_dir):
        """Test counting koka.kk: 29 lines, 11 code, 12 comments, 6 blanks"""
        test_file = test_data_dir / "koka.kk"
        expected = {'lines': 29, 'code': 11, 'comments': 12, 'blanks': 6}
        
        # Determine CLI type and output format
        is_tokei = detect_cli_type(str(tokei_binary))
        
        if is_tokei:
            # tokei uses --output json
            result = tokei_binary.run("--output", "json", str(test_file), capture_output=True, text=True)
        else:
            # scc uses -f json
            result = tokei_binary.run("-f", "json", str(test_file), capture_output=True, text=True)
        
        assert result.returncode == 0, f"CLI failed: {result.stderr}"
        
        actual = parse_cli_output(result.stdout, is_tokei)
        assert actual is not None, f"Failed to parse output: {result.stdout[:200]}"
        
        assert actual["lines"] == expected["lines"], f'Lines: expected {expected["lines"]}, got {actual["lines"]}'
        assert actual["code"] == expected["code"], f'Code: expected {expected["code"]}, got {actual["code"]}'
        assert actual["comments"] == expected["comments"], f'Comments: expected {expected["comments"]}, got {actual["comments"]}'
        assert actual["blanks"] == expected["blanks"], f'Blanks: expected {expected["blanks"]}, got {actual["blanks"]}'

    def test_kvlanguage(self, tokei_binary, test_data_dir):
        """Test counting kvlanguage.kv: 22 lines, 17 code, 3 comments, 2 blanks"""
        test_file = test_data_dir / "kvlanguage.kv"
        expected = {'lines': 22, 'code': 17, 'comments': 3, 'blanks': 2}
        
        # Determine CLI type and output format
        is_tokei = detect_cli_type(str(tokei_binary))
        
        if is_tokei:
            # tokei uses --output json
            result = tokei_binary.run("--output", "json", str(test_file), capture_output=True, text=True)
        else:
            # scc uses -f json
            result = tokei_binary.run("-f", "json", str(test_file), capture_output=True, text=True)
        
        assert result.returncode == 0, f"CLI failed: {result.stderr}"
        
        actual = parse_cli_output(result.stdout, is_tokei)
        assert actual is not None, f"Failed to parse output: {result.stdout[:200]}"
        
        assert actual["lines"] == expected["lines"], f'Lines: expected {expected["lines"]}, got {actual["lines"]}'
        assert actual["code"] == expected["code"], f'Code: expected {expected["code"]}, got {actual["code"]}'
        assert actual["comments"] == expected["comments"], f'Comments: expected {expected["comments"]}, got {actual["comments"]}'
        assert actual["blanks"] == expected["blanks"], f'Blanks: expected {expected["blanks"]}, got {actual["blanks"]}'

    def test_lalrpop(self, tokei_binary, test_data_dir):
        """Test counting lalrpop.lalrpop: 37 lines, 26 code, 3 comments, 8 blanks"""
        test_file = test_data_dir / "lalrpop.lalrpop"
        expected = {'lines': 37, 'code': 26, 'comments': 3, 'blanks': 8}
        
        # Determine CLI type and output format
        is_tokei = detect_cli_type(str(tokei_binary))
        
        if is_tokei:
            # tokei uses --output json
            result = tokei_binary.run("--output", "json", str(test_file), capture_output=True, text=True)
        else:
            # scc uses -f json
            result = tokei_binary.run("-f", "json", str(test_file), capture_output=True, text=True)
        
        assert result.returncode == 0, f"CLI failed: {result.stderr}"
        
        actual = parse_cli_output(result.stdout, is_tokei)
        assert actual is not None, f"Failed to parse output: {result.stdout[:200]}"
        
        assert actual["lines"] == expected["lines"], f'Lines: expected {expected["lines"]}, got {actual["lines"]}'
        assert actual["code"] == expected["code"], f'Code: expected {expected["code"]}, got {actual["code"]}'
        assert actual["comments"] == expected["comments"], f'Comments: expected {expected["comments"]}, got {actual["comments"]}'
        assert actual["blanks"] == expected["blanks"], f'Blanks: expected {expected["blanks"]}, got {actual["blanks"]}'

    def test_linguafranca(self, tokei_binary, test_data_dir):
        """Test counting linguafranca.lf: 36 lines, 16 code, 9 comments, 11 blanks"""
        test_file = test_data_dir / "linguafranca.lf"
        expected = {'lines': 36, 'code': 16, 'comments': 9, 'blanks': 11}
        
        # Determine CLI type and output format
        is_tokei = detect_cli_type(str(tokei_binary))
        
        if is_tokei:
            # tokei uses --output json
            result = tokei_binary.run("--output", "json", str(test_file), capture_output=True, text=True)
        else:
            # scc uses -f json
            result = tokei_binary.run("-f", "json", str(test_file), capture_output=True, text=True)
        
        assert result.returncode == 0, f"CLI failed: {result.stderr}"
        
        actual = parse_cli_output(result.stdout, is_tokei)
        assert actual is not None, f"Failed to parse output: {result.stdout[:200]}"
        
        assert actual["lines"] == expected["lines"], f'Lines: expected {expected["lines"]}, got {actual["lines"]}'
        assert actual["code"] == expected["code"], f'Code: expected {expected["code"]}, got {actual["code"]}'
        assert actual["comments"] == expected["comments"], f'Comments: expected {expected["comments"]}, got {actual["comments"]}'
        assert actual["blanks"] == expected["blanks"], f'Blanks: expected {expected["blanks"]}, got {actual["blanks"]}'

    def test_liquid(self, tokei_binary, test_data_dir):
        """Test counting liquid.liquid: 24 lines, 19 code, 1 comments, 4 blanks"""
        test_file = test_data_dir / "liquid.liquid"
        expected = {'lines': 24, 'code': 19, 'comments': 1, 'blanks': 4}
        
        # Determine CLI type and output format
        is_tokei = detect_cli_type(str(tokei_binary))
        
        if is_tokei:
            # tokei uses --output json
            result = tokei_binary.run("--output", "json", str(test_file), capture_output=True, text=True)
        else:
            # scc uses -f json
            result = tokei_binary.run("-f", "json", str(test_file), capture_output=True, text=True)
        
        assert result.returncode == 0, f"CLI failed: {result.stderr}"
        
        actual = parse_cli_output(result.stdout, is_tokei)
        assert actual is not None, f"Failed to parse output: {result.stdout[:200]}"
        
        assert actual["lines"] == expected["lines"], f'Lines: expected {expected["lines"]}, got {actual["lines"]}'
        assert actual["code"] == expected["code"], f'Code: expected {expected["code"]}, got {actual["code"]}'
        assert actual["comments"] == expected["comments"], f'Comments: expected {expected["comments"]}, got {actual["comments"]}'
        assert actual["blanks"] == expected["blanks"], f'Blanks: expected {expected["blanks"]}, got {actual["blanks"]}'

    def test_livescript(self, tokei_binary, test_data_dir):
        """Test counting livescript.ls: 28 lines, 10 code, 12 comments, 6 blanks"""
        test_file = test_data_dir / "livescript.ls"
        expected = {'lines': 28, 'code': 10, 'comments': 12, 'blanks': 6}
        
        # Determine CLI type and output format
        is_tokei = detect_cli_type(str(tokei_binary))
        
        if is_tokei:
            # tokei uses --output json
            result = tokei_binary.run("--output", "json", str(test_file), capture_output=True, text=True)
        else:
            # scc uses -f json
            result = tokei_binary.run("-f", "json", str(test_file), capture_output=True, text=True)
        
        assert result.returncode == 0, f"CLI failed: {result.stderr}"
        
        actual = parse_cli_output(result.stdout, is_tokei)
        assert actual is not None, f"Failed to parse output: {result.stdout[:200]}"
        
        assert actual["lines"] == expected["lines"], f'Lines: expected {expected["lines"]}, got {actual["lines"]}'
        assert actual["code"] == expected["code"], f'Code: expected {expected["code"]}, got {actual["code"]}'
        assert actual["comments"] == expected["comments"], f'Comments: expected {expected["comments"]}, got {actual["comments"]}'
        assert actual["blanks"] == expected["blanks"], f'Blanks: expected {expected["blanks"]}, got {actual["blanks"]}'

    def test_llvm(self, tokei_binary, test_data_dir):
        """Test counting llvm.ll: 21 lines, 17 code, 1 comments, 3 blanks"""
        test_file = test_data_dir / "llvm.ll"
        expected = {'lines': 21, 'code': 17, 'comments': 1, 'blanks': 3}
        
        # Determine CLI type and output format
        is_tokei = detect_cli_type(str(tokei_binary))
        
        if is_tokei:
            # tokei uses --output json
            result = tokei_binary.run("--output", "json", str(test_file), capture_output=True, text=True)
        else:
            # scc uses -f json
            result = tokei_binary.run("-f", "json", str(test_file), capture_output=True, text=True)
        
        assert result.returncode == 0, f"CLI failed: {result.stderr}"
        
        actual = parse_cli_output(result.stdout, is_tokei)
        assert actual is not None, f"Failed to parse output: {result.stdout[:200]}"
        
        assert actual["lines"] == expected["lines"], f'Lines: expected {expected["lines"]}, got {actual["lines"]}'
        assert actual["code"] == expected["code"], f'Code: expected {expected["code"]}, got {actual["code"]}'
        assert actual["comments"] == expected["comments"], f'Comments: expected {expected["comments"]}, got {actual["comments"]}'
        assert actual["blanks"] == expected["blanks"], f'Blanks: expected {expected["blanks"]}, got {actual["blanks"]}'

    def test_lolcode(self, tokei_binary, test_data_dir):
        """Test counting lolcode.lol: 26 lines, 11 code, 9 comments, 6 blanks"""
        test_file = test_data_dir / "lolcode.lol"
        expected = {'lines': 26, 'code': 11, 'comments': 9, 'blanks': 6}
        
        # Determine CLI type and output format
        is_tokei = detect_cli_type(str(tokei_binary))
        
        if is_tokei:
            # tokei uses --output json
            result = tokei_binary.run("--output", "json", str(test_file), capture_output=True, text=True)
        else:
            # scc uses -f json
            result = tokei_binary.run("-f", "json", str(test_file), capture_output=True, text=True)
        
        assert result.returncode == 0, f"CLI failed: {result.stderr}"
        
        actual = parse_cli_output(result.stdout, is_tokei)
        assert actual is not None, f"Failed to parse output: {result.stdout[:200]}"
        
        assert actual["lines"] == expected["lines"], f'Lines: expected {expected["lines"]}, got {actual["lines"]}'
        assert actual["code"] == expected["code"], f'Code: expected {expected["code"]}, got {actual["code"]}'
        assert actual["comments"] == expected["comments"], f'Comments: expected {expected["comments"]}, got {actual["comments"]}'
        assert actual["blanks"] == expected["blanks"], f'Blanks: expected {expected["blanks"]}, got {actual["blanks"]}'

    def test_m1(self, tokei_binary, test_data_dir):
        """Test counting m1.m1: 280 lines, 197 code, 47 comments, 36 blanks"""
        test_file = test_data_dir / "m1.m1"
        expected = {'lines': 280, 'code': 197, 'comments': 47, 'blanks': 36}
        
        # Determine CLI type and output format
        is_tokei = detect_cli_type(str(tokei_binary))
        
        if is_tokei:
            # tokei uses --output json
            result = tokei_binary.run("--output", "json", str(test_file), capture_output=True, text=True)
        else:
            # scc uses -f json
            result = tokei_binary.run("-f", "json", str(test_file), capture_output=True, text=True)
        
        assert result.returncode == 0, f"CLI failed: {result.stderr}"
        
        actual = parse_cli_output(result.stdout, is_tokei)
        assert actual is not None, f"Failed to parse output: {result.stdout[:200]}"
        
        assert actual["lines"] == expected["lines"], f'Lines: expected {expected["lines"]}, got {actual["lines"]}'
        assert actual["code"] == expected["code"], f'Code: expected {expected["code"]}, got {actual["code"]}'
        assert actual["comments"] == expected["comments"], f'Comments: expected {expected["comments"]}, got {actual["comments"]}'
        assert actual["blanks"] == expected["blanks"], f'Blanks: expected {expected["blanks"]}, got {actual["blanks"]}'

    def test_menhir(self, tokei_binary, test_data_dir):
        """Test counting menhir.mly: 47 lines, 31 code, 7 comments, 9 blanks"""
        test_file = test_data_dir / "menhir.mly"
        expected = {'lines': 47, 'code': 31, 'comments': 7, 'blanks': 9}
        
        # Determine CLI type and output format
        is_tokei = detect_cli_type(str(tokei_binary))
        
        if is_tokei:
            # tokei uses --output json
            result = tokei_binary.run("--output", "json", str(test_file), capture_output=True, text=True)
        else:
            # scc uses -f json
            result = tokei_binary.run("-f", "json", str(test_file), capture_output=True, text=True)
        
        assert result.returncode == 0, f"CLI failed: {result.stderr}"
        
        actual = parse_cli_output(result.stdout, is_tokei)
        assert actual is not None, f"Failed to parse output: {result.stdout[:200]}"
        
        assert actual["lines"] == expected["lines"], f'Lines: expected {expected["lines"]}, got {actual["lines"]}'
        assert actual["code"] == expected["code"], f'Code: expected {expected["code"]}, got {actual["code"]}'
        assert actual["comments"] == expected["comments"], f'Comments: expected {expected["comments"]}, got {actual["comments"]}'
        assert actual["blanks"] == expected["blanks"], f'Blanks: expected {expected["blanks"]}, got {actual["blanks"]}'

    def test_meson(self, tokei_binary, test_data_dir):
        """Test counting meson.build: 12 lines, 6 code, 2 comments, 4 blanks"""
        test_file = test_data_dir / "meson.build"
        expected = {'lines': 12, 'code': 6, 'comments': 2, 'blanks': 4}
        
        # Determine CLI type and output format
        is_tokei = detect_cli_type(str(tokei_binary))
        
        if is_tokei:
            # tokei uses --output json
            result = tokei_binary.run("--output", "json", str(test_file), capture_output=True, text=True)
        else:
            # scc uses -f json
            result = tokei_binary.run("-f", "json", str(test_file), capture_output=True, text=True)
        
        assert result.returncode == 0, f"CLI failed: {result.stderr}"
        
        actual = parse_cli_output(result.stdout, is_tokei)
        assert actual is not None, f"Failed to parse output: {result.stdout[:200]}"
        
        assert actual["lines"] == expected["lines"], f'Lines: expected {expected["lines"]}, got {actual["lines"]}'
        assert actual["code"] == expected["code"], f'Code: expected {expected["code"]}, got {actual["code"]}'
        assert actual["comments"] == expected["comments"], f'Comments: expected {expected["comments"]}, got {actual["comments"]}'
        assert actual["blanks"] == expected["blanks"], f'Blanks: expected {expected["blanks"]}, got {actual["blanks"]}'

    def test_metal(self, tokei_binary, test_data_dir):
        """Test counting metal.metal: 32 lines, 21 code, 5 comments, 6 blanks"""
        test_file = test_data_dir / "metal.metal"
        expected = {'lines': 32, 'code': 21, 'comments': 5, 'blanks': 6}
        
        # Determine CLI type and output format
        is_tokei = detect_cli_type(str(tokei_binary))
        
        if is_tokei:
            # tokei uses --output json
            result = tokei_binary.run("--output", "json", str(test_file), capture_output=True, text=True)
        else:
            # scc uses -f json
            result = tokei_binary.run("-f", "json", str(test_file), capture_output=True, text=True)
        
        assert result.returncode == 0, f"CLI failed: {result.stderr}"
        
        actual = parse_cli_output(result.stdout, is_tokei)
        assert actual is not None, f"Failed to parse output: {result.stdout[:200]}"
        
        assert actual["lines"] == expected["lines"], f'Lines: expected {expected["lines"]}, got {actual["lines"]}'
        assert actual["code"] == expected["code"], f'Code: expected {expected["code"]}, got {actual["code"]}'
        assert actual["comments"] == expected["comments"], f'Comments: expected {expected["comments"]}, got {actual["comments"]}'
        assert actual["blanks"] == expected["blanks"], f'Blanks: expected {expected["blanks"]}, got {actual["blanks"]}'

    def test_mlatu(self, tokei_binary, test_data_dir):
        """Test counting mlatu.mlt: 22 lines, 14 code, 3 comments, 5 blanks"""
        test_file = test_data_dir / "mlatu.mlt"
        expected = {'lines': 22, 'code': 14, 'comments': 3, 'blanks': 5}
        
        # Determine CLI type and output format
        is_tokei = detect_cli_type(str(tokei_binary))
        
        if is_tokei:
            # tokei uses --output json
            result = tokei_binary.run("--output", "json", str(test_file), capture_output=True, text=True)
        else:
            # scc uses -f json
            result = tokei_binary.run("-f", "json", str(test_file), capture_output=True, text=True)
        
        assert result.returncode == 0, f"CLI failed: {result.stderr}"
        
        actual = parse_cli_output(result.stdout, is_tokei)
        assert actual is not None, f"Failed to parse output: {result.stdout[:200]}"
        
        assert actual["lines"] == expected["lines"], f'Lines: expected {expected["lines"]}, got {actual["lines"]}'
        assert actual["code"] == expected["code"], f'Code: expected {expected["code"]}, got {actual["code"]}'
        assert actual["comments"] == expected["comments"], f'Comments: expected {expected["comments"]}, got {actual["comments"]}'
        assert actual["blanks"] == expected["blanks"], f'Blanks: expected {expected["blanks"]}, got {actual["blanks"]}'

    def test_moduledef(self, tokei_binary, test_data_dir):
        """Test counting moduledef.def: 17 lines, 9 code, 6 comments, 2 blanks"""
        test_file = test_data_dir / "moduledef.def"
        expected = {'lines': 17, 'code': 9, 'comments': 6, 'blanks': 2}
        
        # Determine CLI type and output format
        is_tokei = detect_cli_type(str(tokei_binary))
        
        if is_tokei:
            # tokei uses --output json
            result = tokei_binary.run("--output", "json", str(test_file), capture_output=True, text=True)
        else:
            # scc uses -f json
            result = tokei_binary.run("-f", "json", str(test_file), capture_output=True, text=True)
        
        assert result.returncode == 0, f"CLI failed: {result.stderr}"
        
        actual = parse_cli_output(result.stdout, is_tokei)
        assert actual is not None, f"Failed to parse output: {result.stdout[:200]}"
        
        assert actual["lines"] == expected["lines"], f'Lines: expected {expected["lines"]}, got {actual["lines"]}'
        assert actual["code"] == expected["code"], f'Code: expected {expected["code"]}, got {actual["code"]}'
        assert actual["comments"] == expected["comments"], f'Comments: expected {expected["comments"]}, got {actual["comments"]}'
        assert actual["blanks"] == expected["blanks"], f'Blanks: expected {expected["blanks"]}, got {actual["blanks"]}'

    def test_mojo(self, tokei_binary, test_data_dir):
        """Test counting mojo.mojo: 21 lines, 15 code, 3 comments, 3 blanks"""
        test_file = test_data_dir / "mojo.mojo"
        expected = {'lines': 21, 'code': 15, 'comments': 3, 'blanks': 3}
        
        # Determine CLI type and output format
        is_tokei = detect_cli_type(str(tokei_binary))
        
        if is_tokei:
            # tokei uses --output json
            result = tokei_binary.run("--output", "json", str(test_file), capture_output=True, text=True)
        else:
            # scc uses -f json
            result = tokei_binary.run("-f", "json", str(test_file), capture_output=True, text=True)
        
        assert result.returncode == 0, f"CLI failed: {result.stderr}"
        
        actual = parse_cli_output(result.stdout, is_tokei)
        assert actual is not None, f"Failed to parse output: {result.stdout[:200]}"
        
        assert actual["lines"] == expected["lines"], f'Lines: expected {expected["lines"]}, got {actual["lines"]}'
        assert actual["code"] == expected["code"], f'Code: expected {expected["code"]}, got {actual["code"]}'
        assert actual["comments"] == expected["comments"], f'Comments: expected {expected["comments"]}, got {actual["comments"]}'
        assert actual["blanks"] == expected["blanks"], f'Blanks: expected {expected["blanks"]}, got {actual["blanks"]}'

    def test_monkeyc(self, tokei_binary, test_data_dir):
        """Test counting monkeyc.mc: 69 lines, 41 code, 18 comments, 10 blanks"""
        test_file = test_data_dir / "monkeyc.mc"
        expected = {'lines': 69, 'code': 41, 'comments': 18, 'blanks': 10}
        
        # Determine CLI type and output format
        is_tokei = detect_cli_type(str(tokei_binary))
        
        if is_tokei:
            # tokei uses --output json
            result = tokei_binary.run("--output", "json", str(test_file), capture_output=True, text=True)
        else:
            # scc uses -f json
            result = tokei_binary.run("-f", "json", str(test_file), capture_output=True, text=True)
        
        assert result.returncode == 0, f"CLI failed: {result.stderr}"
        
        actual = parse_cli_output(result.stdout, is_tokei)
        assert actual is not None, f"Failed to parse output: {result.stdout[:200]}"
        
        assert actual["lines"] == expected["lines"], f'Lines: expected {expected["lines"]}, got {actual["lines"]}'
        assert actual["code"] == expected["code"], f'Code: expected {expected["code"]}, got {actual["code"]}'
        assert actual["comments"] == expected["comments"], f'Comments: expected {expected["comments"]}, got {actual["comments"]}'
        assert actual["blanks"] == expected["blanks"], f'Blanks: expected {expected["blanks"]}, got {actual["blanks"]}'

    def test_nextflow(self, tokei_binary, test_data_dir):
        """Test counting nextflow.nf: 18 lines, 10 code, 5 comments, 3 blanks"""
        test_file = test_data_dir / "nextflow.nf"
        expected = {'lines': 18, 'code': 10, 'comments': 5, 'blanks': 3}
        
        # Determine CLI type and output format
        is_tokei = detect_cli_type(str(tokei_binary))
        
        if is_tokei:
            # tokei uses --output json
            result = tokei_binary.run("--output", "json", str(test_file), capture_output=True, text=True)
        else:
            # scc uses -f json
            result = tokei_binary.run("-f", "json", str(test_file), capture_output=True, text=True)
        
        assert result.returncode == 0, f"CLI failed: {result.stderr}"
        
        actual = parse_cli_output(result.stdout, is_tokei)
        assert actual is not None, f"Failed to parse output: {result.stdout[:200]}"
        
        assert actual["lines"] == expected["lines"], f'Lines: expected {expected["lines"]}, got {actual["lines"]}'
        assert actual["code"] == expected["code"], f'Code: expected {expected["code"]}, got {actual["code"]}'
        assert actual["comments"] == expected["comments"], f'Comments: expected {expected["comments"]}, got {actual["comments"]}'
        assert actual["blanks"] == expected["blanks"], f'Blanks: expected {expected["blanks"]}, got {actual["blanks"]}'

    def test_nqp(self, tokei_binary, test_data_dir):
        """Test counting nqp.nqp: 24 lines, 14 code, 8 comments, 2 blanks"""
        test_file = test_data_dir / "nqp.nqp"
        expected = {'lines': 24, 'code': 14, 'comments': 8, 'blanks': 2}
        
        # Determine CLI type and output format
        is_tokei = detect_cli_type(str(tokei_binary))
        
        if is_tokei:
            # tokei uses --output json
            result = tokei_binary.run("--output", "json", str(test_file), capture_output=True, text=True)
        else:
            # scc uses -f json
            result = tokei_binary.run("-f", "json", str(test_file), capture_output=True, text=True)
        
        assert result.returncode == 0, f"CLI failed: {result.stderr}"
        
        actual = parse_cli_output(result.stdout, is_tokei)
        assert actual is not None, f"Failed to parse output: {result.stdout[:200]}"
        
        assert actual["lines"] == expected["lines"], f'Lines: expected {expected["lines"]}, got {actual["lines"]}'
        assert actual["code"] == expected["code"], f'Code: expected {expected["code"]}, got {actual["code"]}'
        assert actual["comments"] == expected["comments"], f'Comments: expected {expected["comments"]}, got {actual["comments"]}'
        assert actual["blanks"] == expected["blanks"], f'Blanks: expected {expected["blanks"]}, got {actual["blanks"]}'

    def test_odin(self, tokei_binary, test_data_dir):
        """Test counting odin.odin: 29 lines, 17 code, 7 comments, 5 blanks"""
        test_file = test_data_dir / "odin.odin"
        expected = {'lines': 29, 'code': 17, 'comments': 7, 'blanks': 5}
        
        # Determine CLI type and output format
        is_tokei = detect_cli_type(str(tokei_binary))
        
        if is_tokei:
            # tokei uses --output json
            result = tokei_binary.run("--output", "json", str(test_file), capture_output=True, text=True)
        else:
            # scc uses -f json
            result = tokei_binary.run("-f", "json", str(test_file), capture_output=True, text=True)
        
        assert result.returncode == 0, f"CLI failed: {result.stderr}"
        
        actual = parse_cli_output(result.stdout, is_tokei)
        assert actual is not None, f"Failed to parse output: {result.stdout[:200]}"
        
        assert actual["lines"] == expected["lines"], f'Lines: expected {expected["lines"]}, got {actual["lines"]}'
        assert actual["code"] == expected["code"], f'Code: expected {expected["code"]}, got {actual["code"]}'
        assert actual["comments"] == expected["comments"], f'Comments: expected {expected["comments"]}, got {actual["comments"]}'
        assert actual["blanks"] == expected["blanks"], f'Blanks: expected {expected["blanks"]}, got {actual["blanks"]}'

    def test_open_policy_agent(self, tokei_binary, test_data_dir):
        """Test counting open_policy_agent.rego: 13 lines, 8 code, 3 comments, 2 blanks"""
        test_file = test_data_dir / "open_policy_agent.rego"
        expected = {'lines': 13, 'code': 8, 'comments': 3, 'blanks': 2}
        
        # Determine CLI type and output format
        is_tokei = detect_cli_type(str(tokei_binary))
        
        if is_tokei:
            # tokei uses --output json
            result = tokei_binary.run("--output", "json", str(test_file), capture_output=True, text=True)
        else:
            # scc uses -f json
            result = tokei_binary.run("-f", "json", str(test_file), capture_output=True, text=True)
        
        assert result.returncode == 0, f"CLI failed: {result.stderr}"
        
        actual = parse_cli_output(result.stdout, is_tokei)
        assert actual is not None, f"Failed to parse output: {result.stdout[:200]}"
        
        assert actual["lines"] == expected["lines"], f'Lines: expected {expected["lines"]}, got {actual["lines"]}'
        assert actual["code"] == expected["code"], f'Code: expected {expected["code"]}, got {actual["code"]}'
        assert actual["comments"] == expected["comments"], f'Comments: expected {expected["comments"]}, got {actual["comments"]}'
        assert actual["blanks"] == expected["blanks"], f'Blanks: expected {expected["blanks"]}, got {actual["blanks"]}'

    def test_openscad(self, tokei_binary, test_data_dir):
        """Test counting openscad.scad: 34 lines, 15 code, 16 comments, 3 blanks"""
        test_file = test_data_dir / "openscad.scad"
        expected = {'lines': 34, 'code': 15, 'comments': 16, 'blanks': 3}
        
        # Determine CLI type and output format
        is_tokei = detect_cli_type(str(tokei_binary))
        
        if is_tokei:
            # tokei uses --output json
            result = tokei_binary.run("--output", "json", str(test_file), capture_output=True, text=True)
        else:
            # scc uses -f json
            result = tokei_binary.run("-f", "json", str(test_file), capture_output=True, text=True)
        
        assert result.returncode == 0, f"CLI failed: {result.stderr}"
        
        actual = parse_cli_output(result.stdout, is_tokei)
        assert actual is not None, f"Failed to parse output: {result.stdout[:200]}"
        
        assert actual["lines"] == expected["lines"], f'Lines: expected {expected["lines"]}, got {actual["lines"]}'
        assert actual["code"] == expected["code"], f'Code: expected {expected["code"]}, got {actual["code"]}'
        assert actual["comments"] == expected["comments"], f'Comments: expected {expected["comments"]}, got {actual["comments"]}'
        assert actual["blanks"] == expected["blanks"], f'Blanks: expected {expected["blanks"]}, got {actual["blanks"]}'

    def test_opentype(self, tokei_binary, test_data_dir):
        """Test counting opentype.fea: 54 lines, 24 code, 24 comments, 6 blanks"""
        test_file = test_data_dir / "opentype.fea"
        expected = {'lines': 54, 'code': 24, 'comments': 24, 'blanks': 6}
        
        # Determine CLI type and output format
        is_tokei = detect_cli_type(str(tokei_binary))
        
        if is_tokei:
            # tokei uses --output json
            result = tokei_binary.run("--output", "json", str(test_file), capture_output=True, text=True)
        else:
            # scc uses -f json
            result = tokei_binary.run("-f", "json", str(test_file), capture_output=True, text=True)
        
        assert result.returncode == 0, f"CLI failed: {result.stderr}"
        
        actual = parse_cli_output(result.stdout, is_tokei)
        assert actual is not None, f"Failed to parse output: {result.stdout[:200]}"
        
        assert actual["lines"] == expected["lines"], f'Lines: expected {expected["lines"]}, got {actual["lines"]}'
        assert actual["code"] == expected["code"], f'Code: expected {expected["code"]}, got {actual["code"]}'
        assert actual["comments"] == expected["comments"], f'Comments: expected {expected["comments"]}, got {actual["comments"]}'
        assert actual["blanks"] == expected["blanks"], f'Blanks: expected {expected["blanks"]}, got {actual["blanks"]}'

    def test_org_mode(self, tokei_binary, test_data_dir):
        """Test counting org_mode.org: 13 lines, 7 code, 2 comments, 4 blanks"""
        test_file = test_data_dir / "org_mode.org"
        expected = {'lines': 13, 'code': 7, 'comments': 2, 'blanks': 4}
        
        # Determine CLI type and output format
        is_tokei = detect_cli_type(str(tokei_binary))
        
        if is_tokei:
            # tokei uses --output json
            result = tokei_binary.run("--output", "json", str(test_file), capture_output=True, text=True)
        else:
            # scc uses -f json
            result = tokei_binary.run("-f", "json", str(test_file), capture_output=True, text=True)
        
        assert result.returncode == 0, f"CLI failed: {result.stderr}"
        
        actual = parse_cli_output(result.stdout, is_tokei)
        assert actual is not None, f"Failed to parse output: {result.stdout[:200]}"
        
        assert actual["lines"] == expected["lines"], f'Lines: expected {expected["lines"]}, got {actual["lines"]}'
        assert actual["code"] == expected["code"], f'Code: expected {expected["code"]}, got {actual["code"]}'
        assert actual["comments"] == expected["comments"], f'Comments: expected {expected["comments"]}, got {actual["comments"]}'
        assert actual["blanks"] == expected["blanks"], f'Blanks: expected {expected["blanks"]}, got {actual["blanks"]}'

    def test_pan(self, tokei_binary, test_data_dir):
        """Test counting pan.pan: 21 lines, 11 code, 4 comments, 6 blanks"""
        test_file = test_data_dir / "pan.pan"
        expected = {'lines': 21, 'code': 11, 'comments': 4, 'blanks': 6}
        
        # Determine CLI type and output format
        is_tokei = detect_cli_type(str(tokei_binary))
        
        if is_tokei:
            # tokei uses --output json
            result = tokei_binary.run("--output", "json", str(test_file), capture_output=True, text=True)
        else:
            # scc uses -f json
            result = tokei_binary.run("-f", "json", str(test_file), capture_output=True, text=True)
        
        assert result.returncode == 0, f"CLI failed: {result.stderr}"
        
        actual = parse_cli_output(result.stdout, is_tokei)
        assert actual is not None, f"Failed to parse output: {result.stdout[:200]}"
        
        assert actual["lines"] == expected["lines"], f'Lines: expected {expected["lines"]}, got {actual["lines"]}'
        assert actual["code"] == expected["code"], f'Code: expected {expected["code"]}, got {actual["code"]}'
        assert actual["comments"] == expected["comments"], f'Comments: expected {expected["comments"]}, got {actual["comments"]}'
        assert actual["blanks"] == expected["blanks"], f'Blanks: expected {expected["blanks"]}, got {actual["blanks"]}'

    def test_pcss(self, tokei_binary, test_data_dir):
        """Test counting pcss.pcss: 14 lines, 6 code, 5 comments, 3 blanks"""
        test_file = test_data_dir / "pcss.pcss"
        expected = {'lines': 14, 'code': 6, 'comments': 5, 'blanks': 3}
        
        # Determine CLI type and output format
        is_tokei = detect_cli_type(str(tokei_binary))
        
        if is_tokei:
            # tokei uses --output json
            result = tokei_binary.run("--output", "json", str(test_file), capture_output=True, text=True)
        else:
            # scc uses -f json
            result = tokei_binary.run("-f", "json", str(test_file), capture_output=True, text=True)
        
        assert result.returncode == 0, f"CLI failed: {result.stderr}"
        
        actual = parse_cli_output(result.stdout, is_tokei)
        assert actual is not None, f"Failed to parse output: {result.stdout[:200]}"
        
        assert actual["lines"] == expected["lines"], f'Lines: expected {expected["lines"]}, got {actual["lines"]}'
        assert actual["code"] == expected["code"], f'Code: expected {expected["code"]}, got {actual["code"]}'
        assert actual["comments"] == expected["comments"], f'Comments: expected {expected["comments"]}, got {actual["comments"]}'
        assert actual["blanks"] == expected["blanks"], f'Blanks: expected {expected["blanks"]}, got {actual["blanks"]}'

    def test_pest(self, tokei_binary, test_data_dir):
        """Test counting pest.pest: 9 lines, 4 code, 3 comments, 2 blanks"""
        test_file = test_data_dir / "pest.pest"
        expected = {'lines': 9, 'code': 4, 'comments': 3, 'blanks': 2}
        
        # Determine CLI type and output format
        is_tokei = detect_cli_type(str(tokei_binary))
        
        if is_tokei:
            # tokei uses --output json
            result = tokei_binary.run("--output", "json", str(test_file), capture_output=True, text=True)
        else:
            # scc uses -f json
            result = tokei_binary.run("-f", "json", str(test_file), capture_output=True, text=True)
        
        assert result.returncode == 0, f"CLI failed: {result.stderr}"
        
        actual = parse_cli_output(result.stdout, is_tokei)
        assert actual is not None, f"Failed to parse output: {result.stdout[:200]}"
        
        assert actual["lines"] == expected["lines"], f'Lines: expected {expected["lines"]}, got {actual["lines"]}'
        assert actual["code"] == expected["code"], f'Code: expected {expected["code"]}, got {actual["code"]}'
        assert actual["comments"] == expected["comments"], f'Comments: expected {expected["comments"]}, got {actual["comments"]}'
        assert actual["blanks"] == expected["blanks"], f'Blanks: expected {expected["blanks"]}, got {actual["blanks"]}'

    def test_phix(self, tokei_binary, test_data_dir):
        """Test counting phix.e: 40 lines, 25 code, 8 comments, 7 blanks"""
        test_file = test_data_dir / "phix.e"
        expected = {'lines': 40, 'code': 25, 'comments': 8, 'blanks': 7}
        
        # Determine CLI type and output format
        is_tokei = detect_cli_type(str(tokei_binary))
        
        if is_tokei:
            # tokei uses --output json
            result = tokei_binary.run("--output", "json", str(test_file), capture_output=True, text=True)
        else:
            # scc uses -f json
            result = tokei_binary.run("-f", "json", str(test_file), capture_output=True, text=True)
        
        assert result.returncode == 0, f"CLI failed: {result.stderr}"
        
        actual = parse_cli_output(result.stdout, is_tokei)
        assert actual is not None, f"Failed to parse output: {result.stdout[:200]}"
        
        assert actual["lines"] == expected["lines"], f'Lines: expected {expected["lines"]}, got {actual["lines"]}'
        assert actual["code"] == expected["code"], f'Code: expected {expected["code"]}, got {actual["code"]}'
        assert actual["comments"] == expected["comments"], f'Comments: expected {expected["comments"]}, got {actual["comments"]}'
        assert actual["blanks"] == expected["blanks"], f'Blanks: expected {expected["blanks"]}, got {actual["blanks"]}'

    def test_plantuml(self, tokei_binary, test_data_dir):
        """Test counting plantuml.puml: 35 lines, 10 code, 13 comments, 12 blanks"""
        test_file = test_data_dir / "plantuml.puml"
        expected = {'lines': 35, 'code': 10, 'comments': 13, 'blanks': 12}
        
        # Determine CLI type and output format
        is_tokei = detect_cli_type(str(tokei_binary))
        
        if is_tokei:
            # tokei uses --output json
            result = tokei_binary.run("--output", "json", str(test_file), capture_output=True, text=True)
        else:
            # scc uses -f json
            result = tokei_binary.run("-f", "json", str(test_file), capture_output=True, text=True)
        
        assert result.returncode == 0, f"CLI failed: {result.stderr}"
        
        actual = parse_cli_output(result.stdout, is_tokei)
        assert actual is not None, f"Failed to parse output: {result.stdout[:200]}"
        
        assert actual["lines"] == expected["lines"], f'Lines: expected {expected["lines"]}, got {actual["lines"]}'
        assert actual["code"] == expected["code"], f'Code: expected {expected["code"]}, got {actual["code"]}'
        assert actual["comments"] == expected["comments"], f'Comments: expected {expected["comments"]}, got {actual["comments"]}'
        assert actual["blanks"] == expected["blanks"], f'Blanks: expected {expected["blanks"]}, got {actual["blanks"]}'

    def test_pofile(self, tokei_binary, test_data_dir):
        """Test counting pofile.po: 14 lines, 6 code, 5 comments, 3 blanks"""
        test_file = test_data_dir / "pofile.po"
        expected = {'lines': 14, 'code': 6, 'comments': 5, 'blanks': 3}
        
        # Determine CLI type and output format
        is_tokei = detect_cli_type(str(tokei_binary))
        
        if is_tokei:
            # tokei uses --output json
            result = tokei_binary.run("--output", "json", str(test_file), capture_output=True, text=True)
        else:
            # scc uses -f json
            result = tokei_binary.run("-f", "json", str(test_file), capture_output=True, text=True)
        
        assert result.returncode == 0, f"CLI failed: {result.stderr}"
        
        actual = parse_cli_output(result.stdout, is_tokei)
        assert actual is not None, f"Failed to parse output: {result.stdout[:200]}"
        
        assert actual["lines"] == expected["lines"], f'Lines: expected {expected["lines"]}, got {actual["lines"]}'
        assert actual["code"] == expected["code"], f'Code: expected {expected["code"]}, got {actual["code"]}'
        assert actual["comments"] == expected["comments"], f'Comments: expected {expected["comments"]}, got {actual["comments"]}'
        assert actual["blanks"] == expected["blanks"], f'Blanks: expected {expected["blanks"]}, got {actual["blanks"]}'

    def test_pofile_pot(self, tokei_binary, test_data_dir):
        """Test counting pofile_pot.pot: 17 lines, 8 code, 5 comments, 4 blanks"""
        test_file = test_data_dir / "pofile_pot.pot"
        expected = {'lines': 17, 'code': 8, 'comments': 5, 'blanks': 4}
        
        # Determine CLI type and output format
        is_tokei = detect_cli_type(str(tokei_binary))
        
        if is_tokei:
            # tokei uses --output json
            result = tokei_binary.run("--output", "json", str(test_file), capture_output=True, text=True)
        else:
            # scc uses -f json
            result = tokei_binary.run("-f", "json", str(test_file), capture_output=True, text=True)
        
        assert result.returncode == 0, f"CLI failed: {result.stderr}"
        
        actual = parse_cli_output(result.stdout, is_tokei)
        assert actual is not None, f"Failed to parse output: {result.stdout[:200]}"
        
        assert actual["lines"] == expected["lines"], f'Lines: expected {expected["lines"]}, got {actual["lines"]}'
        assert actual["code"] == expected["code"], f'Code: expected {expected["code"]}, got {actual["code"]}'
        assert actual["comments"] == expected["comments"], f'Comments: expected {expected["comments"]}, got {actual["comments"]}'
        assert actual["blanks"] == expected["blanks"], f'Blanks: expected {expected["blanks"]}, got {actual["blanks"]}'

    def test_poke(self, tokei_binary, test_data_dir):
        """Test counting poke.pk: 4 lines, 2 code, 1 comments, 1 blanks"""
        test_file = test_data_dir / "poke.pk"
        expected = {'lines': 4, 'code': 2, 'comments': 1, 'blanks': 1}
        
        # Determine CLI type and output format
        is_tokei = detect_cli_type(str(tokei_binary))
        
        if is_tokei:
            # tokei uses --output json
            result = tokei_binary.run("--output", "json", str(test_file), capture_output=True, text=True)
        else:
            # scc uses -f json
            result = tokei_binary.run("-f", "json", str(test_file), capture_output=True, text=True)
        
        assert result.returncode == 0, f"CLI failed: {result.stderr}"
        
        actual = parse_cli_output(result.stdout, is_tokei)
        assert actual is not None, f"Failed to parse output: {result.stdout[:200]}"
        
        assert actual["lines"] == expected["lines"], f'Lines: expected {expected["lines"]}, got {actual["lines"]}'
        assert actual["code"] == expected["code"], f'Code: expected {expected["code"]}, got {actual["code"]}'
        assert actual["comments"] == expected["comments"], f'Comments: expected {expected["comments"]}, got {actual["comments"]}'
        assert actual["blanks"] == expected["blanks"], f'Blanks: expected {expected["blanks"]}, got {actual["blanks"]}'

    def test_pony(self, tokei_binary, test_data_dir):
        """Test counting pony.pony: 12 lines, 7 code, 3 comments, 2 blanks"""
        test_file = test_data_dir / "pony.pony"
        expected = {'lines': 12, 'code': 7, 'comments': 3, 'blanks': 2}
        
        # Determine CLI type and output format
        is_tokei = detect_cli_type(str(tokei_binary))
        
        if is_tokei:
            # tokei uses --output json
            result = tokei_binary.run("--output", "json", str(test_file), capture_output=True, text=True)
        else:
            # scc uses -f json
            result = tokei_binary.run("-f", "json", str(test_file), capture_output=True, text=True)
        
        assert result.returncode == 0, f"CLI failed: {result.stderr}"
        
        actual = parse_cli_output(result.stdout, is_tokei)
        assert actual is not None, f"Failed to parse output: {result.stdout[:200]}"
        
        assert actual["lines"] == expected["lines"], f'Lines: expected {expected["lines"]}, got {actual["lines"]}'
        assert actual["code"] == expected["code"], f'Code: expected {expected["code"]}, got {actual["code"]}'
        assert actual["comments"] == expected["comments"], f'Comments: expected {expected["comments"]}, got {actual["comments"]}'
        assert actual["blanks"] == expected["blanks"], f'Blanks: expected {expected["blanks"]}, got {actual["blanks"]}'

    def test_postcss(self, tokei_binary, test_data_dir):
        """Test counting postcss.sss: 27 lines, 18 code, 4 comments, 5 blanks"""
        test_file = test_data_dir / "postcss.sss"
        expected = {'lines': 27, 'code': 18, 'comments': 4, 'blanks': 5}
        
        # Determine CLI type and output format
        is_tokei = detect_cli_type(str(tokei_binary))
        
        if is_tokei:
            # tokei uses --output json
            result = tokei_binary.run("--output", "json", str(test_file), capture_output=True, text=True)
        else:
            # scc uses -f json
            result = tokei_binary.run("-f", "json", str(test_file), capture_output=True, text=True)
        
        assert result.returncode == 0, f"CLI failed: {result.stderr}"
        
        actual = parse_cli_output(result.stdout, is_tokei)
        assert actual is not None, f"Failed to parse output: {result.stdout[:200]}"
        
        assert actual["lines"] == expected["lines"], f'Lines: expected {expected["lines"]}, got {actual["lines"]}'
        assert actual["code"] == expected["code"], f'Code: expected {expected["code"]}, got {actual["code"]}'
        assert actual["comments"] == expected["comments"], f'Comments: expected {expected["comments"]}, got {actual["comments"]}'
        assert actual["blanks"] == expected["blanks"], f'Blanks: expected {expected["blanks"]}, got {actual["blanks"]}'

    def test_powershell(self, tokei_binary, test_data_dir):
        """Test counting powershell.ps1: 17 lines, 9 code, 4 comments, 4 blanks"""
        test_file = test_data_dir / "powershell.ps1"
        expected = {'lines': 17, 'code': 9, 'comments': 4, 'blanks': 4}
        
        # Determine CLI type and output format
        is_tokei = detect_cli_type(str(tokei_binary))
        
        if is_tokei:
            # tokei uses --output json
            result = tokei_binary.run("--output", "json", str(test_file), capture_output=True, text=True)
        else:
            # scc uses -f json
            result = tokei_binary.run("-f", "json", str(test_file), capture_output=True, text=True)
        
        assert result.returncode == 0, f"CLI failed: {result.stderr}"
        
        actual = parse_cli_output(result.stdout, is_tokei)
        assert actual is not None, f"Failed to parse output: {result.stdout[:200]}"
        
        assert actual["lines"] == expected["lines"], f'Lines: expected {expected["lines"]}, got {actual["lines"]}'
        assert actual["code"] == expected["code"], f'Code: expected {expected["code"]}, got {actual["code"]}'
        assert actual["comments"] == expected["comments"], f'Comments: expected {expected["comments"]}, got {actual["comments"]}'
        assert actual["blanks"] == expected["blanks"], f'Blanks: expected {expected["blanks"]}, got {actual["blanks"]}'

    def test_pug(self, tokei_binary, test_data_dir):
        """Test counting pug.pug: 13 lines, 8 code, 3 comments, 2 blanks"""
        test_file = test_data_dir / "pug.pug"
        expected = {'lines': 13, 'code': 8, 'comments': 3, 'blanks': 2}
        
        # Determine CLI type and output format
        is_tokei = detect_cli_type(str(tokei_binary))
        
        if is_tokei:
            # tokei uses --output json
            result = tokei_binary.run("--output", "json", str(test_file), capture_output=True, text=True)
        else:
            # scc uses -f json
            result = tokei_binary.run("-f", "json", str(test_file), capture_output=True, text=True)
        
        assert result.returncode == 0, f"CLI failed: {result.stderr}"
        
        actual = parse_cli_output(result.stdout, is_tokei)
        assert actual is not None, f"Failed to parse output: {result.stdout[:200]}"
        
        assert actual["lines"] == expected["lines"], f'Lines: expected {expected["lines"]}, got {actual["lines"]}'
        assert actual["code"] == expected["code"], f'Code: expected {expected["code"]}, got {actual["code"]}'
        assert actual["comments"] == expected["comments"], f'Comments: expected {expected["comments"]}, got {actual["comments"]}'
        assert actual["blanks"] == expected["blanks"], f'Blanks: expected {expected["blanks"]}, got {actual["blanks"]}'

    def test_puppet(self, tokei_binary, test_data_dir):
        """Test counting puppet.pp: 18 lines, 14 code, 3 comments, 1 blanks"""
        test_file = test_data_dir / "puppet.pp"
        expected = {'lines': 18, 'code': 14, 'comments': 3, 'blanks': 1}
        
        # Determine CLI type and output format
        is_tokei = detect_cli_type(str(tokei_binary))
        
        if is_tokei:
            # tokei uses --output json
            result = tokei_binary.run("--output", "json", str(test_file), capture_output=True, text=True)
        else:
            # scc uses -f json
            result = tokei_binary.run("-f", "json", str(test_file), capture_output=True, text=True)
        
        assert result.returncode == 0, f"CLI failed: {result.stderr}"
        
        actual = parse_cli_output(result.stdout, is_tokei)
        assert actual is not None, f"Failed to parse output: {result.stdout[:200]}"
        
        assert actual["lines"] == expected["lines"], f'Lines: expected {expected["lines"]}, got {actual["lines"]}'
        assert actual["code"] == expected["code"], f'Code: expected {expected["code"]}, got {actual["code"]}'
        assert actual["comments"] == expected["comments"], f'Comments: expected {expected["comments"]}, got {actual["comments"]}'
        assert actual["blanks"] == expected["blanks"], f'Blanks: expected {expected["blanks"]}, got {actual["blanks"]}'

    def test_pyret(self, tokei_binary, test_data_dir):
        """Test counting pyret.arr: 22 lines, 9 code, 8 comments, 5 blanks"""
        test_file = test_data_dir / "pyret.arr"
        expected = {'lines': 22, 'code': 9, 'comments': 8, 'blanks': 5}
        
        # Determine CLI type and output format
        is_tokei = detect_cli_type(str(tokei_binary))
        
        if is_tokei:
            # tokei uses --output json
            result = tokei_binary.run("--output", "json", str(test_file), capture_output=True, text=True)
        else:
            # scc uses -f json
            result = tokei_binary.run("-f", "json", str(test_file), capture_output=True, text=True)
        
        assert result.returncode == 0, f"CLI failed: {result.stderr}"
        
        actual = parse_cli_output(result.stdout, is_tokei)
        assert actual is not None, f"Failed to parse output: {result.stdout[:200]}"
        
        assert actual["lines"] == expected["lines"], f'Lines: expected {expected["lines"]}, got {actual["lines"]}'
        assert actual["code"] == expected["code"], f'Code: expected {expected["code"]}, got {actual["code"]}'
        assert actual["comments"] == expected["comments"], f'Comments: expected {expected["comments"]}, got {actual["comments"]}'
        assert actual["blanks"] == expected["blanks"], f'Blanks: expected {expected["blanks"]}, got {actual["blanks"]}'

    def test_q(self, tokei_binary, test_data_dir):
        """Test counting q.q: 14 lines, 5 code, 5 comments, 4 blanks"""
        test_file = test_data_dir / "q.q"
        expected = {'lines': 14, 'code': 5, 'comments': 5, 'blanks': 4}
        
        # Determine CLI type and output format
        is_tokei = detect_cli_type(str(tokei_binary))
        
        if is_tokei:
            # tokei uses --output json
            result = tokei_binary.run("--output", "json", str(test_file), capture_output=True, text=True)
        else:
            # scc uses -f json
            result = tokei_binary.run("-f", "json", str(test_file), capture_output=True, text=True)
        
        assert result.returncode == 0, f"CLI failed: {result.stderr}"
        
        actual = parse_cli_output(result.stdout, is_tokei)
        assert actual is not None, f"Failed to parse output: {result.stdout[:200]}"
        
        assert actual["lines"] == expected["lines"], f'Lines: expected {expected["lines"]}, got {actual["lines"]}'
        assert actual["code"] == expected["code"], f'Code: expected {expected["code"]}, got {actual["code"]}'
        assert actual["comments"] == expected["comments"], f'Comments: expected {expected["comments"]}, got {actual["comments"]}'
        assert actual["blanks"] == expected["blanks"], f'Blanks: expected {expected["blanks"]}, got {actual["blanks"]}'

    def test_qml(self, tokei_binary, test_data_dir):
        """Test counting qml.qml: 20 lines, 11 code, 5 comments, 4 blanks"""
        test_file = test_data_dir / "qml.qml"
        expected = {'lines': 20, 'code': 11, 'comments': 5, 'blanks': 4}
        
        # Determine CLI type and output format
        is_tokei = detect_cli_type(str(tokei_binary))
        
        if is_tokei:
            # tokei uses --output json
            result = tokei_binary.run("--output", "json", str(test_file), capture_output=True, text=True)
        else:
            # scc uses -f json
            result = tokei_binary.run("-f", "json", str(test_file), capture_output=True, text=True)
        
        assert result.returncode == 0, f"CLI failed: {result.stderr}"
        
        actual = parse_cli_output(result.stdout, is_tokei)
        assert actual is not None, f"Failed to parse output: {result.stdout[:200]}"
        
        assert actual["lines"] == expected["lines"], f'Lines: expected {expected["lines"]}, got {actual["lines"]}'
        assert actual["code"] == expected["code"], f'Code: expected {expected["code"]}, got {actual["code"]}'
        assert actual["comments"] == expected["comments"], f'Comments: expected {expected["comments"]}, got {actual["comments"]}'
        assert actual["blanks"] == expected["blanks"], f'Blanks: expected {expected["blanks"]}, got {actual["blanks"]}'

    def test_racket(self, tokei_binary, test_data_dir):
        """Test counting racket.rkt: 40 lines, 15 code, 14 comments, 11 blanks"""
        test_file = test_data_dir / "racket.rkt"
        expected = {'lines': 40, 'code': 15, 'comments': 14, 'blanks': 11}
        
        # Determine CLI type and output format
        is_tokei = detect_cli_type(str(tokei_binary))
        
        if is_tokei:
            # tokei uses --output json
            result = tokei_binary.run("--output", "json", str(test_file), capture_output=True, text=True)
        else:
            # scc uses -f json
            result = tokei_binary.run("-f", "json", str(test_file), capture_output=True, text=True)
        
        assert result.returncode == 0, f"CLI failed: {result.stderr}"
        
        actual = parse_cli_output(result.stdout, is_tokei)
        assert actual is not None, f"Failed to parse output: {result.stdout[:200]}"
        
        assert actual["lines"] == expected["lines"], f'Lines: expected {expected["lines"]}, got {actual["lines"]}'
        assert actual["code"] == expected["code"], f'Code: expected {expected["code"]}, got {actual["code"]}'
        assert actual["comments"] == expected["comments"], f'Comments: expected {expected["comments"]}, got {actual["comments"]}'
        assert actual["blanks"] == expected["blanks"], f'Blanks: expected {expected["blanks"]}, got {actual["blanks"]}'

    def test_raku(self, tokei_binary, test_data_dir):
        """Test counting raku.raku: 49 lines, 37 code, 6 comments, 6 blanks"""
        test_file = test_data_dir / "raku.raku"
        expected = {'lines': 49, 'code': 37, 'comments': 6, 'blanks': 6}
        
        # Determine CLI type and output format
        is_tokei = detect_cli_type(str(tokei_binary))
        
        if is_tokei:
            # tokei uses --output json
            result = tokei_binary.run("--output", "json", str(test_file), capture_output=True, text=True)
        else:
            # scc uses -f json
            result = tokei_binary.run("-f", "json", str(test_file), capture_output=True, text=True)
        
        assert result.returncode == 0, f"CLI failed: {result.stderr}"
        
        actual = parse_cli_output(result.stdout, is_tokei)
        assert actual is not None, f"Failed to parse output: {result.stdout[:200]}"
        
        assert actual["lines"] == expected["lines"], f'Lines: expected {expected["lines"]}, got {actual["lines"]}'
        assert actual["code"] == expected["code"], f'Code: expected {expected["code"]}, got {actual["code"]}'
        assert actual["comments"] == expected["comments"], f'Comments: expected {expected["comments"]}, got {actual["comments"]}'
        assert actual["blanks"] == expected["blanks"], f'Blanks: expected {expected["blanks"]}, got {actual["blanks"]}'

    def test_razor(self, tokei_binary, test_data_dir):
        """Test counting razor.cshtml: 55 lines, 35 code, 15 comments, 5 blanks"""
        test_file = test_data_dir / "razor.cshtml"
        expected = {'lines': 55, 'code': 35, 'comments': 15, 'blanks': 5}
        
        # Determine CLI type and output format
        is_tokei = detect_cli_type(str(tokei_binary))
        
        if is_tokei:
            # tokei uses --output json
            result = tokei_binary.run("--output", "json", str(test_file), capture_output=True, text=True)
        else:
            # scc uses -f json
            result = tokei_binary.run("-f", "json", str(test_file), capture_output=True, text=True)
        
        assert result.returncode == 0, f"CLI failed: {result.stderr}"
        
        actual = parse_cli_output(result.stdout, is_tokei)
        assert actual is not None, f"Failed to parse output: {result.stdout[:200]}"
        
        assert actual["lines"] == expected["lines"], f'Lines: expected {expected["lines"]}, got {actual["lines"]}'
        assert actual["code"] == expected["code"], f'Code: expected {expected["code"]}, got {actual["code"]}'
        assert actual["comments"] == expected["comments"], f'Comments: expected {expected["comments"]}, got {actual["comments"]}'
        assert actual["blanks"] == expected["blanks"], f'Blanks: expected {expected["blanks"]}, got {actual["blanks"]}'

    def test_razorcomponent(self, tokei_binary, test_data_dir):
        """Test counting razorcomponent.razor: 45 lines, 16 code, 21 comments, 8 blanks"""
        test_file = test_data_dir / "razorcomponent.razor"
        expected = {'lines': 45, 'code': 16, 'comments': 21, 'blanks': 8}
        
        # Determine CLI type and output format
        is_tokei = detect_cli_type(str(tokei_binary))
        
        if is_tokei:
            # tokei uses --output json
            result = tokei_binary.run("--output", "json", str(test_file), capture_output=True, text=True)
        else:
            # scc uses -f json
            result = tokei_binary.run("-f", "json", str(test_file), capture_output=True, text=True)
        
        assert result.returncode == 0, f"CLI failed: {result.stderr}"
        
        actual = parse_cli_output(result.stdout, is_tokei)
        assert actual is not None, f"Failed to parse output: {result.stdout[:200]}"
        
        assert actual["lines"] == expected["lines"], f'Lines: expected {expected["lines"]}, got {actual["lines"]}'
        assert actual["code"] == expected["code"], f'Code: expected {expected["code"]}, got {actual["code"]}'
        assert actual["comments"] == expected["comments"], f'Comments: expected {expected["comments"]}, got {actual["comments"]}'
        assert actual["blanks"] == expected["blanks"], f'Blanks: expected {expected["blanks"]}, got {actual["blanks"]}'

    def test_redscript(self, tokei_binary, test_data_dir):
        """Test counting redscript.reds: 75 lines, 47 code, 20 comments, 8 blanks"""
        test_file = test_data_dir / "redscript.reds"
        expected = {'lines': 75, 'code': 47, 'comments': 20, 'blanks': 8}
        
        # Determine CLI type and output format
        is_tokei = detect_cli_type(str(tokei_binary))
        
        if is_tokei:
            # tokei uses --output json
            result = tokei_binary.run("--output", "json", str(test_file), capture_output=True, text=True)
        else:
            # scc uses -f json
            result = tokei_binary.run("-f", "json", str(test_file), capture_output=True, text=True)
        
        assert result.returncode == 0, f"CLI failed: {result.stderr}"
        
        actual = parse_cli_output(result.stdout, is_tokei)
        assert actual is not None, f"Failed to parse output: {result.stdout[:200]}"
        
        assert actual["lines"] == expected["lines"], f'Lines: expected {expected["lines"]}, got {actual["lines"]}'
        assert actual["code"] == expected["code"], f'Code: expected {expected["code"]}, got {actual["code"]}'
        assert actual["comments"] == expected["comments"], f'Comments: expected {expected["comments"]}, got {actual["comments"]}'
        assert actual["blanks"] == expected["blanks"], f'Blanks: expected {expected["blanks"]}, got {actual["blanks"]}'

    def test_renpy(self, tokei_binary, test_data_dir):
        """Test counting renpy.rpy: 32 lines, 8 code, 9 comments, 15 blanks"""
        test_file = test_data_dir / "renpy.rpy"
        expected = {'lines': 32, 'code': 8, 'comments': 9, 'blanks': 15}
        
        # Determine CLI type and output format
        is_tokei = detect_cli_type(str(tokei_binary))
        
        if is_tokei:
            # tokei uses --output json
            result = tokei_binary.run("--output", "json", str(test_file), capture_output=True, text=True)
        else:
            # scc uses -f json
            result = tokei_binary.run("-f", "json", str(test_file), capture_output=True, text=True)
        
        assert result.returncode == 0, f"CLI failed: {result.stderr}"
        
        actual = parse_cli_output(result.stdout, is_tokei)
        assert actual is not None, f"Failed to parse output: {result.stdout[:200]}"
        
        assert actual["lines"] == expected["lines"], f'Lines: expected {expected["lines"]}, got {actual["lines"]}'
        assert actual["code"] == expected["code"], f'Code: expected {expected["code"]}, got {actual["code"]}'
        assert actual["comments"] == expected["comments"], f'Comments: expected {expected["comments"]}, got {actual["comments"]}'
        assert actual["blanks"] == expected["blanks"], f'Blanks: expected {expected["blanks"]}, got {actual["blanks"]}'

    def test_roc(self, tokei_binary, test_data_dir):
        """Test counting roc.roc: 36 lines, 18 code, 10 comments, 8 blanks"""
        test_file = test_data_dir / "roc.roc"
        expected = {'lines': 36, 'code': 18, 'comments': 10, 'blanks': 8}
        
        # Determine CLI type and output format
        is_tokei = detect_cli_type(str(tokei_binary))
        
        if is_tokei:
            # tokei uses --output json
            result = tokei_binary.run("--output", "json", str(test_file), capture_output=True, text=True)
        else:
            # scc uses -f json
            result = tokei_binary.run("-f", "json", str(test_file), capture_output=True, text=True)
        
        assert result.returncode == 0, f"CLI failed: {result.stderr}"
        
        actual = parse_cli_output(result.stdout, is_tokei)
        assert actual is not None, f"Failed to parse output: {result.stdout[:200]}"
        
        assert actual["lines"] == expected["lines"], f'Lines: expected {expected["lines"]}, got {actual["lines"]}'
        assert actual["code"] == expected["code"], f'Code: expected {expected["code"]}, got {actual["code"]}'
        assert actual["comments"] == expected["comments"], f'Comments: expected {expected["comments"]}, got {actual["comments"]}'
        assert actual["blanks"] == expected["blanks"], f'Blanks: expected {expected["blanks"]}, got {actual["blanks"]}'

    def test_ron(self, tokei_binary, test_data_dir):
        """Test counting ron.ron: 157 lines, 137 code, 7 comments, 13 blanks"""
        test_file = test_data_dir / "ron.ron"
        expected = {'lines': 157, 'code': 137, 'comments': 7, 'blanks': 13}
        
        # Determine CLI type and output format
        is_tokei = detect_cli_type(str(tokei_binary))
        
        if is_tokei:
            # tokei uses --output json
            result = tokei_binary.run("--output", "json", str(test_file), capture_output=True, text=True)
        else:
            # scc uses -f json
            result = tokei_binary.run("-f", "json", str(test_file), capture_output=True, text=True)
        
        assert result.returncode == 0, f"CLI failed: {result.stderr}"
        
        actual = parse_cli_output(result.stdout, is_tokei)
        assert actual is not None, f"Failed to parse output: {result.stdout[:200]}"
        
        assert actual["lines"] == expected["lines"], f'Lines: expected {expected["lines"]}, got {actual["lines"]}'
        assert actual["code"] == expected["code"], f'Code: expected {expected["code"]}, got {actual["code"]}'
        assert actual["comments"] == expected["comments"], f'Comments: expected {expected["comments"]}, got {actual["comments"]}'
        assert actual["blanks"] == expected["blanks"], f'Blanks: expected {expected["blanks"]}, got {actual["blanks"]}'

    def test_rpmspec(self, tokei_binary, test_data_dir):
        """Test counting rpmspec.spec: 42 lines, 22 code, 4 comments, 16 blanks"""
        test_file = test_data_dir / "rpmspec.spec"
        expected = {'lines': 42, 'code': 22, 'comments': 4, 'blanks': 16}
        
        # Determine CLI type and output format
        is_tokei = detect_cli_type(str(tokei_binary))
        
        if is_tokei:
            # tokei uses --output json
            result = tokei_binary.run("--output", "json", str(test_file), capture_output=True, text=True)
        else:
            # scc uses -f json
            result = tokei_binary.run("-f", "json", str(test_file), capture_output=True, text=True)
        
        assert result.returncode == 0, f"CLI failed: {result.stderr}"
        
        actual = parse_cli_output(result.stdout, is_tokei)
        assert actual is not None, f"Failed to parse output: {result.stdout[:200]}"
        
        assert actual["lines"] == expected["lines"], f'Lines: expected {expected["lines"]}, got {actual["lines"]}'
        assert actual["code"] == expected["code"], f'Code: expected {expected["code"]}, got {actual["code"]}'
        assert actual["comments"] == expected["comments"], f'Comments: expected {expected["comments"]}, got {actual["comments"]}'
        assert actual["blanks"] == expected["blanks"], f'Blanks: expected {expected["blanks"]}, got {actual["blanks"]}'

    def test_ruby_html(self, tokei_binary, test_data_dir):
        """Test counting ruby_html.erb: 34 lines, 21 code, 8 comments, 5 blanks"""
        test_file = test_data_dir / "ruby_html.erb"
        expected = {'lines': 34, 'code': 21, 'comments': 8, 'blanks': 5}
        
        # Determine CLI type and output format
        is_tokei = detect_cli_type(str(tokei_binary))
        
        if is_tokei:
            # tokei uses --output json
            result = tokei_binary.run("--output", "json", str(test_file), capture_output=True, text=True)
        else:
            # scc uses -f json
            result = tokei_binary.run("-f", "json", str(test_file), capture_output=True, text=True)
        
        assert result.returncode == 0, f"CLI failed: {result.stderr}"
        
        actual = parse_cli_output(result.stdout, is_tokei)
        assert actual is not None, f"Failed to parse output: {result.stdout[:200]}"
        
        assert actual["lines"] == expected["lines"], f'Lines: expected {expected["lines"]}, got {actual["lines"]}'
        assert actual["code"] == expected["code"], f'Code: expected {expected["code"]}, got {actual["code"]}'
        assert actual["comments"] == expected["comments"], f'Comments: expected {expected["comments"]}, got {actual["comments"]}'
        assert actual["blanks"] == expected["blanks"], f'Blanks: expected {expected["blanks"]}, got {actual["blanks"]}'

    def test_scheme(self, tokei_binary, test_data_dir):
        """Test counting scheme.scm: 26 lines, 14 code, 4 comments, 8 blanks"""
        test_file = test_data_dir / "scheme.scm"
        expected = {'lines': 26, 'code': 14, 'comments': 4, 'blanks': 8}
        
        # Determine CLI type and output format
        is_tokei = detect_cli_type(str(tokei_binary))
        
        if is_tokei:
            # tokei uses --output json
            result = tokei_binary.run("--output", "json", str(test_file), capture_output=True, text=True)
        else:
            # scc uses -f json
            result = tokei_binary.run("-f", "json", str(test_file), capture_output=True, text=True)
        
        assert result.returncode == 0, f"CLI failed: {result.stderr}"
        
        actual = parse_cli_output(result.stdout, is_tokei)
        assert actual is not None, f"Failed to parse output: {result.stdout[:200]}"
        
        assert actual["lines"] == expected["lines"], f'Lines: expected {expected["lines"]}, got {actual["lines"]}'
        assert actual["code"] == expected["code"], f'Code: expected {expected["code"]}, got {actual["code"]}'
        assert actual["comments"] == expected["comments"], f'Comments: expected {expected["comments"]}, got {actual["comments"]}'
        assert actual["blanks"] == expected["blanks"], f'Blanks: expected {expected["blanks"]}, got {actual["blanks"]}'

    def test_shaderlab(self, tokei_binary, test_data_dir):
        """Test counting shaderlab.shader: 43 lines, 31 code, 8 comments, 4 blanks"""
        test_file = test_data_dir / "shaderlab.shader"
        expected = {'lines': 43, 'code': 31, 'comments': 8, 'blanks': 4}
        
        # Determine CLI type and output format
        is_tokei = detect_cli_type(str(tokei_binary))
        
        if is_tokei:
            # tokei uses --output json
            result = tokei_binary.run("--output", "json", str(test_file), capture_output=True, text=True)
        else:
            # scc uses -f json
            result = tokei_binary.run("-f", "json", str(test_file), capture_output=True, text=True)
        
        assert result.returncode == 0, f"CLI failed: {result.stderr}"
        
        actual = parse_cli_output(result.stdout, is_tokei)
        assert actual is not None, f"Failed to parse output: {result.stdout[:200]}"
        
        assert actual["lines"] == expected["lines"], f'Lines: expected {expected["lines"]}, got {actual["lines"]}'
        assert actual["code"] == expected["code"], f'Code: expected {expected["code"]}, got {actual["code"]}'
        assert actual["comments"] == expected["comments"], f'Comments: expected {expected["comments"]}, got {actual["comments"]}'
        assert actual["blanks"] == expected["blanks"], f'Blanks: expected {expected["blanks"]}, got {actual["blanks"]}'

    def test_slang(self, tokei_binary, test_data_dir):
        """Test counting slang.slang: 15 lines, 8 code, 5 comments, 2 blanks"""
        test_file = test_data_dir / "slang.slang"
        expected = {'lines': 15, 'code': 8, 'comments': 5, 'blanks': 2}
        
        # Determine CLI type and output format
        is_tokei = detect_cli_type(str(tokei_binary))
        
        if is_tokei:
            # tokei uses --output json
            result = tokei_binary.run("--output", "json", str(test_file), capture_output=True, text=True)
        else:
            # scc uses -f json
            result = tokei_binary.run("-f", "json", str(test_file), capture_output=True, text=True)
        
        assert result.returncode == 0, f"CLI failed: {result.stderr}"
        
        actual = parse_cli_output(result.stdout, is_tokei)
        assert actual is not None, f"Failed to parse output: {result.stdout[:200]}"
        
        assert actual["lines"] == expected["lines"], f'Lines: expected {expected["lines"]}, got {actual["lines"]}'
        assert actual["code"] == expected["code"], f'Code: expected {expected["code"]}, got {actual["code"]}'
        assert actual["comments"] == expected["comments"], f'Comments: expected {expected["comments"]}, got {actual["comments"]}'
        assert actual["blanks"] == expected["blanks"], f'Blanks: expected {expected["blanks"]}, got {actual["blanks"]}'

    def test_slint(self, tokei_binary, test_data_dir):
        """Test counting slint.slint: 26 lines, 21 code, 2 comments, 3 blanks"""
        test_file = test_data_dir / "slint.slint"
        expected = {'lines': 26, 'code': 21, 'comments': 2, 'blanks': 3}
        
        # Determine CLI type and output format
        is_tokei = detect_cli_type(str(tokei_binary))
        
        if is_tokei:
            # tokei uses --output json
            result = tokei_binary.run("--output", "json", str(test_file), capture_output=True, text=True)
        else:
            # scc uses -f json
            result = tokei_binary.run("-f", "json", str(test_file), capture_output=True, text=True)
        
        assert result.returncode == 0, f"CLI failed: {result.stderr}"
        
        actual = parse_cli_output(result.stdout, is_tokei)
        assert actual is not None, f"Failed to parse output: {result.stdout[:200]}"
        
        assert actual["lines"] == expected["lines"], f'Lines: expected {expected["lines"]}, got {actual["lines"]}'
        assert actual["code"] == expected["code"], f'Code: expected {expected["code"]}, got {actual["code"]}'
        assert actual["comments"] == expected["comments"], f'Comments: expected {expected["comments"]}, got {actual["comments"]}'
        assert actual["blanks"] == expected["blanks"], f'Blanks: expected {expected["blanks"]}, got {actual["blanks"]}'

    def test_solidity(self, tokei_binary, test_data_dir):
        """Test counting solidity.sol: 14 lines, 6 code, 7 comments, 1 blanks"""
        test_file = test_data_dir / "solidity.sol"
        expected = {'lines': 14, 'code': 6, 'comments': 7, 'blanks': 1}
        
        # Determine CLI type and output format
        is_tokei = detect_cli_type(str(tokei_binary))
        
        if is_tokei:
            # tokei uses --output json
            result = tokei_binary.run("--output", "json", str(test_file), capture_output=True, text=True)
        else:
            # scc uses -f json
            result = tokei_binary.run("-f", "json", str(test_file), capture_output=True, text=True)
        
        assert result.returncode == 0, f"CLI failed: {result.stderr}"
        
        actual = parse_cli_output(result.stdout, is_tokei)
        assert actual is not None, f"Failed to parse output: {result.stdout[:200]}"
        
        assert actual["lines"] == expected["lines"], f'Lines: expected {expected["lines"]}, got {actual["lines"]}'
        assert actual["code"] == expected["code"], f'Code: expected {expected["code"]}, got {actual["code"]}'
        assert actual["comments"] == expected["comments"], f'Comments: expected {expected["comments"]}, got {actual["comments"]}'
        assert actual["blanks"] == expected["blanks"], f'Blanks: expected {expected["blanks"]}, got {actual["blanks"]}'

    def test_srecode(self, tokei_binary, test_data_dir):
        """Test counting srecode.srt: 37 lines, 23 code, 2 comments, 12 blanks"""
        test_file = test_data_dir / "srecode.srt"
        expected = {'lines': 37, 'code': 23, 'comments': 2, 'blanks': 12}
        
        # Determine CLI type and output format
        is_tokei = detect_cli_type(str(tokei_binary))
        
        if is_tokei:
            # tokei uses --output json
            result = tokei_binary.run("--output", "json", str(test_file), capture_output=True, text=True)
        else:
            # scc uses -f json
            result = tokei_binary.run("-f", "json", str(test_file), capture_output=True, text=True)
        
        assert result.returncode == 0, f"CLI failed: {result.stderr}"
        
        actual = parse_cli_output(result.stdout, is_tokei)
        assert actual is not None, f"Failed to parse output: {result.stdout[:200]}"
        
        assert actual["lines"] == expected["lines"], f'Lines: expected {expected["lines"]}, got {actual["lines"]}'
        assert actual["code"] == expected["code"], f'Code: expected {expected["code"]}, got {actual["code"]}'
        assert actual["comments"] == expected["comments"], f'Comments: expected {expected["comments"]}, got {actual["comments"]}'
        assert actual["blanks"] == expected["blanks"], f'Blanks: expected {expected["blanks"]}, got {actual["blanks"]}'

    def test_stan(self, tokei_binary, test_data_dir):
        """Test counting stan.stan: 142 lines, 123 code, 17 comments, 2 blanks"""
        test_file = test_data_dir / "stan.stan"
        expected = {'lines': 142, 'code': 123, 'comments': 17, 'blanks': 2}
        
        # Determine CLI type and output format
        is_tokei = detect_cli_type(str(tokei_binary))
        
        if is_tokei:
            # tokei uses --output json
            result = tokei_binary.run("--output", "json", str(test_file), capture_output=True, text=True)
        else:
            # scc uses -f json
            result = tokei_binary.run("-f", "json", str(test_file), capture_output=True, text=True)
        
        assert result.returncode == 0, f"CLI failed: {result.stderr}"
        
        actual = parse_cli_output(result.stdout, is_tokei)
        assert actual is not None, f"Failed to parse output: {result.stdout[:200]}"
        
        assert actual["lines"] == expected["lines"], f'Lines: expected {expected["lines"]}, got {actual["lines"]}'
        assert actual["code"] == expected["code"], f'Code: expected {expected["code"]}, got {actual["code"]}'
        assert actual["comments"] == expected["comments"], f'Comments: expected {expected["comments"]}, got {actual["comments"]}'
        assert actual["blanks"] == expected["blanks"], f'Blanks: expected {expected["blanks"]}, got {actual["blanks"]}'

    def test_stata(self, tokei_binary, test_data_dir):
        """Test counting stata.do: 16 lines, 6 code, 7 comments, 3 blanks"""
        test_file = test_data_dir / "stata.do"
        expected = {'lines': 16, 'code': 6, 'comments': 7, 'blanks': 3}
        
        # Determine CLI type and output format
        is_tokei = detect_cli_type(str(tokei_binary))
        
        if is_tokei:
            # tokei uses --output json
            result = tokei_binary.run("--output", "json", str(test_file), capture_output=True, text=True)
        else:
            # scc uses -f json
            result = tokei_binary.run("-f", "json", str(test_file), capture_output=True, text=True)
        
        assert result.returncode == 0, f"CLI failed: {result.stderr}"
        
        actual = parse_cli_output(result.stdout, is_tokei)
        assert actual is not None, f"Failed to parse output: {result.stdout[:200]}"
        
        assert actual["lines"] == expected["lines"], f'Lines: expected {expected["lines"]}, got {actual["lines"]}'
        assert actual["code"] == expected["code"], f'Code: expected {expected["code"]}, got {actual["code"]}'
        assert actual["comments"] == expected["comments"], f'Comments: expected {expected["comments"]}, got {actual["comments"]}'
        assert actual["blanks"] == expected["blanks"], f'Blanks: expected {expected["blanks"]}, got {actual["blanks"]}'

    def test_stratego(self, tokei_binary, test_data_dir):
        """Test counting stratego.str: 24 lines, 12 code, 6 comments, 6 blanks"""
        test_file = test_data_dir / "stratego.str"
        expected = {'lines': 24, 'code': 12, 'comments': 6, 'blanks': 6}
        
        # Determine CLI type and output format
        is_tokei = detect_cli_type(str(tokei_binary))
        
        if is_tokei:
            # tokei uses --output json
            result = tokei_binary.run("--output", "json", str(test_file), capture_output=True, text=True)
        else:
            # scc uses -f json
            result = tokei_binary.run("-f", "json", str(test_file), capture_output=True, text=True)
        
        assert result.returncode == 0, f"CLI failed: {result.stderr}"
        
        actual = parse_cli_output(result.stdout, is_tokei)
        assert actual is not None, f"Failed to parse output: {result.stdout[:200]}"
        
        assert actual["lines"] == expected["lines"], f'Lines: expected {expected["lines"]}, got {actual["lines"]}'
        assert actual["code"] == expected["code"], f'Code: expected {expected["code"]}, got {actual["code"]}'
        assert actual["comments"] == expected["comments"], f'Comments: expected {expected["comments"]}, got {actual["comments"]}'
        assert actual["blanks"] == expected["blanks"], f'Blanks: expected {expected["blanks"]}, got {actual["blanks"]}'

    def test_stylus(self, tokei_binary, test_data_dir):
        """Test counting stylus.styl: 20 lines, 10 code, 5 comments, 5 blanks"""
        test_file = test_data_dir / "stylus.styl"
        expected = {'lines': 20, 'code': 10, 'comments': 5, 'blanks': 5}
        
        # Determine CLI type and output format
        is_tokei = detect_cli_type(str(tokei_binary))
        
        if is_tokei:
            # tokei uses --output json
            result = tokei_binary.run("--output", "json", str(test_file), capture_output=True, text=True)
        else:
            # scc uses -f json
            result = tokei_binary.run("-f", "json", str(test_file), capture_output=True, text=True)
        
        assert result.returncode == 0, f"CLI failed: {result.stderr}"
        
        actual = parse_cli_output(result.stdout, is_tokei)
        assert actual is not None, f"Failed to parse output: {result.stdout[:200]}"
        
        assert actual["lines"] == expected["lines"], f'Lines: expected {expected["lines"]}, got {actual["lines"]}'
        assert actual["code"] == expected["code"], f'Code: expected {expected["code"]}, got {actual["code"]}'
        assert actual["comments"] == expected["comments"], f'Comments: expected {expected["comments"]}, got {actual["comments"]}'
        assert actual["blanks"] == expected["blanks"], f'Blanks: expected {expected["blanks"]}, got {actual["blanks"]}'

    def test_svelte(self, tokei_binary, test_data_dir):
        """Test counting svelte.svelte: 41 lines, 15 code, 21 comments, 5 blanks"""
        test_file = test_data_dir / "svelte.svelte"
        expected = {'lines': 41, 'code': 15, 'comments': 21, 'blanks': 5}
        
        # Determine CLI type and output format
        is_tokei = detect_cli_type(str(tokei_binary))
        
        if is_tokei:
            # tokei uses --output json
            result = tokei_binary.run("--output", "json", str(test_file), capture_output=True, text=True)
        else:
            # scc uses -f json
            result = tokei_binary.run("-f", "json", str(test_file), capture_output=True, text=True)
        
        assert result.returncode == 0, f"CLI failed: {result.stderr}"
        
        actual = parse_cli_output(result.stdout, is_tokei)
        assert actual is not None, f"Failed to parse output: {result.stdout[:200]}"
        
        assert actual["lines"] == expected["lines"], f'Lines: expected {expected["lines"]}, got {actual["lines"]}'
        assert actual["code"] == expected["code"], f'Code: expected {expected["code"]}, got {actual["code"]}'
        assert actual["comments"] == expected["comments"], f'Comments: expected {expected["comments"]}, got {actual["comments"]}'
        assert actual["blanks"] == expected["blanks"], f'Blanks: expected {expected["blanks"]}, got {actual["blanks"]}'

    def test_swig(self, tokei_binary, test_data_dir):
        """Test counting swig.i: 16 lines, 8 code, 5 comments, 3 blanks"""
        test_file = test_data_dir / "swig.i"
        expected = {'lines': 16, 'code': 8, 'comments': 5, 'blanks': 3}
        
        # Determine CLI type and output format
        is_tokei = detect_cli_type(str(tokei_binary))
        
        if is_tokei:
            # tokei uses --output json
            result = tokei_binary.run("--output", "json", str(test_file), capture_output=True, text=True)
        else:
            # scc uses -f json
            result = tokei_binary.run("-f", "json", str(test_file), capture_output=True, text=True)
        
        assert result.returncode == 0, f"CLI failed: {result.stderr}"
        
        actual = parse_cli_output(result.stdout, is_tokei)
        assert actual is not None, f"Failed to parse output: {result.stdout[:200]}"
        
        assert actual["lines"] == expected["lines"], f'Lines: expected {expected["lines"]}, got {actual["lines"]}'
        assert actual["code"] == expected["code"], f'Code: expected {expected["code"]}, got {actual["code"]}'
        assert actual["comments"] == expected["comments"], f'Comments: expected {expected["comments"]}, got {actual["comments"]}'
        assert actual["blanks"] == expected["blanks"], f'Blanks: expected {expected["blanks"]}, got {actual["blanks"]}'

    def test_tact(self, tokei_binary, test_data_dir):
        """Test counting tact.tact: 20 lines, 12 code, 4 comments, 4 blanks"""
        test_file = test_data_dir / "tact.tact"
        expected = {'lines': 20, 'code': 12, 'comments': 4, 'blanks': 4}
        
        # Determine CLI type and output format
        is_tokei = detect_cli_type(str(tokei_binary))
        
        if is_tokei:
            # tokei uses --output json
            result = tokei_binary.run("--output", "json", str(test_file), capture_output=True, text=True)
        else:
            # scc uses -f json
            result = tokei_binary.run("-f", "json", str(test_file), capture_output=True, text=True)
        
        assert result.returncode == 0, f"CLI failed: {result.stderr}"
        
        actual = parse_cli_output(result.stdout, is_tokei)
        assert actual is not None, f"Failed to parse output: {result.stdout[:200]}"
        
        assert actual["lines"] == expected["lines"], f'Lines: expected {expected["lines"]}, got {actual["lines"]}'
        assert actual["code"] == expected["code"], f'Code: expected {expected["code"]}, got {actual["code"]}'
        assert actual["comments"] == expected["comments"], f'Comments: expected {expected["comments"]}, got {actual["comments"]}'
        assert actual["blanks"] == expected["blanks"], f'Blanks: expected {expected["blanks"]}, got {actual["blanks"]}'

    def test_templ(self, tokei_binary, test_data_dir):
        """Test counting templ.templ: 24 lines, 13 code, 8 comments, 3 blanks"""
        test_file = test_data_dir / "templ.templ"
        expected = {'lines': 24, 'code': 13, 'comments': 8, 'blanks': 3}
        
        # Determine CLI type and output format
        is_tokei = detect_cli_type(str(tokei_binary))
        
        if is_tokei:
            # tokei uses --output json
            result = tokei_binary.run("--output", "json", str(test_file), capture_output=True, text=True)
        else:
            # scc uses -f json
            result = tokei_binary.run("-f", "json", str(test_file), capture_output=True, text=True)
        
        assert result.returncode == 0, f"CLI failed: {result.stderr}"
        
        actual = parse_cli_output(result.stdout, is_tokei)
        assert actual is not None, f"Failed to parse output: {result.stdout[:200]}"
        
        assert actual["lines"] == expected["lines"], f'Lines: expected {expected["lines"]}, got {actual["lines"]}'
        assert actual["code"] == expected["code"], f'Code: expected {expected["code"]}, got {actual["code"]}'
        assert actual["comments"] == expected["comments"], f'Comments: expected {expected["comments"]}, got {actual["comments"]}'
        assert actual["blanks"] == expected["blanks"], f'Blanks: expected {expected["blanks"]}, got {actual["blanks"]}'

    def test_thrift(self, tokei_binary, test_data_dir):
        """Test counting thrift.thrift: 38 lines, 29 code, 2 comments, 7 blanks"""
        test_file = test_data_dir / "thrift.thrift"
        expected = {'lines': 38, 'code': 29, 'comments': 2, 'blanks': 7}
        
        # Determine CLI type and output format
        is_tokei = detect_cli_type(str(tokei_binary))
        
        if is_tokei:
            # tokei uses --output json
            result = tokei_binary.run("--output", "json", str(test_file), capture_output=True, text=True)
        else:
            # scc uses -f json
            result = tokei_binary.run("-f", "json", str(test_file), capture_output=True, text=True)
        
        assert result.returncode == 0, f"CLI failed: {result.stderr}"
        
        actual = parse_cli_output(result.stdout, is_tokei)
        assert actual is not None, f"Failed to parse output: {result.stdout[:200]}"
        
        assert actual["lines"] == expected["lines"], f'Lines: expected {expected["lines"]}, got {actual["lines"]}'
        assert actual["code"] == expected["code"], f'Code: expected {expected["code"]}, got {actual["code"]}'
        assert actual["comments"] == expected["comments"], f'Comments: expected {expected["comments"]}, got {actual["comments"]}'
        assert actual["blanks"] == expected["blanks"], f'Blanks: expected {expected["blanks"]}, got {actual["blanks"]}'

    def test_tsx(self, tokei_binary, test_data_dir):
        """Test counting tsx.tsx: 9 lines, 5 code, 3 comments, 1 blanks"""
        test_file = test_data_dir / "tsx.tsx"
        expected = {'lines': 9, 'code': 5, 'comments': 3, 'blanks': 1}
        
        # Determine CLI type and output format
        is_tokei = detect_cli_type(str(tokei_binary))
        
        if is_tokei:
            # tokei uses --output json
            result = tokei_binary.run("--output", "json", str(test_file), capture_output=True, text=True)
        else:
            # scc uses -f json
            result = tokei_binary.run("-f", "json", str(test_file), capture_output=True, text=True)
        
        assert result.returncode == 0, f"CLI failed: {result.stderr}"
        
        actual = parse_cli_output(result.stdout, is_tokei)
        assert actual is not None, f"Failed to parse output: {result.stdout[:200]}"
        
        assert actual["lines"] == expected["lines"], f'Lines: expected {expected["lines"]}, got {actual["lines"]}'
        assert actual["code"] == expected["code"], f'Code: expected {expected["code"]}, got {actual["code"]}'
        assert actual["comments"] == expected["comments"], f'Comments: expected {expected["comments"]}, got {actual["comments"]}'
        assert actual["blanks"] == expected["blanks"], f'Blanks: expected {expected["blanks"]}, got {actual["blanks"]}'

    def test_ttcn(self, tokei_binary, test_data_dir):
        """Test counting ttcn.ttcn3: 16 lines, 7 code, 6 comments, 3 blanks"""
        test_file = test_data_dir / "ttcn.ttcn3"
        expected = {'lines': 16, 'code': 7, 'comments': 6, 'blanks': 3}
        
        # Determine CLI type and output format
        is_tokei = detect_cli_type(str(tokei_binary))
        
        if is_tokei:
            # tokei uses --output json
            result = tokei_binary.run("--output", "json", str(test_file), capture_output=True, text=True)
        else:
            # scc uses -f json
            result = tokei_binary.run("-f", "json", str(test_file), capture_output=True, text=True)
        
        assert result.returncode == 0, f"CLI failed: {result.stderr}"
        
        actual = parse_cli_output(result.stdout, is_tokei)
        assert actual is not None, f"Failed to parse output: {result.stdout[:200]}"
        
        assert actual["lines"] == expected["lines"], f'Lines: expected {expected["lines"]}, got {actual["lines"]}'
        assert actual["code"] == expected["code"], f'Code: expected {expected["code"]}, got {actual["code"]}'
        assert actual["comments"] == expected["comments"], f'Comments: expected {expected["comments"]}, got {actual["comments"]}'
        assert actual["blanks"] == expected["blanks"], f'Blanks: expected {expected["blanks"]}, got {actual["blanks"]}'

    def test_twig(self, tokei_binary, test_data_dir):
        """Test counting twig.twig: 16 lines, 14 code, 1 comments, 1 blanks"""
        test_file = test_data_dir / "twig.twig"
        expected = {'lines': 16, 'code': 14, 'comments': 1, 'blanks': 1}
        
        # Determine CLI type and output format
        is_tokei = detect_cli_type(str(tokei_binary))
        
        if is_tokei:
            # tokei uses --output json
            result = tokei_binary.run("--output", "json", str(test_file), capture_output=True, text=True)
        else:
            # scc uses -f json
            result = tokei_binary.run("-f", "json", str(test_file), capture_output=True, text=True)
        
        assert result.returncode == 0, f"CLI failed: {result.stderr}"
        
        actual = parse_cli_output(result.stdout, is_tokei)
        assert actual is not None, f"Failed to parse output: {result.stdout[:200]}"
        
        assert actual["lines"] == expected["lines"], f'Lines: expected {expected["lines"]}, got {actual["lines"]}'
        assert actual["code"] == expected["code"], f'Code: expected {expected["code"]}, got {actual["code"]}'
        assert actual["comments"] == expected["comments"], f'Comments: expected {expected["comments"]}, got {actual["comments"]}'
        assert actual["blanks"] == expected["blanks"], f'Blanks: expected {expected["blanks"]}, got {actual["blanks"]}'

    def test_typst(self, tokei_binary, test_data_dir):
        """Test counting typst.typ: 16 lines, 9 code, 3 comments, 4 blanks"""
        test_file = test_data_dir / "typst.typ"
        expected = {'lines': 16, 'code': 9, 'comments': 3, 'blanks': 4}
        
        # Determine CLI type and output format
        is_tokei = detect_cli_type(str(tokei_binary))
        
        if is_tokei:
            # tokei uses --output json
            result = tokei_binary.run("--output", "json", str(test_file), capture_output=True, text=True)
        else:
            # scc uses -f json
            result = tokei_binary.run("-f", "json", str(test_file), capture_output=True, text=True)
        
        assert result.returncode == 0, f"CLI failed: {result.stderr}"
        
        actual = parse_cli_output(result.stdout, is_tokei)
        assert actual is not None, f"Failed to parse output: {result.stdout[:200]}"
        
        assert actual["lines"] == expected["lines"], f'Lines: expected {expected["lines"]}, got {actual["lines"]}'
        assert actual["code"] == expected["code"], f'Code: expected {expected["code"]}, got {actual["code"]}'
        assert actual["comments"] == expected["comments"], f'Comments: expected {expected["comments"]}, got {actual["comments"]}'
        assert actual["blanks"] == expected["blanks"], f'Blanks: expected {expected["blanks"]}, got {actual["blanks"]}'

    def test_uiua(self, tokei_binary, test_data_dir):
        """Test counting uiua.ua: 9 lines, 5 code, 3 comments, 1 blanks"""
        test_file = test_data_dir / "uiua.ua"
        expected = {'lines': 9, 'code': 5, 'comments': 3, 'blanks': 1}
        
        # Determine CLI type and output format
        is_tokei = detect_cli_type(str(tokei_binary))
        
        if is_tokei:
            # tokei uses --output json
            result = tokei_binary.run("--output", "json", str(test_file), capture_output=True, text=True)
        else:
            # scc uses -f json
            result = tokei_binary.run("-f", "json", str(test_file), capture_output=True, text=True)
        
        assert result.returncode == 0, f"CLI failed: {result.stderr}"
        
        actual = parse_cli_output(result.stdout, is_tokei)
        assert actual is not None, f"Failed to parse output: {result.stdout[:200]}"
        
        assert actual["lines"] == expected["lines"], f'Lines: expected {expected["lines"]}, got {actual["lines"]}'
        assert actual["code"] == expected["code"], f'Code: expected {expected["code"]}, got {actual["code"]}'
        assert actual["comments"] == expected["comments"], f'Comments: expected {expected["comments"]}, got {actual["comments"]}'
        assert actual["blanks"] == expected["blanks"], f'Blanks: expected {expected["blanks"]}, got {actual["blanks"]}'

    def test_unison(self, tokei_binary, test_data_dir):
        """Test counting unison.u: 16 lines, 6 code, 8 comments, 2 blanks"""
        test_file = test_data_dir / "unison.u"
        expected = {'lines': 16, 'code': 6, 'comments': 8, 'blanks': 2}
        
        # Determine CLI type and output format
        is_tokei = detect_cli_type(str(tokei_binary))
        
        if is_tokei:
            # tokei uses --output json
            result = tokei_binary.run("--output", "json", str(test_file), capture_output=True, text=True)
        else:
            # scc uses -f json
            result = tokei_binary.run("-f", "json", str(test_file), capture_output=True, text=True)
        
        assert result.returncode == 0, f"CLI failed: {result.stderr}"
        
        actual = parse_cli_output(result.stdout, is_tokei)
        assert actual is not None, f"Failed to parse output: {result.stdout[:200]}"
        
        assert actual["lines"] == expected["lines"], f'Lines: expected {expected["lines"]}, got {actual["lines"]}'
        assert actual["code"] == expected["code"], f'Code: expected {expected["code"]}, got {actual["code"]}'
        assert actual["comments"] == expected["comments"], f'Comments: expected {expected["comments"]}, got {actual["comments"]}'
        assert actual["blanks"] == expected["blanks"], f'Blanks: expected {expected["blanks"]}, got {actual["blanks"]}'

    def test_urweb(self, tokei_binary, test_data_dir):
        """Test counting urweb.ur: 14 lines, 8 code, 4 comments, 2 blanks"""
        test_file = test_data_dir / "urweb.ur"
        expected = {'lines': 14, 'code': 8, 'comments': 4, 'blanks': 2}
        
        # Determine CLI type and output format
        is_tokei = detect_cli_type(str(tokei_binary))
        
        if is_tokei:
            # tokei uses --output json
            result = tokei_binary.run("--output", "json", str(test_file), capture_output=True, text=True)
        else:
            # scc uses -f json
            result = tokei_binary.run("-f", "json", str(test_file), capture_output=True, text=True)
        
        assert result.returncode == 0, f"CLI failed: {result.stderr}"
        
        actual = parse_cli_output(result.stdout, is_tokei)
        assert actual is not None, f"Failed to parse output: {result.stdout[:200]}"
        
        assert actual["lines"] == expected["lines"], f'Lines: expected {expected["lines"]}, got {actual["lines"]}'
        assert actual["code"] == expected["code"], f'Code: expected {expected["code"]}, got {actual["code"]}'
        assert actual["comments"] == expected["comments"], f'Comments: expected {expected["comments"]}, got {actual["comments"]}'
        assert actual["blanks"] == expected["blanks"], f'Blanks: expected {expected["blanks"]}, got {actual["blanks"]}'

    def test_urweb_urp(self, tokei_binary, test_data_dir):
        """Test counting urweb_urp.urp: 3 lines, 1 code, 1 comments, 1 blanks"""
        test_file = test_data_dir / "urweb_urp.urp"
        expected = {'lines': 3, 'code': 1, 'comments': 1, 'blanks': 1}
        
        # Determine CLI type and output format
        is_tokei = detect_cli_type(str(tokei_binary))
        
        if is_tokei:
            # tokei uses --output json
            result = tokei_binary.run("--output", "json", str(test_file), capture_output=True, text=True)
        else:
            # scc uses -f json
            result = tokei_binary.run("-f", "json", str(test_file), capture_output=True, text=True)
        
        assert result.returncode == 0, f"CLI failed: {result.stderr}"
        
        actual = parse_cli_output(result.stdout, is_tokei)
        assert actual is not None, f"Failed to parse output: {result.stdout[:200]}"
        
        assert actual["lines"] == expected["lines"], f'Lines: expected {expected["lines"]}, got {actual["lines"]}'
        assert actual["code"] == expected["code"], f'Code: expected {expected["code"]}, got {actual["code"]}'
        assert actual["comments"] == expected["comments"], f'Comments: expected {expected["comments"]}, got {actual["comments"]}'
        assert actual["blanks"] == expected["blanks"], f'Blanks: expected {expected["blanks"]}, got {actual["blanks"]}'

    def test_urweb_urs(self, tokei_binary, test_data_dir):
        """Test counting urweb_urs.urs: 3 lines, 1 code, 1 comments, 1 blanks"""
        test_file = test_data_dir / "urweb_urs.urs"
        expected = {'lines': 3, 'code': 1, 'comments': 1, 'blanks': 1}
        
        # Determine CLI type and output format
        is_tokei = detect_cli_type(str(tokei_binary))
        
        if is_tokei:
            # tokei uses --output json
            result = tokei_binary.run("--output", "json", str(test_file), capture_output=True, text=True)
        else:
            # scc uses -f json
            result = tokei_binary.run("-f", "json", str(test_file), capture_output=True, text=True)
        
        assert result.returncode == 0, f"CLI failed: {result.stderr}"
        
        actual = parse_cli_output(result.stdout, is_tokei)
        assert actual is not None, f"Failed to parse output: {result.stdout[:200]}"
        
        assert actual["lines"] == expected["lines"], f'Lines: expected {expected["lines"]}, got {actual["lines"]}'
        assert actual["code"] == expected["code"], f'Code: expected {expected["code"]}, got {actual["code"]}'
        assert actual["comments"] == expected["comments"], f'Comments: expected {expected["comments"]}, got {actual["comments"]}'
        assert actual["blanks"] == expected["blanks"], f'Blanks: expected {expected["blanks"]}, got {actual["blanks"]}'

    def test_vb6_bas(self, tokei_binary, test_data_dir):
        """Test counting vb6_bas.bas: 12 lines, 6 code, 3 comments, 3 blanks"""
        test_file = test_data_dir / "vb6_bas.bas"
        expected = {'lines': 12, 'code': 6, 'comments': 3, 'blanks': 3}
        
        # Determine CLI type and output format
        is_tokei = detect_cli_type(str(tokei_binary))
        
        if is_tokei:
            # tokei uses --output json
            result = tokei_binary.run("--output", "json", str(test_file), capture_output=True, text=True)
        else:
            # scc uses -f json
            result = tokei_binary.run("-f", "json", str(test_file), capture_output=True, text=True)
        
        assert result.returncode == 0, f"CLI failed: {result.stderr}"
        
        actual = parse_cli_output(result.stdout, is_tokei)
        assert actual is not None, f"Failed to parse output: {result.stdout[:200]}"
        
        assert actual["lines"] == expected["lines"], f'Lines: expected {expected["lines"]}, got {actual["lines"]}'
        assert actual["code"] == expected["code"], f'Code: expected {expected["code"]}, got {actual["code"]}'
        assert actual["comments"] == expected["comments"], f'Comments: expected {expected["comments"]}, got {actual["comments"]}'
        assert actual["blanks"] == expected["blanks"], f'Blanks: expected {expected["blanks"]}, got {actual["blanks"]}'

    def test_vb6_cls(self, tokei_binary, test_data_dir):
        """Test counting vb6_cls.cls: 22 lines, 17 code, 3 comments, 2 blanks"""
        test_file = test_data_dir / "vb6_cls.cls"
        expected = {'lines': 22, 'code': 17, 'comments': 3, 'blanks': 2}
        
        # Determine CLI type and output format
        is_tokei = detect_cli_type(str(tokei_binary))
        
        if is_tokei:
            # tokei uses --output json
            result = tokei_binary.run("--output", "json", str(test_file), capture_output=True, text=True)
        else:
            # scc uses -f json
            result = tokei_binary.run("-f", "json", str(test_file), capture_output=True, text=True)
        
        assert result.returncode == 0, f"CLI failed: {result.stderr}"
        
        actual = parse_cli_output(result.stdout, is_tokei)
        assert actual is not None, f"Failed to parse output: {result.stdout[:200]}"
        
        assert actual["lines"] == expected["lines"], f'Lines: expected {expected["lines"]}, got {actual["lines"]}'
        assert actual["code"] == expected["code"], f'Code: expected {expected["code"]}, got {actual["code"]}'
        assert actual["comments"] == expected["comments"], f'Comments: expected {expected["comments"]}, got {actual["comments"]}'
        assert actual["blanks"] == expected["blanks"], f'Blanks: expected {expected["blanks"]}, got {actual["blanks"]}'

    def test_vb6_frm(self, tokei_binary, test_data_dir):
        """Test counting vb6_frm.frm: 34 lines, 29 code, 3 comments, 2 blanks"""
        test_file = test_data_dir / "vb6_frm.frm"
        expected = {'lines': 34, 'code': 29, 'comments': 3, 'blanks': 2}
        
        # Determine CLI type and output format
        is_tokei = detect_cli_type(str(tokei_binary))
        
        if is_tokei:
            # tokei uses --output json
            result = tokei_binary.run("--output", "json", str(test_file), capture_output=True, text=True)
        else:
            # scc uses -f json
            result = tokei_binary.run("-f", "json", str(test_file), capture_output=True, text=True)
        
        assert result.returncode == 0, f"CLI failed: {result.stderr}"
        
        actual = parse_cli_output(result.stdout, is_tokei)
        assert actual is not None, f"Failed to parse output: {result.stdout[:200]}"
        
        assert actual["lines"] == expected["lines"], f'Lines: expected {expected["lines"]}, got {actual["lines"]}'
        assert actual["code"] == expected["code"], f'Code: expected {expected["code"]}, got {actual["code"]}'
        assert actual["comments"] == expected["comments"], f'Comments: expected {expected["comments"]}, got {actual["comments"]}'
        assert actual["blanks"] == expected["blanks"], f'Blanks: expected {expected["blanks"]}, got {actual["blanks"]}'

    def test_vbscript(self, tokei_binary, test_data_dir):
        """Test counting vbscript.vbs: 8 lines, 3 code, 3 comments, 2 blanks"""
        test_file = test_data_dir / "vbscript.vbs"
        expected = {'lines': 8, 'code': 3, 'comments': 3, 'blanks': 2}
        
        # Determine CLI type and output format
        is_tokei = detect_cli_type(str(tokei_binary))
        
        if is_tokei:
            # tokei uses --output json
            result = tokei_binary.run("--output", "json", str(test_file), capture_output=True, text=True)
        else:
            # scc uses -f json
            result = tokei_binary.run("-f", "json", str(test_file), capture_output=True, text=True)
        
        assert result.returncode == 0, f"CLI failed: {result.stderr}"
        
        actual = parse_cli_output(result.stdout, is_tokei)
        assert actual is not None, f"Failed to parse output: {result.stdout[:200]}"
        
        assert actual["lines"] == expected["lines"], f'Lines: expected {expected["lines"]}, got {actual["lines"]}'
        assert actual["code"] == expected["code"], f'Code: expected {expected["code"]}, got {actual["code"]}'
        assert actual["comments"] == expected["comments"], f'Comments: expected {expected["comments"]}, got {actual["comments"]}'
        assert actual["blanks"] == expected["blanks"], f'Blanks: expected {expected["blanks"]}, got {actual["blanks"]}'

    def test_velocity(self, tokei_binary, test_data_dir):
        """Test counting velocity.vm: 11 lines, 4 code, 5 comments, 2 blanks"""
        test_file = test_data_dir / "velocity.vm"
        expected = {'lines': 11, 'code': 4, 'comments': 5, 'blanks': 2}
        
        # Determine CLI type and output format
        is_tokei = detect_cli_type(str(tokei_binary))
        
        if is_tokei:
            # tokei uses --output json
            result = tokei_binary.run("--output", "json", str(test_file), capture_output=True, text=True)
        else:
            # scc uses -f json
            result = tokei_binary.run("-f", "json", str(test_file), capture_output=True, text=True)
        
        assert result.returncode == 0, f"CLI failed: {result.stderr}"
        
        actual = parse_cli_output(result.stdout, is_tokei)
        assert actual is not None, f"Failed to parse output: {result.stdout[:200]}"
        
        assert actual["lines"] == expected["lines"], f'Lines: expected {expected["lines"]}, got {actual["lines"]}'
        assert actual["code"] == expected["code"], f'Code: expected {expected["code"]}, got {actual["code"]}'
        assert actual["comments"] == expected["comments"], f'Comments: expected {expected["comments"]}, got {actual["comments"]}'
        assert actual["blanks"] == expected["blanks"], f'Blanks: expected {expected["blanks"]}, got {actual["blanks"]}'

    def test_vhdl(self, tokei_binary, test_data_dir):
        """Test counting vhdl.vhd: 34 lines, 20 code, 7 comments, 7 blanks"""
        test_file = test_data_dir / "vhdl.vhd"
        expected = {'lines': 34, 'code': 20, 'comments': 7, 'blanks': 7}
        
        # Determine CLI type and output format
        is_tokei = detect_cli_type(str(tokei_binary))
        
        if is_tokei:
            # tokei uses --output json
            result = tokei_binary.run("--output", "json", str(test_file), capture_output=True, text=True)
        else:
            # scc uses -f json
            result = tokei_binary.run("-f", "json", str(test_file), capture_output=True, text=True)
        
        assert result.returncode == 0, f"CLI failed: {result.stderr}"
        
        actual = parse_cli_output(result.stdout, is_tokei)
        assert actual is not None, f"Failed to parse output: {result.stdout[:200]}"
        
        assert actual["lines"] == expected["lines"], f'Lines: expected {expected["lines"]}, got {actual["lines"]}'
        assert actual["code"] == expected["code"], f'Code: expected {expected["code"]}, got {actual["code"]}'
        assert actual["comments"] == expected["comments"], f'Comments: expected {expected["comments"]}, got {actual["comments"]}'
        assert actual["blanks"] == expected["blanks"], f'Blanks: expected {expected["blanks"]}, got {actual["blanks"]}'

    def test_visualbasic(self, tokei_binary, test_data_dir):
        """Test counting visualbasic.vb: 7 lines, 4 code, 2 comments, 1 blanks"""
        test_file = test_data_dir / "visualbasic.vb"
        expected = {'lines': 7, 'code': 4, 'comments': 2, 'blanks': 1}
        
        # Determine CLI type and output format
        is_tokei = detect_cli_type(str(tokei_binary))
        
        if is_tokei:
            # tokei uses --output json
            result = tokei_binary.run("--output", "json", str(test_file), capture_output=True, text=True)
        else:
            # scc uses -f json
            result = tokei_binary.run("-f", "json", str(test_file), capture_output=True, text=True)
        
        assert result.returncode == 0, f"CLI failed: {result.stderr}"
        
        actual = parse_cli_output(result.stdout, is_tokei)
        assert actual is not None, f"Failed to parse output: {result.stdout[:200]}"
        
        assert actual["lines"] == expected["lines"], f'Lines: expected {expected["lines"]}, got {actual["lines"]}'
        assert actual["code"] == expected["code"], f'Code: expected {expected["code"]}, got {actual["code"]}'
        assert actual["comments"] == expected["comments"], f'Comments: expected {expected["comments"]}, got {actual["comments"]}'
        assert actual["blanks"] == expected["blanks"], f'Blanks: expected {expected["blanks"]}, got {actual["blanks"]}'

    def test_vqe(self, tokei_binary, test_data_dir):
        """Test counting vqe.qasm: 89 lines, 58 code, 21 comments, 10 blanks"""
        test_file = test_data_dir / "vqe.qasm"
        expected = {'lines': 89, 'code': 58, 'comments': 21, 'blanks': 10}
        
        # Determine CLI type and output format
        is_tokei = detect_cli_type(str(tokei_binary))
        
        if is_tokei:
            # tokei uses --output json
            result = tokei_binary.run("--output", "json", str(test_file), capture_output=True, text=True)
        else:
            # scc uses -f json
            result = tokei_binary.run("-f", "json", str(test_file), capture_output=True, text=True)
        
        assert result.returncode == 0, f"CLI failed: {result.stderr}"
        
        actual = parse_cli_output(result.stdout, is_tokei)
        assert actual is not None, f"Failed to parse output: {result.stdout[:200]}"
        
        assert actual["lines"] == expected["lines"], f'Lines: expected {expected["lines"]}, got {actual["lines"]}'
        assert actual["code"] == expected["code"], f'Code: expected {expected["code"]}, got {actual["code"]}'
        assert actual["comments"] == expected["comments"], f'Comments: expected {expected["comments"]}, got {actual["comments"]}'
        assert actual["blanks"] == expected["blanks"], f'Blanks: expected {expected["blanks"]}, got {actual["blanks"]}'

    def test_vue(self, tokei_binary, test_data_dir):
        """Test counting vue.vue: 36 lines, 24 code, 9 comments, 3 blanks"""
        test_file = test_data_dir / "vue.vue"
        expected = {'lines': 36, 'code': 24, 'comments': 9, 'blanks': 3}
        
        # Determine CLI type and output format
        is_tokei = detect_cli_type(str(tokei_binary))
        
        if is_tokei:
            # tokei uses --output json
            result = tokei_binary.run("--output", "json", str(test_file), capture_output=True, text=True)
        else:
            # scc uses -f json
            result = tokei_binary.run("-f", "json", str(test_file), capture_output=True, text=True)
        
        assert result.returncode == 0, f"CLI failed: {result.stderr}"
        
        actual = parse_cli_output(result.stdout, is_tokei)
        assert actual is not None, f"Failed to parse output: {result.stdout[:200]}"
        
        assert actual["lines"] == expected["lines"], f'Lines: expected {expected["lines"]}, got {actual["lines"]}'
        assert actual["code"] == expected["code"], f'Code: expected {expected["code"]}, got {actual["code"]}'
        assert actual["comments"] == expected["comments"], f'Comments: expected {expected["comments"]}, got {actual["comments"]}'
        assert actual["blanks"] == expected["blanks"], f'Blanks: expected {expected["blanks"]}, got {actual["blanks"]}'

    def test_webassembly(self, tokei_binary, test_data_dir):
        """Test counting webassembly.wat: 10 lines, 8 code, 1 comments, 1 blanks"""
        test_file = test_data_dir / "webassembly.wat"
        expected = {'lines': 10, 'code': 8, 'comments': 1, 'blanks': 1}
        
        # Determine CLI type and output format
        is_tokei = detect_cli_type(str(tokei_binary))
        
        if is_tokei:
            # tokei uses --output json
            result = tokei_binary.run("--output", "json", str(test_file), capture_output=True, text=True)
        else:
            # scc uses -f json
            result = tokei_binary.run("-f", "json", str(test_file), capture_output=True, text=True)
        
        assert result.returncode == 0, f"CLI failed: {result.stderr}"
        
        actual = parse_cli_output(result.stdout, is_tokei)
        assert actual is not None, f"Failed to parse output: {result.stdout[:200]}"
        
        assert actual["lines"] == expected["lines"], f'Lines: expected {expected["lines"]}, got {actual["lines"]}'
        assert actual["code"] == expected["code"], f'Code: expected {expected["code"]}, got {actual["code"]}'
        assert actual["comments"] == expected["comments"], f'Comments: expected {expected["comments"]}, got {actual["comments"]}'
        assert actual["blanks"] == expected["blanks"], f'Blanks: expected {expected["blanks"]}, got {actual["blanks"]}'

    def test_wenyan(self, tokei_binary, test_data_dir):
        """Test counting wenyan.wy: 141 lines, 107 code, 1 comments, 33 blanks"""
        test_file = test_data_dir / "wenyan.wy"
        expected = {'lines': 141, 'code': 107, 'comments': 1, 'blanks': 33}
        
        # Determine CLI type and output format
        is_tokei = detect_cli_type(str(tokei_binary))
        
        if is_tokei:
            # tokei uses --output json
            result = tokei_binary.run("--output", "json", str(test_file), capture_output=True, text=True)
        else:
            # scc uses -f json
            result = tokei_binary.run("-f", "json", str(test_file), capture_output=True, text=True)
        
        assert result.returncode == 0, f"CLI failed: {result.stderr}"
        
        actual = parse_cli_output(result.stdout, is_tokei)
        assert actual is not None, f"Failed to parse output: {result.stdout[:200]}"
        
        assert actual["lines"] == expected["lines"], f'Lines: expected {expected["lines"]}, got {actual["lines"]}'
        assert actual["code"] == expected["code"], f'Code: expected {expected["code"]}, got {actual["code"]}'
        assert actual["comments"] == expected["comments"], f'Comments: expected {expected["comments"]}, got {actual["comments"]}'
        assert actual["blanks"] == expected["blanks"], f'Blanks: expected {expected["blanks"]}, got {actual["blanks"]}'

    def test_wgsl(self, tokei_binary, test_data_dir):
        """Test counting wgsl.wgsl: 13 lines, 10 code, 2 comments, 1 blanks"""
        test_file = test_data_dir / "wgsl.wgsl"
        expected = {'lines': 13, 'code': 10, 'comments': 2, 'blanks': 1}
        
        # Determine CLI type and output format
        is_tokei = detect_cli_type(str(tokei_binary))
        
        if is_tokei:
            # tokei uses --output json
            result = tokei_binary.run("--output", "json", str(test_file), capture_output=True, text=True)
        else:
            # scc uses -f json
            result = tokei_binary.run("-f", "json", str(test_file), capture_output=True, text=True)
        
        assert result.returncode == 0, f"CLI failed: {result.stderr}"
        
        actual = parse_cli_output(result.stdout, is_tokei)
        assert actual is not None, f"Failed to parse output: {result.stdout[:200]}"
        
        assert actual["lines"] == expected["lines"], f'Lines: expected {expected["lines"]}, got {actual["lines"]}'
        assert actual["code"] == expected["code"], f'Code: expected {expected["code"]}, got {actual["code"]}'
        assert actual["comments"] == expected["comments"], f'Comments: expected {expected["comments"]}, got {actual["comments"]}'
        assert actual["blanks"] == expected["blanks"], f'Blanks: expected {expected["blanks"]}, got {actual["blanks"]}'

    def test_xsl(self, tokei_binary, test_data_dir):
        """Test counting xsl.xsl: 13 lines, 7 code, 4 comments, 2 blanks"""
        test_file = test_data_dir / "xsl.xsl"
        expected = {'lines': 13, 'code': 7, 'comments': 4, 'blanks': 2}
        
        # Determine CLI type and output format
        is_tokei = detect_cli_type(str(tokei_binary))
        
        if is_tokei:
            # tokei uses --output json
            result = tokei_binary.run("--output", "json", str(test_file), capture_output=True, text=True)
        else:
            # scc uses -f json
            result = tokei_binary.run("-f", "json", str(test_file), capture_output=True, text=True)
        
        assert result.returncode == 0, f"CLI failed: {result.stderr}"
        
        actual = parse_cli_output(result.stdout, is_tokei)
        assert actual is not None, f"Failed to parse output: {result.stdout[:200]}"
        
        assert actual["lines"] == expected["lines"], f'Lines: expected {expected["lines"]}, got {actual["lines"]}'
        assert actual["code"] == expected["code"], f'Code: expected {expected["code"]}, got {actual["code"]}'
        assert actual["comments"] == expected["comments"], f'Comments: expected {expected["comments"]}, got {actual["comments"]}'
        assert actual["blanks"] == expected["blanks"], f'Blanks: expected {expected["blanks"]}, got {actual["blanks"]}'

    def test_xtend(self, tokei_binary, test_data_dir):
        """Test counting xtend.xtend: 23 lines, 13 code, 4 comments, 6 blanks"""
        test_file = test_data_dir / "xtend.xtend"
        expected = {'lines': 23, 'code': 13, 'comments': 4, 'blanks': 6}
        
        # Determine CLI type and output format
        is_tokei = detect_cli_type(str(tokei_binary))
        
        if is_tokei:
            # tokei uses --output json
            result = tokei_binary.run("--output", "json", str(test_file), capture_output=True, text=True)
        else:
            # scc uses -f json
            result = tokei_binary.run("-f", "json", str(test_file), capture_output=True, text=True)
        
        assert result.returncode == 0, f"CLI failed: {result.stderr}"
        
        actual = parse_cli_output(result.stdout, is_tokei)
        assert actual is not None, f"Failed to parse output: {result.stdout[:200]}"
        
        assert actual["lines"] == expected["lines"], f'Lines: expected {expected["lines"]}, got {actual["lines"]}'
        assert actual["code"] == expected["code"], f'Code: expected {expected["code"]}, got {actual["code"]}'
        assert actual["comments"] == expected["comments"], f'Comments: expected {expected["comments"]}, got {actual["comments"]}'
        assert actual["blanks"] == expected["blanks"], f'Blanks: expected {expected["blanks"]}, got {actual["blanks"]}'

    def test_zencode(self, tokei_binary, test_data_dir):
        """Test counting zencode.zs: 21 lines, 9 code, 7 comments, 5 blanks"""
        test_file = test_data_dir / "zencode.zs"
        expected = {'lines': 21, 'code': 9, 'comments': 7, 'blanks': 5}
        
        # Determine CLI type and output format
        is_tokei = detect_cli_type(str(tokei_binary))
        
        if is_tokei:
            # tokei uses --output json
            result = tokei_binary.run("--output", "json", str(test_file), capture_output=True, text=True)
        else:
            # scc uses -f json
            result = tokei_binary.run("-f", "json", str(test_file), capture_output=True, text=True)
        
        assert result.returncode == 0, f"CLI failed: {result.stderr}"
        
        actual = parse_cli_output(result.stdout, is_tokei)
        assert actual is not None, f"Failed to parse output: {result.stdout[:200]}"
        
        assert actual["lines"] == expected["lines"], f'Lines: expected {expected["lines"]}, got {actual["lines"]}'
        assert actual["code"] == expected["code"], f'Code: expected {expected["code"]}, got {actual["code"]}'
        assert actual["comments"] == expected["comments"], f'Comments: expected {expected["comments"]}, got {actual["comments"]}'
        assert actual["blanks"] == expected["blanks"], f'Blanks: expected {expected["blanks"]}, got {actual["blanks"]}'

    def test_zig(self, tokei_binary, test_data_dir):
        """Test counting zig.zig: 11 lines, 5 code, 3 comments, 3 blanks"""
        test_file = test_data_dir / "zig.zig"
        expected = {'lines': 11, 'code': 5, 'comments': 3, 'blanks': 3}
        
        # Determine CLI type and output format
        is_tokei = detect_cli_type(str(tokei_binary))
        
        if is_tokei:
            # tokei uses --output json
            result = tokei_binary.run("--output", "json", str(test_file), capture_output=True, text=True)
        else:
            # scc uses -f json
            result = tokei_binary.run("-f", "json", str(test_file), capture_output=True, text=True)
        
        assert result.returncode == 0, f"CLI failed: {result.stderr}"
        
        actual = parse_cli_output(result.stdout, is_tokei)
        assert actual is not None, f"Failed to parse output: {result.stdout[:200]}"
        
        assert actual["lines"] == expected["lines"], f'Lines: expected {expected["lines"]}, got {actual["lines"]}'
        assert actual["code"] == expected["code"], f'Code: expected {expected["code"]}, got {actual["code"]}'
        assert actual["comments"] == expected["comments"], f'Comments: expected {expected["comments"]}, got {actual["comments"]}'
        assert actual["blanks"] == expected["blanks"], f'Blanks: expected {expected["blanks"]}, got {actual["blanks"]}'

    def test_zokrates(self, tokei_binary, test_data_dir):
        """Test counting zokrates.zok: 11 lines, 3 code, 6 comments, 2 blanks"""
        test_file = test_data_dir / "zokrates.zok"
        expected = {'lines': 11, 'code': 3, 'comments': 6, 'blanks': 2}
        
        # Determine CLI type and output format
        is_tokei = detect_cli_type(str(tokei_binary))
        
        if is_tokei:
            # tokei uses --output json
            result = tokei_binary.run("--output", "json", str(test_file), capture_output=True, text=True)
        else:
            # scc uses -f json
            result = tokei_binary.run("-f", "json", str(test_file), capture_output=True, text=True)
        
        assert result.returncode == 0, f"CLI failed: {result.stderr}"
        
        actual = parse_cli_output(result.stdout, is_tokei)
        assert actual is not None, f"Failed to parse output: {result.stdout[:200]}"
        
        assert actual["lines"] == expected["lines"], f'Lines: expected {expected["lines"]}, got {actual["lines"]}'
        assert actual["code"] == expected["code"], f'Code: expected {expected["code"]}, got {actual["code"]}'
        assert actual["comments"] == expected["comments"], f'Comments: expected {expected["comments"]}, got {actual["comments"]}'
        assert actual["blanks"] == expected["blanks"], f'Blanks: expected {expected["blanks"]}, got {actual["blanks"]}'

class TestPython:
    """Python language tests - 1 cases."""

    def test_python(self, tokei_binary, test_data_dir):
        """Test counting python.py: 15 lines, 10 code, 2 comments, 3 blanks"""
        test_file = test_data_dir / "python.py"
        expected = {'lines': 15, 'code': 10, 'comments': 2, 'blanks': 3}
        
        # Determine CLI type and output format
        is_tokei = detect_cli_type(str(tokei_binary))
        
        if is_tokei:
            # tokei uses --output json
            result = tokei_binary.run("--output", "json", str(test_file), capture_output=True, text=True)
        else:
            # scc uses -f json
            result = tokei_binary.run("-f", "json", str(test_file), capture_output=True, text=True)
        
        assert result.returncode == 0, f"CLI failed: {result.stderr}"
        
        actual = parse_cli_output(result.stdout, is_tokei)
        assert actual is not None, f"Failed to parse output: {result.stdout[:200]}"
        
        assert actual["lines"] == expected["lines"], f'Lines: expected {expected["lines"]}, got {actual["lines"]}'
        assert actual["code"] == expected["code"], f'Code: expected {expected["code"]}, got {actual["code"]}'
        assert actual["comments"] == expected["comments"], f'Comments: expected {expected["comments"]}, got {actual["comments"]}'
        assert actual["blanks"] == expected["blanks"], f'Blanks: expected {expected["blanks"]}, got {actual["blanks"]}'

class TestRuby:
    """Ruby language tests - 1 cases."""

    def test_ruby(self, tokei_binary, test_data_dir):
        """Test counting ruby.rb: 20 lines, 9 code, 8 comments, 3 blanks"""
        test_file = test_data_dir / "ruby.rb"
        expected = {'lines': 20, 'code': 9, 'comments': 8, 'blanks': 3}
        
        # Determine CLI type and output format
        is_tokei = detect_cli_type(str(tokei_binary))
        
        if is_tokei:
            # tokei uses --output json
            result = tokei_binary.run("--output", "json", str(test_file), capture_output=True, text=True)
        else:
            # scc uses -f json
            result = tokei_binary.run("-f", "json", str(test_file), capture_output=True, text=True)
        
        assert result.returncode == 0, f"CLI failed: {result.stderr}"
        
        actual = parse_cli_output(result.stdout, is_tokei)
        assert actual is not None, f"Failed to parse output: {result.stdout[:200]}"
        
        assert actual["lines"] == expected["lines"], f'Lines: expected {expected["lines"]}, got {actual["lines"]}'
        assert actual["code"] == expected["code"], f'Code: expected {expected["code"]}, got {actual["code"]}'
        assert actual["comments"] == expected["comments"], f'Comments: expected {expected["comments"]}, got {actual["comments"]}'
        assert actual["blanks"] == expected["blanks"], f'Blanks: expected {expected["blanks"]}, got {actual["blanks"]}'

class TestRust:
    """Rust language tests - 1 cases."""

    def test_rust(self, tokei_binary, test_data_dir):
        """Test counting rust.rs: 48 lines, 36 code, 6 comments, 6 blanks"""
        test_file = test_data_dir / "rust.rs"
        expected = {'lines': 48, 'code': 36, 'comments': 6, 'blanks': 6}
        
        # Determine CLI type and output format
        is_tokei = detect_cli_type(str(tokei_binary))
        
        if is_tokei:
            # tokei uses --output json
            result = tokei_binary.run("--output", "json", str(test_file), capture_output=True, text=True)
        else:
            # scc uses -f json
            result = tokei_binary.run("-f", "json", str(test_file), capture_output=True, text=True)
        
        assert result.returncode == 0, f"CLI failed: {result.stderr}"
        
        actual = parse_cli_output(result.stdout, is_tokei)
        assert actual is not None, f"Failed to parse output: {result.stdout[:200]}"
        
        assert actual["lines"] == expected["lines"], f'Lines: expected {expected["lines"]}, got {actual["lines"]}'
        assert actual["code"] == expected["code"], f'Code: expected {expected["code"]}, got {actual["code"]}'
        assert actual["comments"] == expected["comments"], f'Comments: expected {expected["comments"]}, got {actual["comments"]}'
        assert actual["blanks"] == expected["blanks"], f'Blanks: expected {expected["blanks"]}, got {actual["blanks"]}'

class TestSql:
    """Sql language tests - 1 cases."""

    def test_sql(self, tokei_binary, test_data_dir):
        """Test counting sql.sql: 12 lines, 4 code, 5 comments, 3 blanks"""
        test_file = test_data_dir / "sql.sql"
        expected = {'lines': 12, 'code': 4, 'comments': 5, 'blanks': 3}
        
        # Determine CLI type and output format
        is_tokei = detect_cli_type(str(tokei_binary))
        
        if is_tokei:
            # tokei uses --output json
            result = tokei_binary.run("--output", "json", str(test_file), capture_output=True, text=True)
        else:
            # scc uses -f json
            result = tokei_binary.run("-f", "json", str(test_file), capture_output=True, text=True)
        
        assert result.returncode == 0, f"CLI failed: {result.stderr}"
        
        actual = parse_cli_output(result.stdout, is_tokei)
        assert actual is not None, f"Failed to parse output: {result.stdout[:200]}"
        
        assert actual["lines"] == expected["lines"], f'Lines: expected {expected["lines"]}, got {actual["lines"]}'
        assert actual["code"] == expected["code"], f'Code: expected {expected["code"]}, got {actual["code"]}'
        assert actual["comments"] == expected["comments"], f'Comments: expected {expected["comments"]}, got {actual["comments"]}'
        assert actual["blanks"] == expected["blanks"], f'Blanks: expected {expected["blanks"]}, got {actual["blanks"]}'

class TestSwift:
    """Swift language tests - 1 cases."""

    def test_swift(self, tokei_binary, test_data_dir):
        """Test counting swift.swift: 24 lines, 6 code, 14 comments, 4 blanks"""
        test_file = test_data_dir / "swift.swift"
        expected = {'lines': 24, 'code': 6, 'comments': 14, 'blanks': 4}
        
        # Determine CLI type and output format
        is_tokei = detect_cli_type(str(tokei_binary))
        
        if is_tokei:
            # tokei uses --output json
            result = tokei_binary.run("--output", "json", str(test_file), capture_output=True, text=True)
        else:
            # scc uses -f json
            result = tokei_binary.run("-f", "json", str(test_file), capture_output=True, text=True)
        
        assert result.returncode == 0, f"CLI failed: {result.stderr}"
        
        actual = parse_cli_output(result.stdout, is_tokei)
        assert actual is not None, f"Failed to parse output: {result.stdout[:200]}"
        
        assert actual["lines"] == expected["lines"], f'Lines: expected {expected["lines"]}, got {actual["lines"]}'
        assert actual["code"] == expected["code"], f'Code: expected {expected["code"]}, got {actual["code"]}'
        assert actual["comments"] == expected["comments"], f'Comments: expected {expected["comments"]}, got {actual["comments"]}'
        assert actual["blanks"] == expected["blanks"], f'Blanks: expected {expected["blanks"]}, got {actual["blanks"]}'

class TestTypescript:
    """Typescript language tests - 1 cases."""

    def test_typescript(self, tokei_binary, test_data_dir):
        """Test counting typescript.ts: 33 lines, 20 code, 10 comments, 3 blanks"""
        test_file = test_data_dir / "typescript.ts"
        expected = {'lines': 33, 'code': 20, 'comments': 10, 'blanks': 3}
        
        # Determine CLI type and output format
        is_tokei = detect_cli_type(str(tokei_binary))
        
        if is_tokei:
            # tokei uses --output json
            result = tokei_binary.run("--output", "json", str(test_file), capture_output=True, text=True)
        else:
            # scc uses -f json
            result = tokei_binary.run("-f", "json", str(test_file), capture_output=True, text=True)
        
        assert result.returncode == 0, f"CLI failed: {result.stderr}"
        
        actual = parse_cli_output(result.stdout, is_tokei)
        assert actual is not None, f"Failed to parse output: {result.stdout[:200]}"
        
        assert actual["lines"] == expected["lines"], f'Lines: expected {expected["lines"]}, got {actual["lines"]}'
        assert actual["code"] == expected["code"], f'Code: expected {expected["code"]}, got {actual["code"]}'
        assert actual["comments"] == expected["comments"], f'Comments: expected {expected["comments"]}, got {actual["comments"]}'
        assert actual["blanks"] == expected["blanks"], f'Blanks: expected {expected["blanks"]}, got {actual["blanks"]}'

