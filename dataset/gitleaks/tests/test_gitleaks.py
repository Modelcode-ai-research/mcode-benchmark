"""
Implementation-agnostic CLI tests for gitleaks.

These tests verify gitleaks behavior through its CLI interface,
making them portable across different implementations (Go, Rust, etc.)
"""
import json
import subprocess
import tempfile
import os
from pathlib import Path

import pytest


# Test data: files with known secrets
SECRET_AWS_KEY = "AKIALALEMEL33243OLIA"
SECRET_GITHUB_TOKEN = "ghp_xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx"
SECRET_GENERIC_PASSWORD = "password=SuperSecret123!"


class TestVersion:
    """Test version command."""

    def test_version_command(self, gitleaks_binary):
        """Test that version command runs successfully."""
        result = subprocess.run(
            [str(gitleaks_binary), "version"],
            capture_output=True,
            text=True
        )
        assert result.returncode == 0
        # Version output should contain some version info
        assert len(result.stdout.strip()) > 0 or len(result.stderr.strip()) > 0


class TestHelp:
    """Test help command."""

    def test_help_command(self, gitleaks_binary):
        """Test that help command runs successfully."""
        result = subprocess.run(
            [str(gitleaks_binary), "--help"],
            capture_output=True,
            text=True
        )
        assert result.returncode == 0
        # Help should mention key commands
        output = result.stdout.lower()
        assert "gitleaks" in output or "secret" in output


class TestDirectoryScan:
    """Test directory scanning functionality."""

    def test_detect_aws_key_in_directory(self, gitleaks_binary, tmp_path):
        """Test detection of AWS access key in a file."""
        # Create a test file with an AWS key
        test_file = tmp_path / "test.py"
        test_file.write_text(f'''
# Configuration file
aws_access_key = "{SECRET_AWS_KEY}"
''')

        result = subprocess.run(
            [str(gitleaks_binary), "dir", str(tmp_path), "--report-format", "json", "--report-path", "-"],
            capture_output=True,
            text=True
        )

        # Exit code 1 means secrets were found
        assert result.returncode == 1

        # Parse JSON output
        findings = json.loads(result.stdout)
        assert len(findings) > 0

        # Check that the secret was found
        secrets_found = [f.get("Secret", "") for f in findings]
        assert any(SECRET_AWS_KEY in s for s in secrets_found)

    def test_no_secrets_clean_directory(self, gitleaks_binary, tmp_path):
        """Test scanning a directory with no secrets."""
        # Create a clean file
        test_file = tmp_path / "clean.py"
        test_file.write_text('''
# Clean code
def hello():
    return "Hello, World!"
''')

        result = subprocess.run(
            [str(gitleaks_binary), "dir", str(tmp_path), "--report-format", "json", "--report-path", "-"],
            capture_output=True,
            text=True
        )

        # Exit code 0 means no secrets found
        assert result.returncode == 0

    def test_detect_multiple_secrets(self, gitleaks_binary, tmp_path):
        """Test detection of multiple secrets in files."""
        # Create files with different secrets
        file1 = tmp_path / "config.py"
        file1.write_text(f'aws_key = "{SECRET_AWS_KEY}"')

        file2 = tmp_path / "auth.py"
        file2.write_text(f'github_token = "{SECRET_GITHUB_TOKEN}"')

        result = subprocess.run(
            [str(gitleaks_binary), "dir", str(tmp_path), "--report-format", "json", "--report-path", "-"],
            capture_output=True,
            text=True
        )

        assert result.returncode == 1
        findings = json.loads(result.stdout)
        # Should find at least one secret (AWS key is commonly detected)
        assert len(findings) >= 1


class TestStdinScan:
    """Test stdin scanning functionality."""

    def test_detect_secret_from_stdin(self, gitleaks_binary):
        """Test detection of secrets from stdin input."""
        input_text = f'api_key = "{SECRET_AWS_KEY}"'

        result = subprocess.run(
            [str(gitleaks_binary), "stdin", "--report-format", "json", "--report-path", "-"],
            input=input_text,
            capture_output=True,
            text=True
        )

        # Should detect the secret
        assert result.returncode == 1
        findings = json.loads(result.stdout)
        assert len(findings) > 0

    def test_no_secret_from_stdin(self, gitleaks_binary):
        """Test stdin with clean input."""
        input_text = "This is clean text with no secrets."

        result = subprocess.run(
            [str(gitleaks_binary), "stdin", "--report-format", "json", "--report-path", "-"],
            input=input_text,
            capture_output=True,
            text=True
        )

        # Should not detect any secrets
        assert result.returncode == 0


