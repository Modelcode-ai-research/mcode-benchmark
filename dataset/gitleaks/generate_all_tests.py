#!/usr/bin/env python3
"""
Generate implementation-agnostic CLI tests for gitleaks from internal test cases.

This script extracts test scenarios from the Go source tests and converts them
to pytest-compatible CLI tests that work with any implementation.
"""

import re
import os
from pathlib import Path

# Test secrets from gitleaks source testdata and internal tests
# These are fake/test secrets that are safe to include
TEST_SECRETS = {
    # AWS Access Keys (test patterns)
    "aws_access_key": {
        "value": "AKIALALEMEL33243OLIA",
        "rule_id": "aws-access-token",
        "description": "AWS Access Key",
    },
    "aws_access_key_2": {
        "value": "AKIALALEMEL33243OKIA",
        "rule_id": "aws-access-token",
        "description": "AWS Access Key variant",
    },
    # GitHub tokens
    "github_pat": {
        "value": "ghp_xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx",
        "rule_id": "github-pat",
        "description": "GitHub Personal Access Token",
    },
    "github_oauth": {
        "value": "gho_xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx",
        "rule_id": "github-oauth",
        "description": "GitHub OAuth Access Token",
    },
    # Private keys
    "private_key": {
        "value": """-----BEGIN RSA PRIVATE KEY-----
MIIEpAIBAAKCAQEA0Z3VS5JJcds3xfn/ygWyF8PbnGy0AHB7MxgXn6GvCj2+FZLZ
xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx
xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx
-----END RSA PRIVATE KEY-----""",
        "rule_id": "private-key",
        "description": "RSA Private Key",
    },
    # Generic API keys
    "generic_api_key": {
        "value": "api_key=sk_live_abcdef1234567890abcdef1234567890",
        "rule_id": "generic-api-key",
        "description": "Generic API Key",
    },
    # Slack tokens
    "slack_token": {
        "value": "xoxb-123456789012-1234567890123-abcdefghijklmnopqrstuvwx",
        "rule_id": "slack-bot-token",
        "description": "Slack Bot Token",
    },
    # Database passwords
    "db_password": {
        "value": "DB_PASSWORD=8ae31cacf141669ddfb5da",
        "rule_id": "generic-password",
        "description": "Database Password",
    },
}

# Test scenarios extracted from detect_test.go
TEST_SCENARIOS = [
    # Basic detection
    {
        "name": "detect_aws_access_key",
        "content": 'awsToken := "AKIALALEMEL33243OLIA"',
        "should_detect": True,
        "expected_rule": "aws-access-token",
    },
    {
        "name": "detect_github_pat",
        "content": 'token = "ghp_xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx"',
        "should_detect": True,
        "expected_rule": "github-pat",
    },
    {
        "name": "detect_slack_bot_token",
        "content": 'SLACK_TOKEN=xoxb-123456789012-1234567890123-abcdefghijklmnopqrstuvwx',
        "should_detect": True,
        "expected_rule": "slack-bot-token",
    },
    # Allow comments
    {
        "name": "ignore_with_gitleaks_allow_comment",
        "content": 'awsToken := "AKIALALEMEL33243OLIA" // gitleaks:allow',
        "should_detect": False,
        "description": "gitleaks:allow comment should suppress detection",
    },
    # Clean content
    {
        "name": "no_secrets_in_clean_code",
        "content": '''
def hello():
    return "Hello, World!"

username = "admin"
port = 8080
''',
        "should_detect": False,
    },
    # Multiple secrets in one file
    {
        "name": "multiple_secrets_single_file",
        "content": '''
aws_key = "AKIALALEMEL33243OLIA"
github_token = "ghp_xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx"
''',
        "should_detect": True,
        "min_findings": 2,
    },
    # Encoded secrets (base64)
    {
        "name": "detect_base64_encoded_private_key",
        "content": "private_key: 'LS0tLS1CRUdJTiBQUklWQVRFIEtFWS0tLS0tCjQzNWYvYlJVQkhyYkhxTFkveFMzSTdPdGgrOHJnRyswdEJ3Zk1jYmswNVNneHE2UVV6U1lJUUFvcCtXdnNUd2syc1IrQzM4ZzBNbmIKdStRRGtnMHNwdz09Ci0tLS0tRU5EIFBSSVZBVEUgS0VZLS0tLS0K'",
        "should_detect": True,
        "description": "Base64 encoded private key should be detected",
    },
    # Secrets in different file types
    {
        "name": "detect_in_env_file",
        "filename": ".env",
        "content": '''
DB_HOST=localhost
DB_PASSWORD=SuperSecretPassword123!
AWS_ACCESS_KEY_ID=AKIALALEMEL33243OLIA
''',
        "should_detect": True,
    },
    {
        "name": "detect_in_json_config",
        "filename": "config.json",
        "content": '{"api_key": "AKIALALEMEL33243OLIA", "debug": true}',
        "should_detect": True,
    },
    {
        "name": "detect_in_yaml_config",
        "filename": "config.yaml",
        "content": '''
database:
  host: localhost
  password: AKIALALEMEL33243OLIA
''',
        "should_detect": True,
    },
    # Edge cases
    {
        "name": "ignore_placeholder_values",
        "content": 'aws_key = "AKIAXXXXXXXXXXXXXXXX"',
        "should_detect": False,
        "description": "Placeholder patterns should be ignored",
    },
    {
        "name": "detect_in_multiline_string",
        "content": '''
config = """
[credentials]
aws_access_key_id = AKIALALEMEL33243OLIA
"""
''',
        "should_detect": True,
    },
]


