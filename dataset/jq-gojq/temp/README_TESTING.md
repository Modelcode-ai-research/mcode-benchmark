# Testing Strategy for jq-gojq Benchmark

## Current Test Status

**Total Tests**: 432 (17 basic + 415 comprehensive)
- **Basic tests** (`test_jq.py`): 17 tests covering essential jq features
- **Comprehensive tests** (`test_jq_comprehensive.py`): 415 tests from jq's official test suite

**Filtered Out** (not implementation-agnostic):
- 10 module import tests (require external `.jq` files)
- 2 internal feature tests (`$__loc__` debugging variable)

**Test Format**: All comprehensive tests use the `-c` (compact output) flag and parse outputs as JSON for semantic comparison. This handles formatting differences between implementations.

### Test Results

**jq (C - Source Implementation)**:
- ✅ **431/444 passed (97%)**
- ❌ 13 failures (all module import tests requiring external `.jq` files)

**gojq (Go - Destination Implementation)**:
- ✅ **381/444 passed (86%)**
- ❌ 63 failures:
  - 9 module import tests (same as jq)
  - 35 error message wording differences (functionally equivalent)
  - 11 missing minor features ($__loc__, NaN handling)
  - 8 behavioral edge cases (limit(), numeric precision)

See `FAILURE_ANALYSIS.md` for detailed breakdown of gojq failures.

**Known Issues**: Some tests may fail on one or both implementations. Common reasons for failures:
1. **Error message differences**: jq and gojq use different error messages
2. **Numeric precision**: Floating point rounding differences
3. **Unicode escaping**: Different escape sequence formats
4. **Feature differences**: Some jq features may not be fully implemented in gojq
5. **Edge cases**: Minor behavioral differences in corner cases

## Recommended Approach

### Option 1: Use Basic Tests Only (Current Default)
The 17 basic tests in `test_jq.py` cover core functionality and should pass reliably.

**To use**:
```yaml
# benchmark.yml
testing:
  test_files:
    - "test_jq.py"
```

### Option 2: Run Full Suite and Accept Failures
Run all 427 tests and accept that some will fail. Useful for comprehensive coverage.

**To use**:
```yaml
# benchmark.yml
testing:
  test_files:
    - "test_jq.py"
    - "test_jq_comprehensive.py"
```

### Option 3: Filter Tests Inside Docker
Since binaries only run in Docker, filter tests there:

```bash
# Run this inside Docker or in test.py
cd /workspace
pytest tests/test_jq_comprehensive.py --binary-path=/workspace/src/jq -v --tb=no -q > passed_tests.txt
pytest tests/test_jq_comprehensive.py --binary-path=/workspace/dst/gojq -v --tb=no -q > gojq_passed.txt

# Find tests that passed on both
grep PASSED passed_tests.txt | cut -d' ' -f1 > jq_passed_list.txt
grep PASSED gojq_passed.txt | cut -d' ' -f1 > gojq_passed_list.txt
comm -12 <(sort jq_passed_list.txt) <(sort gojq_passed_list.txt) > both_passed.txt
```

## Generating Filtered Tests

If you want to create a filtered test file with only passing tests:

1. Run tests and capture results:
```bash
python3 test.py --test both 2>&1 | tee test_results.log
```

2. Extract passing test names from log
3. Modify `generate_all_tests.py` to include only those tests

## Current Benchmark Configuration

The benchmark is currently configured to use both test files. You can modify `benchmark.yml`:

```yaml
testing:
  tool: pytest
  test_files:
    - "test_jq.py"  # 17 basic tests - reliable
    # - "test_jq_comprehensive.py"  # 427 comprehensive - comment out to skip
  test_dir: "tests"
```

## Test Categories in Comprehensive Suite

- **Array operations**: 177 tests
- **Built-in functions**: 81 tests
- **Operators**: 66 tests
- **Other features**: 43 tests
- **Pipe operations**: 41 tests
- **User-defined functions**: 7 tests
- **Format functions**: 5 tests
- **Error handling**: 4 tests
- **Basic filters**: 2 tests
- **Variables**: 1 test

## Recommendations

For **agent evaluation**:
- Use `test_jq.py` (17 tests) for fast, reliable validation
- These cover the most important jq features agents need to implement

For **comprehensive validation**:
- Use both test files
- jq achieves 97% pass rate (431/444)
- gojq achieves 86% pass rate (381/444)
- Most failures are error message wording, not functional issues
