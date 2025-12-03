# ISS-005: Python symlink issue in containers

**Status:** Resolved
**Priority:** Medium
**Benchmark:** task-management-api, hello-world-api

## Description

In Docker containers, `python` command is not available, only `python3`. When `run_cmd` in benchmark.yml specifies `python app.py`, either:
1. The command fails
2. The agent creates a symlink `python -> /usr/bin/python3` which causes issues with `shutil.copytree` on macOS (permission error when copying symlinks to system files)

## Affected Files

- `benchmark.yml` files with `run_cmd: "python app.py"`
- `Dockerfile.dev` files missing python symlink

## Possible Solutions

1. Add `ln -sf /usr/bin/python3 /usr/bin/python` in all Dockerfile.dev files
2. Change all `run_cmd` to use `python3` instead of `python`
3. Both - add symlink in Dockerfile and use `python3` in run_cmd for consistency
