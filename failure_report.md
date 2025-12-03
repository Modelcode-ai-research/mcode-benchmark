# Charcoal-CLI dst Test Failures: Root Cause Report

## Summary

The Python dst implementation fails 192 out of 195 tests due to two translation errors.

## Issue 1: Wrong Config File Path (affects all tests)

| | Location |
|--|--|
| TypeScript src | `.git/.graphite_repo_config` |
| Python dst | `./.graphite_repo_config` |

**Cause:** The agent used `git rev-parse --show-toplevel` (returns repo root) instead of `git rev-parse --git-common-dir` (returns `.git` directory).

## Issue 2: Missing `--trunk` Flag (affects 115 tests)

| | CLI syntax |
|--|--|
| TypeScript src | `repo init --trunk main` |
| Python dst | `repo init main` (positional only) |

**Cause:** The agent used `@click.argument('trunk')` instead of `@click.option('--trunk')`, creating a positional argument instead of a flag.

## Why These Were Missed

Both issues could have been caught by examining the TypeScript test files in `src/apps/cli/test/`, which clearly show:
- Config path: `.git/.graphite_repo_config`
- CLI usage: `['repo', 'init', '--trunk', 'main']`

The agent focused on translating the main source code but did not examine the test files for implementation details.
