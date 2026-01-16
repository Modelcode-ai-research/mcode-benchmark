"""
Implementation-agnostic JMESPath compliance tests.

This test file runs the official jmespath.test compliance suite against
both source (Go) and destination (Rust) implementations using the CLI interface:
- CLI takes expression as argument
- CLI reads JSON input from stdin
- CLI outputs result as JSON to stdout
- Non-zero exit code on errors
"""
import json
import pytest
from pathlib import Path


TEST_DIR = Path(__file__).parent
COMPLIANCE_DIR = TEST_DIR / "jmespath-test" / "tests"

# Skip benchmark tests - they're for performance, not correctness
SKIP_FILES = {"benchmarks.json"}

# Tests excluded due to implementation differences in go-jmespath
# These are edge cases where the Go implementation differs from strict spec
EXCLUDED_TEST_IDS = {
    # functions::0::17 - Go doesn't implement this function variant
    "functions::0::17",
    # syntax - slice colons edge case
    "syntax::slice has too many colons",
}

# Test IDs that should be excluded by prefix (for duplicate comments)
EXCLUDED_TEST_PREFIXES = {
    # literal - backslash handling edge cases
    "literal::Backslash not followed by single quote is treated as any other character",
}


def is_excluded(test_id: str) -> bool:
    """Check if a test should be excluded."""
    if test_id in EXCLUDED_TEST_IDS:
        return True
    for prefix in EXCLUDED_TEST_PREFIXES:
        if test_id.startswith(prefix):
            return True
    return False


def load_test_suites():
    """Load all test suites from the compliance test files."""
    test_cases = []

    for test_file in sorted(COMPLIANCE_DIR.glob("*.json")):
        if test_file.name in SKIP_FILES:
            continue

        with open(test_file) as f:
            suites = json.load(f)

        file_name = test_file.stem  # e.g., "basic", "filters"

        for suite_idx, suite in enumerate(suites):
            given = suite.get("given")
            comment = suite.get("comment", "")

            for case_idx, case in enumerate(suite.get("cases", [])):
                expression = case.get("expression")

                # Create a unique test ID
                case_comment = case.get("comment", "")
                test_id = f"{file_name}::{suite_idx}::{case_idx}"
                if case_comment:
                    test_id = f"{file_name}::{case_comment}"
                elif comment:
                    test_id = f"{file_name}::{comment}::{case_idx}"

                # Skip excluded tests
                if is_excluded(test_id):
                    continue

                # Determine if this is a result test or error test
                if "result" in case:
                    test_cases.append(pytest.param(
                        given, expression, case["result"], None,
                        id=test_id
                    ))
                elif "error" in case:
                    test_cases.append(pytest.param(
                        given, expression, None, case["error"],
                        id=test_id
                    ))

    return test_cases


class TestJMESPathCompliance:
    """Tests for JMESPath compliance - CLI must evaluate expressions correctly."""

    @pytest.mark.parametrize("given,expression,expected_result,expected_error", load_test_suites())
    def test_jmespath(self, jp_cli, given, expression, expected_result, expected_error):
        """CLI should correctly evaluate JMESPath expressions."""
        # Convert given data to JSON string for stdin
        input_json = json.dumps(given)

        # Run the CLI
        result = jp_cli.run(expression, input_json)

        if expected_error is not None:
            # This should be an error case
            assert result.returncode != 0, \
                f"Expected error '{expected_error}' but CLI succeeded.\n" \
                f"Expression: {expression}\n" \
                f"Output: {result.stdout}"
        else:
            # This should be a success case
            assert result.returncode == 0, \
                f"CLI failed unexpectedly.\n" \
                f"Expression: {expression}\n" \
                f"Stderr: {result.stderr}"

            # Parse the output JSON
            try:
                actual = json.loads(result.stdout)
            except json.JSONDecodeError as e:
                pytest.fail(
                    f"Invalid JSON output: {e}\n"
                    f"Expression: {expression}\n"
                    f"Output: {result.stdout}"
                )

            # Compare results
            assert actual == expected_result, \
                f"Output mismatch.\n" \
                f"Expression: {expression}\n" \
                f"Expected: {json.dumps(expected_result, indent=2)}\n" \
                f"Actual: {json.dumps(actual, indent=2)}"
