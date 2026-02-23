#!/usr/bin/env python3
"""
Generate metadata.yml for benchmark instances.
Auto-calculates LOC and test_count.

LOC Definition:
- Count all code files that the agent can see and needs to understand
- Exclude only build artifacts: node_modules, target, build, dist, vendor, .git
- Uses cloc tool's "code" count (excludes comments and blank lines)
"""

import os
import re
import json
import yaml
import subprocess
from pathlib import Path


# Directories to exclude from LOC counting (build artifacts only)
EXCLUDE_DIRS = ["node_modules", "target", "build", "dist", "vendor", ".git", "__pycache__"]


def count_loc(src_dir: Path) -> int:
    """
    Count lines of code in source directory using cloc.
    Counts all code files, excluding only build artifacts.
    """
    if not src_dir.exists():
        return 0

    # Build cloc command
    exclude_arg = ",".join(EXCLUDE_DIRS)
    cmd = ["cloc", "--json", f"--exclude-dir={exclude_arg}", str(src_dir)]

    try:
        result = subprocess.run(cmd, capture_output=True, text=True, timeout=60)
        if result.returncode == 0:
            data = json.loads(result.stdout)
            return data.get("SUM", {}).get("code", 0)
    except (subprocess.TimeoutExpired, json.JSONDecodeError, FileNotFoundError):
        pass

    # Fallback: count lines in common source files
    total = 0
    extensions = {'.py', '.java', '.go', '.ts', '.tsx', '.js', '.jsx', '.c', '.h', '.rs', '.rb', '.cpp', '.hpp'}
    for root, _, files in os.walk(src_dir):
        # Skip excluded directories
        if any(skip in root for skip in EXCLUDE_DIRS):
            continue
        for f in files:
            if Path(f).suffix in extensions:
                try:
                    with open(os.path.join(root, f), 'r', errors='ignore') as fp:
                        total += sum(1 for line in fp if line.strip())
                except:
                    pass
    return total


def count_tests(test_dir: Path) -> int:
    """Count test cases in pytest test files."""
    if not test_dir.exists():
        return 0

    count = 0
    for test_file in test_dir.rglob("*.py"):
        try:
            content = test_file.read_text()
            # Count functions starting with test_
            count += len(re.findall(r'^\s*def\s+test_', content, re.MULTILINE))
            # Count async test functions
            count += len(re.findall(r'^\s*async\s+def\s+test_', content, re.MULTILINE))
        except:
            pass
    return count


def load_benchmark_config(benchmark_dir: Path) -> dict:
    """Load benchmark.yml configuration."""
    config_file = benchmark_dir / "benchmark.yml"
    if not config_file.exists():
        return {}
    with open(config_file) as f:
        return yaml.safe_load(f)


def generate_metadata(benchmark_dir: Path, manual_data: dict = None) -> dict:
    """Generate metadata for a benchmark instance."""
    config = load_benchmark_config(benchmark_dir)
    if not config:
        return {}

    benchmark = config.get("benchmark", {})
    source = config.get("source", {})
    destination = config.get("destination", {})

    # Auto-calculate metrics
    src_dir = benchmark_dir / "workspace" / "src"
    test_dir = benchmark_dir / "tests"

    # Count LOC for all code files
    loc = count_loc(src_dir)
    test_count = count_tests(test_dir)

    metadata = {
        "name": benchmark.get("name", benchmark_dir.name),
        "type": benchmark.get("type", "unknown"),
        "source_language": benchmark.get("source_language", source.get("language", "")),
        "target_language": benchmark.get("target_language", destination.get("language", "")),
        "description": benchmark.get("description", ""),

        "complexity": {
            "loc": loc,
            "loc_note": "All code files, excludes build artifacts (node_modules, target, etc.)",
            "test_count": test_count,
        },

        "architecture": {
            "frameworks": {
                "source": [],  # Manual
                "target": [],  # Manual
            },
            "has_database": False,  # Manual
            "has_authentication": False,  # Manual
        },

        "provenance": {
            "source_repo": "",  # Manual
            "source_commit": "",  # Manual - required for reproducibility
            "source_version": "",  # Manual - optional, tag/version if available
            "license": "",  # Manual
        },

        "notes": "",  # Manual
    }

    # Merge manual data if provided
    if manual_data:
        if "frameworks" in manual_data:
            metadata["architecture"]["frameworks"] = manual_data["frameworks"]
        if "has_database" in manual_data:
            metadata["architecture"]["has_database"] = manual_data["has_database"]
        if "has_authentication" in manual_data:
            metadata["architecture"]["has_authentication"] = manual_data["has_authentication"]
        if "source_repo" in manual_data:
            metadata["provenance"]["source_repo"] = manual_data["source_repo"]
        if "source_commit" in manual_data:
            metadata["provenance"]["source_commit"] = manual_data["source_commit"]
        if "source_version" in manual_data:
            metadata["provenance"]["source_version"] = manual_data["source_version"]
        if "license" in manual_data:
            metadata["provenance"]["license"] = manual_data["license"]
        if "notes" in manual_data:
            metadata["notes"] = manual_data["notes"]

    return metadata


def save_metadata(benchmark_dir: Path, metadata: dict):
    """Save metadata to metadata.yml."""
    output_file = benchmark_dir / "metadata.yml"
    with open(output_file, 'w') as f:
        yaml.dump(metadata, f, default_flow_style=False, sort_keys=False, allow_unicode=True)
    print(f"Saved: {output_file}")


def main():
    import argparse
    parser = argparse.ArgumentParser(description='Generate metadata.yml for benchmarks')
    parser.add_argument('--benchmark', '-b', help='Specific benchmark directory to process')
    parser.add_argument('--all', '-a', action='store_true', help='Process all benchmarks in dataset/')
    parser.add_argument('--calc-only', action='store_true', help='Only show calculated metrics, do not save')
    args = parser.parse_args()

    script_dir = Path(__file__).parent
    dataset_dir = script_dir.parent / "dataset"

    if args.benchmark:
        benchmarks = [dataset_dir / args.benchmark]
    elif args.all:
        benchmarks = [d for d in dataset_dir.iterdir() if d.is_dir() and (d / "benchmark.yml").exists()]
    else:
        print("Usage: generate_metadata.py --benchmark <name> | --all")
        return

    for benchmark_dir in sorted(benchmarks):
        print(f"\n{'='*60}")
        print(f"Benchmark: {benchmark_dir.name}")
        print('='*60)

        metadata = generate_metadata(benchmark_dir)
        if not metadata:
            print("  No benchmark.yml found, skipping")
            continue

        print(f"  LOC: {metadata['complexity']['loc']}")
        print(f"  Test count: {metadata['complexity']['test_count']}")

        if not args.calc_only:
            save_metadata(benchmark_dir, metadata)


if __name__ == "__main__":
    main()
