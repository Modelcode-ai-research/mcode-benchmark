# MoCode Benchmark - POC Report

## Overview

MoCode Benchmark is an evaluation framework for measuring AI agents' ability to translate software projects across programming languages while maintaining functional equivalence.

**Core Principle:** Implementation-agnostic testing - tests verify behavior through standardized interfaces, not implementation details.

## Supported Project Types

Projects must have naturally standardized interfaces (no adapters or wrappers needed):

| Type | Interface | Why It Works |
|------|-----------|--------------|
| CLI Tools | stdin/stdout/args/exit code | Universal across all languages |
| REST APIs | HTTP request/response | Standardized protocol |
| GraphQL APIs | HTTP + GraphQL query | Standardized query language |
| gRPC Services | Protobuf over HTTP/2 | Language-agnostic IDL |
| File Processors | File(s) in → File(s) out | Files are universal |

**Key Insight:** The interface itself must be the contract. If you need to build an adapter layer, the project doesn't fit the framework.

## Framework Architecture

```
benchmark/
├── workspace/
│   ├── src/          # Source implementation
│   ├── dst/          # Target implementation (to be translated)
│   └── prompt.md     # Agent instructions
├── tests/            # Implementation-agnostic tests (hidden from agent)
├── benchmark.yml     # Configuration
├── test.py           # Test runner
├── Dockerfile.dev    # Multi-runtime container
└── docker-compose.dev.yml
```

**Test Execution Flow:**
1. Create temporary workspace with tests
2. Build implementation in Docker container
3. Run pytest against binary/server
4. Report metrics (Build Success, Pass Rate)
5. Cleanup

**Metrics:**
- **Build Success:** 0 or 1
- **Pass Rate:** 0.0 - 1.0

## Benchmark Instances

| Repository | Domain | LOC | Translation | Database | Auth | Status | Challenge |
|------------|--------|-----|-------------|----------|------|--------|-----------|
| hello-world-api | REST API | 14 | Python → Java | No | No | Processing | |
| task-management-api | REST API | 762 | Go → Python | No | No | Processing | |
| realworld-api | REST API | 8,108 | Java → TypeScript | SQLite | JWT | Processing | |
| charcoal-cli | CLI Tool | 15,805 | TypeScript → Python | No | No | Completed | |
| jq-gojq | CLI Tool | 224,800 | C → Go | No | No | Processing | Filtering module imports, internal features, error message differences |

## Key Design Decisions

### 1. Implementation-Agnostic Tests
Tests verify observable behavior, not internal implementation:
- For CLI: Compare stdout/stderr output
- For REST: Compare HTTP response status, headers, body
- Semantic comparison (JSON equality) rather than string matching

### 2. Test Generation from Source Test Suites
For projects with existing test suites (e.g., jq), we:
1. Parse the source test format
2. Convert to pytest
3. Filter non-implementation-agnostic tests

### 3. Filtering Non-Portable Tests
Remove tests that depend on:
- Module/plugin systems (require external files)
- Internal/debug features (not public API)
- Platform-specific behavior
- Implementation-specific error message wording (debatable - can keep with clear instructions)

### 4. Output Comparison Strategy
- Compare output values only, not exit codes (matches how jq's internal tests work)
- Parse JSON semantically to handle formatting differences
- Use `-c` (compact) flag for consistent output format

## Findings

### jq-gojq Results
- **jq (source):** 100% pass rate (430/430 tests)
- **gojq (reference Go impl):** 88.8% pass rate (382/430 tests)

### gojq Failure Categories
| Category | Count | Impact |
|----------|-------|--------|
| Error message wording | ~30 | Cosmetic - same error, different text |
| Array slice with floats | 6 | Behavioral edge case |
| Large number precision | 4 | IEEE 754 float64 limits |
| NaN/Infinity handling | 4 | Edge case |
| limit() function | 1 | Behavioral |
| BOM handling | 1 | Edge case |
| String indexing | 1 | Behavioral |

**Key Insight:** Most failures are cosmetic (error message wording) or edge cases. Core functionality compatibility is ~96%+.

## Test Philosophy

1. **Black-box testing:** Only test observable behavior
2. **Interface as contract:** The CLI/HTTP interface defines what must be preserved
3. **Semantic equivalence:** Same logical output, not byte-for-byte identical
4. **Filter implementation-specific tests:** Remove tests that can't work across implementations

## Next Steps

### Immediate
- [ ] Validate all benchmarks with `python3 test.py --test src`

### Future
- Complete coreutils-cli benchmark
- Run baseline evaluation with AI agents
- Establish pass rate thresholds for "successful" translation
- Add more benchmark instances across different domains

## Usage

```bash
# Run tests on source implementation
python3 test.py --test src

# Run tests on destination implementation
python3 test.py --test dst

# Run tests on both
python3 test.py --test both
```

## Requirements

- Docker and Docker Compose
- Python 3 with pytest: `pip3 install pyyaml pytest`
