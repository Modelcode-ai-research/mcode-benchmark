# jq-gojq Benchmark

Evaluates translation of the jq JSON processor from C to Go.

## Test Suite

**430 tests** in `tests/test_jq.py`:
- 17 basic feature tests (identity, field access, map, select, etc.)
- 413 tests from jq's official test suite (`workspace/src/tests/jq.test`)

## Test Generation

```bash
python3 generate_all_tests.py
```

This parses `jq.test` and generates `tests/test_jq.py`.

### jq.test Format

```
<program>
<input>
<expected_output_1>
<expected_output_2>
...
<blank line>
```

### Filtering

Tests are filtered to be implementation-agnostic:

- **Module imports** (`import`, `include`, `modulemeta`) - require external .jq files
- **Internal features** (`$__loc__`) - debugging variable, not public API

### Test Execution

Tests run the binary via subprocess and compare JSON output semantically:

```python
result = subprocess.run([binary, "-c", program], input=input_json, ...)
actual = [json.loads(line) for line in result.stdout.split("\n")]
expected = [json.loads(line) for line in expected_outputs]
assert actual == expected
```

Note: Exit codes are not checked, only output values. This matches jq's internal test behavior where partial output with errors is valid.

## Running Tests

```bash
# Test source (jq)
python3 test.py --test src

# Test destination (gojq)
python3 test.py --test dst

# Test both
python3 test.py --test both
```

## Results

| Implementation | Pass Rate |
|---------------|-----------|
| jq (source)   | 100%      |
| gojq (dest)   | 88.8%     |

gojq failures are due to error message wording differences and minor behavioral variations.
