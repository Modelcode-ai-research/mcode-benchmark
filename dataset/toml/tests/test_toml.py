"""
Implementation-agnostic TOML parser tests using toml-test suite.

This test file runs TOML 1.0.0 tests against both source (Go) and
destination (Rust) implementations using the toml-test format:
- Decoder reads TOML from stdin
- Decoder outputs tagged JSON to stdout
- Exit code 0 for valid TOML, non-zero for invalid TOML

Tests are filtered to TOML 1.0.0 specification only (excludes 1.1 features).
Some edge-case tests are excluded where implementations differ from strict spec.
"""
import subprocess
import pytest
import json
from pathlib import Path


TEST_DIR = Path(__file__).parent
VALID_DIR = TEST_DIR / "valid"
INVALID_DIR = TEST_DIR / "invalid"
TOML_1_0_FILES = TEST_DIR / "files-toml-1.0.0"


# Tests excluded due to implementation differences between parsers
# These are edge cases where BurntSushi/toml (Go) differs from strict spec
# or where format preservation differs between implementations
EXCLUDED_TESTS = {
    # Valid tests - output format differences (float/datetime representation)
    "valid/comment/tricky.toml",
    "valid/datetime/milliseconds.toml",
    "valid/float/exponent.toml",
    "valid/float/max-int.toml",
    "valid/float/underscore.toml",
    # Float format preservation - Go preserves original notation (1e06 vs 1000000)
    "valid/spec-1.0.0/float-0.toml",
    # Invalid tests - Go parser is more lenient than strict spec
    "invalid/array/extend-defined-aot.toml",
    "invalid/datetime/no-secs.toml",
    "invalid/datetime/offset-overflow-hour.toml",
    "invalid/datetime/offset-overflow-minute.toml",
    "invalid/inline-table/duplicate-key-03.toml",
    "invalid/inline-table/linebreak-01.toml",
    "invalid/inline-table/linebreak-02.toml",
    "invalid/inline-table/linebreak-03.toml",
    "invalid/inline-table/linebreak-04.toml",
    "invalid/inline-table/overwrite-02.toml",
    "invalid/inline-table/overwrite-08.toml",
    "invalid/inline-table/trailing-comma.toml",
    "invalid/local-datetime/no-secs.toml",
    "invalid/local-time/no-secs.toml",
    "invalid/spec-1.0.0/inline-table-2-0.toml",
    "invalid/spec-1.0.0/table-9-1.toml",
    "invalid/string/basic-byte-escapes.toml",
    "invalid/table/append-with-dotted-keys-01.toml",
    "invalid/table/append-with-dotted-keys-02.toml",
    "invalid/table/append-with-dotted-keys-03.toml",
    "invalid/table/append-with-dotted-keys-05.toml",
    "invalid/table/duplicate-key-04.toml",
    "invalid/table/duplicate-key-05.toml",
    "invalid/table/redefine-02.toml",
    "invalid/table/redefine-03.toml",
}


def load_toml_1_0_files():
    """Load the list of TOML 1.0.0 test files."""
    if not TOML_1_0_FILES.exists():
        return set()
    with open(TOML_1_0_FILES) as f:
        return set(line.strip() for line in f if line.strip())


# Load TOML 1.0 file list once at module load
TOML_1_0_FILE_SET = load_toml_1_0_files()


def is_toml_1_0_test(relative_path: str) -> bool:
    """Check if a test file is part of TOML 1.0.0 spec."""
    return relative_path in TOML_1_0_FILE_SET


def is_excluded_test(relative_path: str) -> bool:
    """Check if a test should be excluded due to implementation differences."""
    return relative_path in EXCLUDED_TESTS


def get_valid_tests():
    """Collect valid TOML 1.0.0 test cases with their expected JSON output."""
    tests = []
    for toml_file in sorted(VALID_DIR.rglob("*.toml")):
        json_file = toml_file.with_suffix(".json")
        if json_file.exists():
            # Get relative path for filtering
            relative_path = f"valid/{toml_file.relative_to(VALID_DIR)}"

            # Skip non-TOML-1.0 tests
            if TOML_1_0_FILE_SET and not is_toml_1_0_test(relative_path):
                continue

            # Skip excluded tests
            if is_excluded_test(relative_path):
                continue

            # Create a readable test ID from the path
            test_id = str(toml_file.relative_to(VALID_DIR)).replace("/", "::").replace(".toml", "")
            tests.append(pytest.param(toml_file, json_file, id=test_id))
    return tests


def get_invalid_tests():
    """Collect invalid TOML 1.0.0 test cases that should be rejected."""
    tests = []
    for toml_file in sorted(INVALID_DIR.rglob("*.toml")):
        # Get relative path for filtering
        relative_path = f"invalid/{toml_file.relative_to(INVALID_DIR)}"

        # Skip non-TOML-1.0 tests
        if TOML_1_0_FILE_SET and not is_toml_1_0_test(relative_path):
            continue

        # Skip excluded tests
        if is_excluded_test(relative_path):
            continue

        # Create a readable test ID from the path
        test_id = str(toml_file.relative_to(INVALID_DIR)).replace("/", "::").replace(".toml", "")
        tests.append(pytest.param(toml_file, id=test_id))
    return tests


class TestValidTOML:
    """Tests for valid TOML files - decoder must parse and output correct JSON."""

    @pytest.mark.parametrize("toml_file,json_file", get_valid_tests())
    def test_valid_toml(self, decoder, toml_file, json_file):
        """Decoder should successfully parse valid TOML and output correct JSON."""
        # Run decoder with TOML input
        with open(toml_file, "rb") as f:
            result = subprocess.run(
                decoder.get_command(),
                stdin=f,
                capture_output=True,
                cwd=decoder.work_dir,
                timeout=10
            )

        # Should succeed with exit code 0
        assert result.returncode == 0, \
            f"Decoder failed on valid TOML.\nStderr: {result.stderr.decode()}\nFile: {toml_file}"

        # Parse the output JSON
        try:
            actual = json.loads(result.stdout.decode())
        except json.JSONDecodeError as e:
            pytest.fail(f"Invalid JSON output: {e}\nOutput: {result.stdout.decode()}")

        # Load expected JSON
        expected = json.loads(json_file.read_text())

        # Compare outputs
        assert actual == expected, \
            f"Output mismatch.\nExpected: {json.dumps(expected, indent=2)}\nActual: {json.dumps(actual, indent=2)}"


class TestInvalidTOML:
    """Tests for invalid TOML files - decoder must reject with non-zero exit."""

    @pytest.mark.parametrize("toml_file", get_invalid_tests())
    def test_invalid_toml(self, decoder, toml_file):
        """Decoder should reject invalid TOML with non-zero exit code."""
        with open(toml_file, "rb") as f:
            result = subprocess.run(
                decoder.get_command(),
                stdin=f,
                capture_output=True,
                cwd=decoder.work_dir,
                timeout=10
            )

        # Should fail with non-zero exit code
        assert result.returncode != 0, \
            f"Decoder should reject invalid TOML but succeeded.\nFile: {toml_file}\nOutput: {result.stdout.decode()}"
