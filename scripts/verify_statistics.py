#!/usr/bin/env python3
"""
Verify benchmark statistics against actual values.
Compares metadata.yml values with fresh calculations using cloc.
"""

import os
import re
import sys
import json
import yaml
import subprocess
from pathlib import Path
from urllib.request import urlopen, Request
from urllib.error import URLError, HTTPError


# Directories to exclude from LOC counting (build artifacts only)
EXCLUDE_DIRS = ["node_modules", "target", "build", "dist", "vendor", ".git", "__pycache__"]


def count_loc_with_cloc(src_dir: Path) -> int:
    """Count lines of code using cloc (all code files, excluding build artifacts)."""
    if not src_dir.exists():
        return 0

    exclude_arg = ",".join(EXCLUDE_DIRS)
    try:
        result = subprocess.run(
            ["cloc", "--json", f"--exclude-dir={exclude_arg}", str(src_dir)],
            capture_output=True,
            text=True,
            timeout=60
        )
        if result.returncode == 0:
            data = json.loads(result.stdout)
            return data.get("SUM", {}).get("code", 0)
    except (subprocess.TimeoutExpired, json.JSONDecodeError, FileNotFoundError) as e:
        print(f"  Warning: cloc failed: {e}")
    return 0


def count_tests(test_dir: Path) -> int:
    """Count test cases using pytest --collect-only."""
    if not test_dir.exists():
        return 0

    # Try pytest --collect-only first (handles parameterized tests)
    try:
        # Find conftest.py to check for required options
        conftest = test_dir / "conftest.py"
        extra_args = []
        if conftest.exists():
            content = conftest.read_text()
            # Add dummy values for common required options
            if "--work-dir" in content:
                extra_args.extend(["--work-dir=/tmp"])
            if "--run-cmd" in content:
                extra_args.extend(["--run-cmd=true"])
            if "--binary" in content:
                extra_args.extend(["--binary=/bin/true"])

        cmd = [
            sys.executable, "-m", "pytest",
            "--collect-only", "-q",
            str(test_dir)
        ] + extra_args

        result = subprocess.run(
            cmd,
            capture_output=True,
            text=True,
            timeout=30
        )

        if result.returncode == 0:
            # Parse "X tests collected" from output
            for line in result.stdout.split('\n'):
                if 'test' in line and 'collected' in line:
                    # Extract number: "888 tests collected" or "1 test collected"
                    match = re.search(r'(\d+)\s+tests?\s+collected', line)
                    if match:
                        return int(match.group(1))
    except (subprocess.TimeoutExpired, FileNotFoundError, Exception):
        pass

    # Fallback: count def test_* functions
    count = 0
    for test_file in test_dir.rglob("*.py"):
        try:
            content = test_file.read_text()
            count += len(re.findall(r'^\s*def\s+test_', content, re.MULTILINE))
            count += len(re.findall(r'^\s*async\s+def\s+test_', content, re.MULTILINE))
        except Exception:
            pass
    return count


def verify_url(url: str) -> tuple[bool, str]:
    """Verify that a URL is accessible."""
    if not url:
        return False, "No URL"

    try:
        req = Request(url, method='HEAD')
        req.add_header('User-Agent', 'Mozilla/5.0 (compatible; verify-statistics/1.0)')
        with urlopen(req, timeout=10) as response:
            return True, f"OK ({response.status})"
    except HTTPError as e:
        return False, f"HTTP {e.code}"
    except URLError as e:
        return False, f"Error: {e.reason}"
    except Exception as e:
        return False, f"Error: {e}"


def load_metadata(benchmark_dir: Path) -> dict:
    """Load metadata.yml file."""
    metadata_file = benchmark_dir / "metadata.yml"
    if not metadata_file.exists():
        return {}
    with open(metadata_file) as f:
        return yaml.safe_load(f) or {}