def generate_test_file():
    """Generate pytest test file from scenarios."""

    test_code = '''"""
Auto-generated implementation-agnostic CLI tests for gitleaks.
Generated by generate_all_tests.py from internal test scenarios.
"""
import json
import subprocess
import tempfile
from pathlib import Path

import pytest


class TestSecretDetection:
    """Tests for various secret detection scenarios."""

'''

    for scenario in TEST_SCENARIOS:
        name = scenario["name"]
        content = scenario["content"]
        should_detect = scenario["should_detect"]
        filename = scenario.get("filename", "test_file.txt")
        description = scenario.get("description", "")
        min_findings = scenario.get("min_findings", 1 if should_detect else 0)

        # Escape content for Python string
        content_escaped = content.replace('\\', '\\\\').replace("'", "\\'").replace('\n', '\\n')

        test_code += f'''
    def test_{name}(self, gitleaks_binary, tmp_path):
        """{description or f"Test: {name.replace('_', ' ')}"}"""
        test_file = tmp_path / "{filename}"
        test_file.write_text(\'\'\'{content}\'\'\')

        result = subprocess.run(
            [str(gitleaks_binary), "dir", str(tmp_path), "--report-format", "json", "--report-path", "-"],
            capture_output=True,
            text=True
        )

'''
        if should_detect:
            test_code += f'''        # Should detect secrets (exit code 1)
        assert result.returncode == 1, f"Expected secrets to be found, stderr: {{result.stderr}}"
        findings = json.loads(result.stdout)
        assert len(findings) >= {min_findings}, f"Expected at least {min_findings} findings, got {{len(findings)}}"
'''
        else:
            test_code += f'''        # Should NOT detect secrets (exit code 0)
        assert result.returncode == 0, f"Expected no secrets, but found some. stderr: {{result.stderr}}, stdout: {{result.stdout}}"
'''

    # Add tests for git repository scanning
    test_code += '''

class TestGitRepositoryScanning:
    """Tests for git repository scanning."""

    def test_scan_git_repo_with_secret(self, gitleaks_binary, tmp_path):
        """Test scanning a git repository with committed secrets."""
        import subprocess as sp

        # Initialize git repo
        sp.run(["git", "init"], cwd=tmp_path, capture_output=True)
        sp.run(["git", "config", "user.email", "test@test.com"], cwd=tmp_path, capture_output=True)
        sp.run(["git", "config", "user.name", "Test"], cwd=tmp_path, capture_output=True)

        # Add file with secret
        secret_file = tmp_path / "secret.txt"
        secret_file.write_text('aws_key = "AKIALALEMEL33243OLIA"')

        sp.run(["git", "add", "."], cwd=tmp_path, capture_output=True)
        sp.run(["git", "commit", "-m", "add secret"], cwd=tmp_path, capture_output=True)

        # Scan with gitleaks git command
        result = subprocess.run(
            [str(gitleaks_binary), "git", str(tmp_path), "--report-format", "json", "--report-path", "-"],
            capture_output=True,
            text=True
        )

        assert result.returncode == 1  # Secrets found
        findings = json.loads(result.stdout)
        assert len(findings) > 0


class TestOutputValidation:
    """Tests for output format validation."""

    def test_json_output_has_required_fields(self, gitleaks_binary, tmp_path):
        """Test that JSON output contains all required fields."""
        test_file = tmp_path / "secret.txt"
        test_file.write_text('aws_key = "AKIALALEMEL33243OLIA"')

        result = subprocess.run(
            [str(gitleaks_binary), "dir", str(tmp_path), "--report-format", "json", "--report-path", "-"],
            capture_output=True,
            text=True
        )

        assert result.returncode == 1
        findings = json.loads(result.stdout)
        assert len(findings) > 0

        finding = findings[0]
        # Check for required fields (case-insensitive check)
        finding_keys_lower = {k.lower() for k in finding.keys()}
        assert "secret" in finding_keys_lower or "match" in finding_keys_lower
        assert "file" in finding_keys_lower
        assert "ruleid" in finding_keys_lower or "rule_id" in finding_keys_lower or "rule" in finding_keys_lower

    def test_junit_output_format(self, gitleaks_binary, tmp_path):
        """Test JUnit XML output format."""
        test_file = tmp_path / "secret.txt"
        test_file.write_text('aws_key = "AKIALALEMEL33243OLIA"')

        report_file = tmp_path / "report.xml"
        result = subprocess.run(
            [str(gitleaks_binary), "dir", str(tmp_path), "--report-format", "junit", "--report-path", str(report_file)],
            capture_output=True,
            text=True
        )

        assert result.returncode == 1
        assert report_file.exists()
        content = report_file.read_text()
        assert "<?xml" in content or "<testsuites" in content or "<testsuite" in content


class TestAllowlistFunctionality:
    """Tests for allowlist/ignore functionality."""

    def test_gitleaksignore_file(self, gitleaks_binary, tmp_path):
        """Test that .gitleaksignore file works."""
        # Create secret file
        secret_file = tmp_path / "secret.txt"
        secret_file.write_text('aws_key = "AKIALALEMEL33243OLIA"')

        # Create .gitleaksignore to ignore the file
        ignore_file = tmp_path / ".gitleaksignore"
        ignore_file.write_text("secret.txt")

        result = subprocess.run(
            [str(gitleaks_binary), "dir", str(tmp_path), "--report-format", "json", "--report-path", "-"],
            capture_output=True,
            text=True
        )

        # Should not detect because file is ignored
        assert result.returncode == 0

    def test_baseline_functionality(self, gitleaks_binary, tmp_path):
        """Test baseline file functionality to ignore known findings."""
        # Create secret file
        secret_file = tmp_path / "secret.txt"
        secret_file.write_text('aws_key = "AKIALALEMEL33243OLIA"')

        # First, generate baseline
        baseline_file = tmp_path / "baseline.json"
        result1 = subprocess.run(
            [str(gitleaks_binary), "dir", str(tmp_path), "--report-format", "json", "--report-path", str(baseline_file)],
            capture_output=True,
            text=True
        )
        assert result1.returncode == 1

        # Now scan with baseline - should find no NEW secrets
        result2 = subprocess.run(
            [str(gitleaks_binary), "dir", str(tmp_path), "--baseline-path", str(baseline_file)],
            capture_output=True,
            text=True
        )

        # Exit code 0 when no new secrets beyond baseline
        assert result2.returncode == 0


class TestVerboseAndRedact:
    """Tests for verbose output and redaction."""

    def test_redact_flag(self, gitleaks_binary, tmp_path):
        """Test that --redact flag redacts secrets from output."""
        test_file = tmp_path / "secret.txt"
        test_file.write_text('aws_key = "AKIALALEMEL33243OLIA"')

        result = subprocess.run(
            [str(gitleaks_binary), "dir", str(tmp_path), "--redact", "-v"],
            capture_output=True,
            text=True
        )

        assert result.returncode == 1
        # The full secret should not appear in output when redacted
        combined_output = result.stdout + result.stderr
        assert "AKIALALEMEL33243OLIA" not in combined_output or "REDACTED" in combined_output or "****" in combined_output

    def test_verbose_output(self, gitleaks_binary, tmp_path):
        """Test verbose output mode."""
        test_file = tmp_path / "secret.txt"
        test_file.write_text('aws_key = "AKIALALEMEL33243OLIA"')

        result = subprocess.run(
            [str(gitleaks_binary), "dir", str(tmp_path), "-v"],
            capture_output=True,
            text=True
        )

        assert result.returncode == 1
        # Verbose should show more information
        combined_output = result.stdout + result.stderr
        assert len(combined_output) > 0
'''

    return test_code


def main():
    # Generate and write test file
    test_code = generate_test_file()

    output_path = Path(__file__).parent / "tests" / "test_gitleaks_generated.py"
    output_path.write_text(test_code)

    print(f"Generated {output_path}")

    # Count tests
    test_count = test_code.count("def test_")
    print(f"Total tests generated: {test_count}")


if __name__ == "__main__":
    main()