class TestOutputFormats:
    """Test different output formats."""

    def test_json_output_format(self, gitleaks_binary, tmp_path):
        """Test JSON output format."""
        test_file = tmp_path / "secret.txt"
        test_file.write_text(f'key = "{SECRET_AWS_KEY}"')

        result = subprocess.run(
            [str(gitleaks_binary), "dir", str(tmp_path), "--report-format", "json", "--report-path", "-"],
            capture_output=True,
            text=True
        )

        # Should be valid JSON
        findings = json.loads(result.stdout)
        assert isinstance(findings, list)

        if len(findings) > 0:
            # Check JSON structure
            finding = findings[0]
            assert "RuleID" in finding or "ruleId" in finding or "rule_id" in finding
            assert "Secret" in finding or "secret" in finding
            assert "File" in finding or "file" in finding

    def test_csv_output_format(self, gitleaks_binary, tmp_path):
        """Test CSV output format."""
        test_file = tmp_path / "secret.txt"
        test_file.write_text(f'key = "{SECRET_AWS_KEY}"')

        report_file = tmp_path / "report.csv"
        result = subprocess.run(
            [str(gitleaks_binary), "dir", str(tmp_path), "--report-format", "csv", "--report-path", str(report_file)],
            capture_output=True,
            text=True
        )

        assert result.returncode == 1  # Secrets found
        assert report_file.exists()
        content = report_file.read_text()
        # CSV should have header and data
        assert len(content.strip().split('\n')) >= 1

    def test_sarif_output_format(self, gitleaks_binary, tmp_path):
        """Test SARIF output format."""
        test_file = tmp_path / "secret.txt"
        test_file.write_text(f'key = "{SECRET_AWS_KEY}"')

        report_file = tmp_path / "report.sarif"
        result = subprocess.run(
            [str(gitleaks_binary), "dir", str(tmp_path), "--report-format", "sarif", "--report-path", str(report_file)],
            capture_output=True,
            text=True
        )

        assert result.returncode == 1  # Secrets found
        assert report_file.exists()

        # SARIF should be valid JSON
        sarif_data = json.loads(report_file.read_text())
        assert "$schema" in sarif_data or "version" in sarif_data or "runs" in sarif_data


class TestExitCodes:
    """Test exit codes."""

    def test_exit_code_no_secrets(self, gitleaks_binary, tmp_path):
        """Test exit code 0 when no secrets found."""
        test_file = tmp_path / "clean.txt"
        test_file.write_text("No secrets here")

        result = subprocess.run(
            [str(gitleaks_binary), "dir", str(tmp_path)],
            capture_output=True,
            text=True
        )

        assert result.returncode == 0

    def test_exit_code_secrets_found(self, gitleaks_binary, tmp_path):
        """Test exit code 1 when secrets found."""
        test_file = tmp_path / "secret.txt"
        test_file.write_text(f'aws_key = "{SECRET_AWS_KEY}"')

        result = subprocess.run(
            [str(gitleaks_binary), "dir", str(tmp_path)],
            capture_output=True,
            text=True
        )

        assert result.returncode == 1


class TestConfigFile:
    """Test custom configuration file."""

    def test_custom_config_file(self, gitleaks_binary, tmp_path):
        """Test using a custom configuration file."""
        # Create a simple config that only looks for a specific pattern
        config_file = tmp_path / "config.toml"
        config_file.write_text('''
[extend]
useDefault = true
''')

        test_file = tmp_path / "test.txt"
        test_file.write_text(f'aws_key = "{SECRET_AWS_KEY}"')

        result = subprocess.run(
            [str(gitleaks_binary), "dir", str(tmp_path), "--config", str(config_file)],
            capture_output=True,
            text=True
        )

        # Should still detect the AWS key with default rules
        assert result.returncode == 1


class TestEdgeCases:
    """Test edge cases."""

    def test_empty_directory(self, gitleaks_binary, tmp_path):
        """Test scanning an empty directory."""
        result = subprocess.run(
            [str(gitleaks_binary), "dir", str(tmp_path)],
            capture_output=True,
            text=True
        )

        # Should complete without error, no secrets
        assert result.returncode == 0

    def test_binary_file_handling(self, gitleaks_binary, tmp_path):
        """Test that binary files are handled gracefully."""
        # Create a binary file
        binary_file = tmp_path / "binary.bin"
        binary_file.write_bytes(bytes(range(256)))

        result = subprocess.run(
            [str(gitleaks_binary), "dir", str(tmp_path)],
            capture_output=True,
            text=True
        )

        # Should not crash on binary files
        assert result.returncode in [0, 1]  # Either no secrets or secrets found

    def test_nested_directories(self, gitleaks_binary, tmp_path):
        """Test scanning nested directories."""
        # Create nested structure
        nested_dir = tmp_path / "level1" / "level2" / "level3"
        nested_dir.mkdir(parents=True)

        secret_file = nested_dir / "secret.txt"
        secret_file.write_text(f'key = "{SECRET_AWS_KEY}"')

        result = subprocess.run(
            [str(gitleaks_binary), "dir", str(tmp_path), "--report-format", "json", "--report-path", "-"],
            capture_output=True,
            text=True
        )

        assert result.returncode == 1
        findings = json.loads(result.stdout)
        assert len(findings) > 0
