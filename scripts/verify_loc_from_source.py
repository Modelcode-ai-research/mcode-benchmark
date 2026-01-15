#!/usr/bin/env python3
"""
Verify LOC by cloning fresh copies of source repositories.

This script:
1. Clones each benchmark's source repository to a temp directory
2. Calculates LOC using cloc (all code files, excluding build artifacts)
3. Compares with current metadata.yml values

Usage:
    python scripts/verify_loc_from_source.py [--benchmark NAME]
"""

import argparse
import json
import subprocess
import tempfile
import shutil
from pathlib import Path

import yaml


# Build artifacts to exclude
EXCLUDE_DIRS = ["node_modules", "target", "build", "dist", "vendor", ".git", "__pycache__", "venv", ".venv"]


def get_benchmarks(dataset_dir: Path, benchmark_filter: str = None) -> list[dict]:
    """Load benchmark metadata from dataset directory."""
    benchmarks = []

    for benchmark_path in sorted(dataset_dir.iterdir()):
        if not benchmark_path.is_dir():
            continue

        metadata_file = benchmark_path / "metadata.yml"
        if not metadata_file.exists():
            continue

        if benchmark_filter and benchmark_path.name != benchmark_filter:
            continue

        with open(metadata_file) as f:
            data = yaml.safe_load(f)

        source_repo = data.get("provenance", {}).get("source_repo", "")
        if not source_repo:
            print(f"Warning: {benchmark_path.name} has no source_repo")
            continue

        benchmarks.append({
            "name": benchmark_path.name,
            "source_repo": source_repo.strip('"'),
            "source_language": data.get("source_language", ""),
            "current_loc": data.get("complexity", {}).get("loc", 0),
        })

    return benchmarks


def clone_repo(repo_url: str, dest_dir: Path) -> bool:
    """Clone a repository to the destination directory."""
    try:
        # Use shallow clone for speed
        result = subprocess.run(
            ["git", "clone", "--depth", "1", repo_url, str(dest_dir)],
            capture_output=True,
            text=True,
            timeout=300
        )
        return result.returncode == 0
    except subprocess.TimeoutExpired:
        print(f"  Timeout cloning {repo_url}")
        return False
    except Exception as e:
        print(f"  Error cloning: {e}")
        return False


def count_loc(repo_dir: Path) -> int:
    """Count lines of code using cloc."""
    exclude_arg = ",".join(EXCLUDE_DIRS)

    try:
        result = subprocess.run(
            ["cloc", "--json", f"--exclude-dir={exclude_arg}", str(repo_dir)],
            capture_output=True,
            text=True,
            timeout=120
        )

        if result.returncode != 0:
            print(f"  cloc error: {result.stderr}")
            return 0

        data = json.loads(result.stdout)

        # Sum all code lines across all languages
        total_code = 0
        for lang, stats in data.items():
            if lang in ("header", "SUM"):
                continue
            if isinstance(stats, dict) and "code" in stats:
                total_code += stats["code"]

        return total_code
    except Exception as e:
        print(f"  Error counting LOC: {e}")
        return 0


def main():
    parser = argparse.ArgumentParser(description="Verify LOC from fresh source repos")
    parser.add_argument("--benchmark", help="Only verify specific benchmark")
    parser.add_argument("--keep-temp", action="store_true", help="Keep temp directory after running")
    args = parser.parse_args()

    script_dir = Path(__file__).parent
    repo_root = script_dir.parent
    dataset_dir = repo_root / "dataset"

    benchmarks = get_benchmarks(dataset_dir, args.benchmark)

    if not benchmarks:
        print("No benchmarks found!")
        return

    print(f"Verifying {len(benchmarks)} benchmarks by cloning source repos...\n")

    # Create temp directory
    temp_base = Path(tempfile.mkdtemp(prefix="mcode_loc_verify_"))
    print(f"Using temp directory: {temp_base}\n")

    results = []

    try:
        for benchmark in benchmarks:
            name = benchmark["name"]
            repo_url = benchmark["source_repo"]
            current_loc = benchmark["current_loc"]

            print(f"Processing {name}...")
            print(f"  Cloning {repo_url}")

            repo_dir = temp_base / name

            if not clone_repo(repo_url, repo_dir):
                print(f"  FAILED to clone")
                results.append({
                    "name": name,
                    "current_loc": current_loc,
                    "fresh_loc": None,
                    "error": "clone failed"
                })
                continue

            print(f"  Counting LOC...")
            fresh_loc = count_loc(repo_dir)

            delta = fresh_loc - current_loc if fresh_loc else 0
            pct = (delta / current_loc * 100) if current_loc else 0

            results.append({
                "name": name,
                "current_loc": current_loc,
                "fresh_loc": fresh_loc,
                "delta": delta,
                "pct_change": pct
            })

            print(f"  Current: {current_loc:,}, Fresh: {fresh_loc:,}, Delta: {delta:+,} ({pct:+.1f}%)")
            print()

    finally:
        if not args.keep_temp:
            print(f"\nCleaning up temp directory...")
            shutil.rmtree(temp_base, ignore_errors=True)
        else:
            print(f"\nTemp directory kept at: {temp_base}")

    # Print summary table
    print("\n" + "=" * 80)
    print("SUMMARY: LOC Verification from Fresh Source Repos")
    print("=" * 80)
    print()
    print(f"{'Benchmark':<25} {'Current LOC':>12} {'Fresh LOC':>12} {'Delta':>10} {'Change':>10}")
    print("-" * 80)

    for r in results:
        if r.get("error"):
            print(f"{r['name']:<25} {r['current_loc']:>12,} {'ERROR':>12} {'-':>10} {'-':>10}")
        else:
            print(f"{r['name']:<25} {r['current_loc']:>12,} {r['fresh_loc']:>12,} {r['delta']:>+10,} {r['pct_change']:>+9.1f}%")

    print("-" * 80)

    # Check for significant discrepancies
    discrepancies = [r for r in results if r.get("fresh_loc") and abs(r.get("pct_change", 0)) > 5]
    if discrepancies:
        print(f"\nWARNING: {len(discrepancies)} benchmarks have >5% LOC difference!")
        for r in discrepancies:
            print(f"  - {r['name']}: {r['pct_change']:+.1f}%")
    else:
        print("\nAll LOC values within 5% of fresh source repos.")


if __name__ == "__main__":
    main()
