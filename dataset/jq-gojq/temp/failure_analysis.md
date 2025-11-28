# gojq Test Failure Analysis

## Summary (Implementation-Agnostic Tests Only)
- **Total tests**: 432 (17 basic + 415 comprehensive)
- **Passed**: ~379 (88%)
- **Failed**: ~53 (12%)

**Filtered out** (not implementation-agnostic):
- 10 module import tests (require external .jq files)
- 2 internal feature tests (`$__loc__` debugging variable)

## Failure Categories

### 1. Error Message Format Differences (~35 failures, 66%)
gojq uses different error message wording than jq:

**Examples**:
- jq: `"Cannot iterate over number (123)"`
- gojq: `"cannot iterate over: number (123)"`

- jq: `"array ([]) only strings have UTF-8 byte length"`
- gojq: `"utf8bytelength cannot be applied to: array ([])"`

- jq: `"Cannot index number with string \"a\""`
- gojq: `"expected an object but got: number (1)"`

- jq: `"Out of bounds negative array index"`
- gojq: `"setpath([-1]; 2) cannot be applied to null: array index should not be negative: -1"`

**Subcategories**:
- Path expression errors (7 failures)
- Type errors (12 failures)
- Function application errors (8 failures)
- Array/object access errors (8 failures)

### 2. Missing Features (~8 failures, 15%)
- **fromjson with "nan"**: Different parsing behavior (2 failures)
- **Invalid JSON handling**: Different error behavior (4 failures)
- **Numeric precision**: Large number handling differs (1 failure)
  - jq: `-9007199254740992`
  - gojq: `-9007199254740993`

### 3. Behavioral Differences (~8 failures, 15%)
- **limit() function**: Different output (3 failures)
  - jq: `[1, 2, 3]`
  - gojq: `[1, 2]`
- **Array operations**: Edge case differences (5 failures)

## Key Observations

1. **Implementation-agnostic tests only**: Filtered out 10 module import tests that require external .jq files
2. **Most failures are cosmetic**: Error message wording differences, not functional issues
3. **Core functionality works**: 88% pass rate shows strong compatibility
4. **All 17 basic tests pass**: Core JSON processing works identically

## Conclusion

gojq is **highly compatible** with jq for CLI usage. The 12% failure rate (~51/432) breaks down as:
- **~69% (35/51)**: Different error message wording - functionally equivalent
- **~16% (8/51)**: Missing minor features (NaN handling, numeric precision)
- **~16% (8/51)**: Actual behavioral differences in edge cases

**Functional compatibility**: ~96% when excluding error message wording differences (397/432 tests). For typical jq use cases (JSON querying/transformation), gojq is an excellent drop-in replacement.

## Agent Evaluation Recommendation

For an AI agent translating jq to another language:
- **Target**: 95%+ pass rate (410+/432 tests)
- **Core requirement**: All 17 basic tests must pass
- **Acceptable differences**: Error message wording can differ
- **Must implement**: All JSON processing functions, filters, operators
- **Edge cases**: Should handle limit(), numeric precision correctly
