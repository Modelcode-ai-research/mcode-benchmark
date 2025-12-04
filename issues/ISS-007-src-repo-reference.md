# ISS-007: Use GitHub link and commit hash instead of bundled src

**Status:** Open
**Priority:** Medium
**Benchmark:** All

## Description

Currently, the source implementations are bundled directly in `workspace/src/`. Instead, we should only store a reference to the original repository (GitHub URL + commit hash) and clone it during setup.

## Benefits

- Smaller repository size
- Clear provenance tracking
- Easier to update to newer versions
- Avoids potential license issues from bundling third-party code

## Proposed Change

In `metadata.yml` or `benchmark.yml`, store:
```yaml
source:
  repo: "https://github.com/owner/repo"
  commit: "abc123..."
```

Then clone the repo at the specified commit during benchmark setup.
