---
description: Add a new benchmark from a GitHub repository
argument-hint: <github-url> <target-language>
allowed-tools: Bash, Read, Write, Edit, Grep, Glob
---

Add a new benchmark from the GitHub repository at $ARGUMENTS.

**Prerequisites**: Run `/evaluate-benchmark <url>` first and confirm the repo meets selection criteria.

## Arguments
- First argument: GitHub URL of the source repository
- Second argument: Target language for translation (e.g., go, rust, python)

## Steps

Follow the process in ADDING_BENCHMARKS.md:

### 1. Determine benchmark details
- Infer benchmark name from repo name
- Detect source language from repository
- Determine benchmark type (cli or server) from interface

### 2. Initialize benchmark
```bash
python3 scripts/init_benchmark.py \
  --name "<benchmark-name>" \
  --type <cli|server> \
  --source <source-language> \
  --target <target-language> \
  --description "<description>" \
  --source-desc "<source description>" \
  --target-desc "<target description>" \
  --source-build "<build command>" \
  --source-run "<run command>"
```

### 3. Clone source into workspace
```bash
# Clone at specific tag if available, otherwise default branch
git clone <github-url> dataset/<benchmark-name>/workspace/src --depth 1 --recurse-submodules [--branch <tag>]

# IMPORTANT: Capture commit SHA before deleting .git
cd dataset/<benchmark-name>/workspace/src
git rev-parse HEAD  # Record this for metadata.yml source_commit
cd -

rm -rf dataset/<benchmark-name>/workspace/src/.git
```

**Record the commit SHA** - you'll need it for `metadata.yml` provenance section.

### 4. Convert tests
- Locate tests in the source repository
- Convert to pytest format in `dataset/<benchmark-name>/tests/`
- Exclude tests that rely on internal implementation details
- See ADDING_BENCHMARKS.md "Converting Tests" section

### 5. Update configuration
- Edit `benchmark.yml` with correct build/run commands
- Edit `Dockerfile.dev` to install required runtimes
- Generate prompt: `python3 generate_prompts.py --benchmark <name>`
- Generate metadata: `python3 scripts/generate_metadata.py --benchmark <name>`
- **Edit `metadata.yml`** to add provenance fields:
  - `source_commit`: The commit SHA captured in step 3 (required)
  - `source_version`: The tag/version if cloned from a release (optional)

### 6. Verify
```bash
python3 run_benchmarks.py --test src --benchmark <name>
```

## Output

Provide a final summary:
- Benchmark name and location
- Source and target languages
- Number of tests converted
- Verification results (build success, pass rate)
