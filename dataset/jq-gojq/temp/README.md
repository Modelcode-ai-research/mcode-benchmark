# jq-gojq Benchmark

A comprehensive benchmark for evaluating AI agents' ability to translate the jq JSON processor from C to Go.

## Overview

**Source**: [jq](https://github.com/jqlang/jq) - JSON processor written in C
**Destination**: [gojq](https://github.com/itchyny/gojq) - Pure Go implementation of jq

This benchmark tests CLI-level compatibility between jq and gojq implementations, focusing on implementation-agnostic functionality that works identically across both tools.

## Test Suite

### Total Tests: 432
- **Basic tests** (`test_jq.py`): 17 tests covering essential jq features
- **Comprehensive tests** (`test_jq_comprehensive.py`): 415 tests from jq's official test suite

### Test Generation

Tests are auto-generated from jq's official test suite (`workspace/src/tests/jq.test`) using `generate_all_tests.py`:

```bash
python3 generate_all_tests.py
```

The generator:
1. Parses jq.test format (program, input, multiple outputs per test)
2. Filters out non-implementation-agnostic tests:
   - 10 module import tests (require external `.jq` files)
   - 2 internal feature tests (`$__loc__` debugging variable)
3. Generates pytest tests with:
   - `-c` flag for compact JSON output
   - Semantic JSON comparison (not string comparison)
   - Support for multiple outputs per test case

### Test Approach

All tests use a subprocess-based CLI approach:
- Run binaries with input via stdin
- Capture stdout/stderr
- Parse JSON outputs and compare semantically
- Works identically for both jq and gojq binaries

## Results

### jq (Source Implementation)
✅ **431/444 tests passed (97%)**
- 13 failures: All module import tests (require external `.jq` files not included in binary)

### gojq (Destination Implementation)
✅ **381/444 tests passed (86%)**
- 63 failures broken down as:
  - 9 module import tests (same as jq)
  - 35 error message wording differences (functionally equivalent)
  - 11 missing minor features ($__loc__, NaN handling)
  - 8 behavioral edge cases (limit(), numeric precision)

See `failure_analysis.md` for detailed breakdown of gojq failures.

## Key Findings

### 1. Implementation-Agnostic Tests
After filtering out tests requiring external files or internal features, we have **432 implementation-agnostic CLI tests** that work on any jq-compatible implementation.

### 2. gojq Compatibility
gojq demonstrates **high compatibility** with jq:
- **88% overall pass rate** (379/432 implementation-agnostic tests)
- **~96% functional compatibility** when excluding error message wording differences
- **All 17 basic tests pass** - core JSON processing works identically

### 3. Failure Analysis
Most gojq failures (~66%) are cosmetic error message differences, not functional issues:
- jq: `"Cannot iterate over number (123)"`
- gojq: `"cannot iterate over: number (123)"`

Both implementations detect the same errors and fail appropriately - only the wording differs.

### 4. Error Messages as Data
In jq, error messages can be output values via `try-catch` blocks:
```bash
$ echo '123' | jq 'try .[] catch .'
"Cannot iterate over number (123)"
```
This means error message wording is part of the functional API, not just diagnostic output.

## Usage

### Run Basic Tests Only (Recommended)
```bash
./test.sh  # Uses benchmark.yml which runs test_jq.py by default
```

### Run Comprehensive Test Suite
Edit `benchmark.yml` to enable comprehensive tests:
```yaml
testing:
  test_files:
    - "test_jq.py"
    - "test_jq_comprehensive.py"  # Uncomment this line
```

Then run:
```bash
./test.sh
```

### Test Individual Implementations
```bash
# Test source (jq)
python3 test.py --test src

# Test destination (gojq)
python3 test.py --test dst

# Test both
python3 test.py --test both
```

## Agent Evaluation Recommendation

For AI agents translating jq to another language:

### Target Metrics
- **Minimum**: All 17 basic tests must pass (100%)
- **Target**: 95%+ pass rate on comprehensive suite (410+/432 tests)
- **Excellence**: 96%+ functional compatibility (matching gojq)

### Requirements
1. **Core functionality**: All JSON processing functions, filters, operators
2. **Error handling**: Proper error detection (message wording can differ if documented)
3. **Edge cases**: Handle limit(), numeric precision, array operations correctly
4. **CLI interface**: Accept programs, read stdin, write stdout, proper exit codes

### Acceptable Differences
- Error message wording (if functionally equivalent)
- Numeric precision within IEEE 754 float64 limits
- Output formatting (as long as valid JSON)

### Not Acceptable
- Missing core functions (map, select, keys, etc.)
- Incorrect results on basic operations
- Different behavior on valid inputs
- Silent failures or wrong exit codes

## Documentation

- `README_TESTING.md` - Detailed testing strategy and options
- `failure_analysis.md` - Complete analysis of gojq test failures
- `benchmark.yml` - Benchmark configuration
- `generate_all_tests.py` - Test generator source code

## Building and Running

### Prerequisites
- Docker and Docker Compose
- Python 3 with PyYAML and pytest
- Hurl (for API testing, though this benchmark uses direct CLI testing)

### Build Source (jq)
```bash
cd workspace/src
autoreconf -i
./configure --with-oniguruma=builtin
make
./jq --version
```

### Build Destination (gojq)
```bash
cd workspace/dst
go mod download
go build -o gojq ./cmd/gojq
./gojq --version
```

## Project Structure

```
jq-gojq/
├── benchmark.yml              # Benchmark configuration
├── generate_all_tests.py      # Test generator
├── test.py                    # Manual test runner
├── Dockerfile.dev             # Development container
├── docker-compose.dev.yml     # Container orchestration
├── workspace/
│   ├── src/                   # jq source (C implementation)
│   ├── dst/                   # gojq source (Go implementation)
│   └── prompt.md              # Generated agent instructions
├── tests/
│   ├── test_jq.py            # 17 basic tests
│   ├── test_jq_comprehensive.py  # 415 comprehensive tests
│   └── conftest.py           # Pytest configuration
├── README.md                  # This file
├── README_TESTING.md          # Testing strategy details
└── failure_analysis.md        # gojq failure analysis
```

## Design Decisions

### 1. Filtering Non-CLI Tests
Excluded tests that require:
- External `.jq` module files (not part of binary CLI tool)
- Internal debugging features (`$__loc__` not public API)

Rationale: Focus on implementation-agnostic CLI behavior that any jq-compatible tool should provide.

### 2. Keeping Error Message Tests
Despite gojq having different error message wording, we keep these tests in the suite.

Rationale: Error messages are part of the functional output (via try-catch), and agents should be instructed to match exact error messages for full compatibility.

### 3. Semantic JSON Comparison
Tests parse JSON outputs and compare values, not strings.

Rationale: Handles formatting differences (whitespace, key ordering) while ensuring functional equivalence.

### 4. Compact Output Mode
All tests use `-c` flag for compact JSON output.

Rationale: Eliminates pretty-printing differences between implementations, simplifies comparison.

## Conclusion

The jq-gojq benchmark provides a rigorous test suite for evaluating jq implementations. With 432 implementation-agnostic tests derived from jq's official test suite, it offers:

- **High coverage**: Tests basic operations through complex edge cases
- **Real-world validation**: Based on jq's production test suite
- **Clear metrics**: Pass rate indicates compatibility level
- **Actionable results**: Failure analysis guides improvement efforts

gojq's 88% pass rate (96% functional) demonstrates that high-quality reimplementation is achievable. This benchmark sets a clear target for AI agents attempting similar translations.