def verify_benchmark(benchmark_dir: Path) -> dict:
    """Verify all statistics for a single benchmark."""
    metadata = load_metadata(benchmark_dir)

    src_dir = benchmark_dir / "workspace" / "src"
    test_dir = benchmark_dir / "tests"

    # Get reported values
    reported_loc = metadata.get("complexity", {}).get("loc", 0)
    reported_tests = metadata.get("complexity", {}).get("test_count", 0)
    source_repo = metadata.get("provenance", {}).get("source_repo", "")
    license_info = metadata.get("provenance", {}).get("license", "")
    source_language = metadata.get("source_language", "")

    # Calculate actual values
    actual_loc = count_loc_with_cloc(src_dir)
    actual_tests = count_tests(test_dir)
    url_valid, url_status = verify_url(source_repo)

    # Calculate deltas
    loc_delta = actual_loc - reported_loc
    loc_pct = (loc_delta / reported_loc * 100) if reported_loc else 0
    tests_delta = actual_tests - reported_tests

    return {
        "benchmark": benchmark_dir.name,
        "language": source_language,
        "reported_loc": reported_loc,
        "actual_loc": actual_loc,
        "loc_delta": loc_delta,
        "loc_pct": loc_pct,
        "reported_tests": reported_tests,
        "actual_tests": actual_tests,
        "tests_delta": tests_delta,
        "source_repo": source_repo,
        "url_valid": url_valid,
        "url_status": url_status,
        "license": license_info,
    }


def print_markdown_table(results: list[dict]):
    """Print results as a markdown table."""
    print("\n## LOC Verification Results\n")
    print("| Benchmark | Lang | Reported LOC | Actual LOC | Delta | Change |")
    print("|-----------|------|--------------|------------|-------|--------|")
    for r in results:
        change = f"{r['loc_pct']:+.1f}%" if r['reported_loc'] else "N/A"
        delta_str = f"{r['loc_delta']:+,}" if r['loc_delta'] else "0"
        print(f"| {r['benchmark']} | {r['language']} | {r['reported_loc']:,} | {r['actual_loc']:,} | {delta_str} | {change} |")

    print("\n## Test Count Verification\n")
    print("| Benchmark | Reported Tests | Actual Tests | Delta |")
    print("|-----------|----------------|--------------|-------|")
    for r in results:
        delta_str = f"{r['tests_delta']:+d}" if r['tests_delta'] else "0"
        print(f"| {r['benchmark']} | {r['reported_tests']} | {r['actual_tests']} | {delta_str} |")

    print("\n## Repository URL Verification\n")
    print("| Benchmark | URL | Status |")
    print("|-----------|-----|--------|")
    for r in results:
        status_icon = "✓" if r['url_valid'] else "✗"
        url_short = r['source_repo'][:50] + "..." if len(r['source_repo']) > 50 else r['source_repo']
        print(f"| {r['benchmark']} | {url_short} | {status_icon} {r['url_status']} |")


def print_summary(results: list[dict]):
    """Print summary of discrepancies."""
    print("\n## Summary\n")

    loc_issues = [r for r in results if abs(r['loc_pct']) > 5]
    test_issues = [r for r in results if r['tests_delta'] != 0]
    url_issues = [r for r in results if not r['url_valid']]

    print(f"- **LOC discrepancies (>5% change):** {len(loc_issues)}")
    for r in loc_issues:
        print(f"  - {r['benchmark']}: {r['reported_loc']:,} → {r['actual_loc']:,} ({r['loc_pct']:+.1f}%)")

    print(f"\n- **Test count discrepancies:** {len(test_issues)}")
    for r in test_issues:
        print(f"  - {r['benchmark']}: {r['reported_tests']} → {r['actual_tests']} ({r['tests_delta']:+d})")

    print(f"\n- **URL issues:** {len(url_issues)}")
    for r in url_issues:
        print(f"  - {r['benchmark']}: {r['url_status']}")

    if not loc_issues and not test_issues and not url_issues:
        print("\nAll statistics verified successfully!")


def main():
    import argparse
    parser = argparse.ArgumentParser(description='Verify benchmark statistics')
    parser.add_argument('--benchmark', '-b', help='Specific benchmark to verify')
    parser.add_argument('--json', action='store_true', help='Output as JSON')
    args = parser.parse_args()

    script_dir = Path(__file__).parent
    dataset_dir = script_dir.parent / "dataset"

    if args.benchmark:
        benchmark_dirs = [dataset_dir / args.benchmark]
    else:
        # Find all benchmark directories with metadata.yml
        benchmark_dirs = sorted([
            d for d in dataset_dir.iterdir()
            if d.is_dir() and (d / "metadata.yml").exists()
        ])

    results = []
    for benchmark_dir in benchmark_dirs:
        if not benchmark_dir.exists():
            print(f"Warning: {benchmark_dir.name} not found, skipping")
            continue

        print(f"Verifying {benchmark_dir.name}...", end=" ", flush=True)
        result = verify_benchmark(benchmark_dir)
        results.append(result)
        print("done")

    if args.json:
        print(json.dumps(results, indent=2))
    else:
        print_markdown_table(results)
        print_summary(results)


if __name__ == "__main__":
    main()
