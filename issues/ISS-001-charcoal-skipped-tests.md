# ISS-001: charcoal-cli has 21 skipped tests

**Status:** Open
**Priority:** Medium
**Benchmark:** charcoal-cli

## Description

Tests conditionally skip based on "scene" type (BasicScene, TrailingProdScene). Each test only runs in one scene, resulting in 21 skipped tests per run. Benchmarks should have no skipped tests - each test should either pass or fail.
