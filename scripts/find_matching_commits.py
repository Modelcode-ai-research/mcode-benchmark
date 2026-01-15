#!/usr/bin/env python3
"""
Find matching commits by comparing cloned repos with workspace/src.

For each benchmark:
1. Clone the source repo
2. Compare file contents with workspace/src
3. If match found, record the commit hash
"""

import argparse
import hashlib
import subprocess
import tempfile
import shutil
from pathlib import Path
from typing import Optional

import yaml

# Files/dirs to ignore when comparing
IGNORE_PATTERNS = {
    ".git", "node_modules", "target", "build", "dist", "vendor",
    "__pycache__", ".DS_Store", "*.pyc", "*.o", "*.a", "*.so",
    "configure", "config.status", "config.log", "aclocal.m4",
    "Makefile", "Makefile.in", ".libs", "*.la", "libtool",
    "autom4te.cache", ".remake-version-h"
}

# Known versions from workspace inspection
KNOWN_VERSIONS = {
    "charcoal-cli": "v0.2.4",
    "httpie-xh": "3.2.4",
    "taskwarrior": "v3.4.2",
    "tokei": "v13.0.0",
    # Others we'll try latest tag
}


def should_ignore(path: Path) -> bool:
    """Check if path should be ignored."""
    name = path.name
    for pattern in IGNORE_PATTERNS:
        if pattern.startswith("*"):
            if name.endswith(pattern[1:]):
                return True
        elif name == pattern:
            return True
    return False


def hash_file(filepath: Path) -> Optional[str]:
    """Get SHA256 hash of file contents."""
    try:
        with open(filepath, "rb") as f:
            return hashlib.sha256(f.read()).hexdigest()
    except (IOError, OSError):
        return None


def get_file_hashes(directory: Path) -> dict[str, str]:
    """Get hashes of all files in directory, excluding ignored patterns."""
    hashes = {}
    for filepath in directory.rglob("*"):
        if filepath.is_file():
            # Check if any parent or the file itself should be ignored
            parts = filepath.relative_to(directory).parts
            if any(should_ignore(Path(p)) for p in parts):
                continue

            rel_path = str(filepath.relative_to(directory))
            file_hash = hash_file(filepath)
            if file_hash:
                hashes[rel_path] = file_hash
    return hashes


def compare_directories(dir1: Path, dir2: Path) -> tuple[float, list[str]]:
    """Compare two directories, return match percentage and differences."""
    hashes1 = get_file_hashes(dir1)
    hashes2 = get_file_hashes(dir2)

    all_files = set(hashes1.keys()) | set(hashes2.keys())
    if not all_files:
        return 0.0, ["No files to compare"]

    matches = 0
    differences = []

    for filepath in sorted(all_files):
        h1 = hashes1.get(filepath)
        h2 = hashes2.get(filepath)

        if h1 == h2 and h1 is not None:
            matches += 1
        elif h1 is None:
            differences.append(f"  Only in cloned: {filepath}")
        elif h2 is None:
            differences.append(f"  Only in workspace: {filepath}")
        else:
            differences.append(f"  Different: {filepath}")

    match_pct = (matches / len(all_files)) * 100 if all_files else 0
    return match_pct, differences


def clone_repo(repo_url: str, dest: Path, ref: Optional[str] = None) -> bool:
    """Clone repo, optionally at specific ref (tag/commit)."""
    try:
        cmd = ["git", "clone", "--depth", "100", repo_url, str(dest)]
        result = subprocess.run(cmd, capture_output=True, text=True, timeout=300)
        if result.returncode != 0:
            print(f"    Clone failed: {result.stderr[:200]}")
            return False

        if ref:
            # Checkout specific ref
            result = subprocess.run(
                ["git", "-C", str(dest), "checkout", ref],
                capture_output=True, text=True, timeout=60
            )
            if result.returncode != 0:
                print(f"    Checkout {ref} failed: {result.stderr[:200]}")
                return False

        return True
    except Exception as e:
        print(f"    Error: {e}")
        return False


def get_commit_hash(repo_dir: Path) -> str:
    """Get current commit hash."""
    result = subprocess.run(
        ["git", "-C", str(repo_dir), "rev-parse", "HEAD"],
        capture_output=True, text=True
    )
    return result.stdout.strip() if result.returncode == 0 else ""


def get_latest_tag(repo_url: str) -> Optional[str]:
    """Get latest tag from remote repo."""
    try:
        result = subprocess.run(
            ["git", "ls-remote", "--tags", "--sort=-v:refname", repo_url],
            capture_output=True, text=True, timeout=30
        )
        if result.returncode == 0 and result.stdout:
            # Parse first line to get latest tag
            line = result.stdout.split("\n")[0]
            if "refs/tags/" in line:
                tag = line.split("refs/tags/")[-1].replace("^{}", "")
                return tag
    except Exception:
        pass
    return None


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--benchmark", help="Only check specific benchmark")
    parser.add_argument("--keep-temp", action="store_true")
    args = parser.parse_args()

    script_dir = Path(__file__).parent
    repo_root = script_dir.parent
    dataset_dir = repo_root / "dataset"

    # Load benchmark info
    benchmarks = []
    for benchmark_path in sorted(dataset_dir.iterdir()):
        if not benchmark_path.is_dir():
            continue
        if args.benchmark and benchmark_path.name != args.benchmark:
            continue

        metadata_file = benchmark_path / "metadata.yml"
        if not metadata_file.exists():
            continue

        with open(metadata_file) as f:
            data = yaml.safe_load(f)

        source_repo = data.get("provenance", {}).get("source_repo", "").strip('"')
        if not source_repo:
            continue

        benchmarks.append({
            "name": benchmark_path.name,
            "workspace_src": benchmark_path / "workspace" / "src",
            "source_repo": source_repo,
            "known_version": KNOWN_VERSIONS.get(benchmark_path.name),
        })

    temp_base = Path(tempfile.mkdtemp(prefix="mcode_commit_check_"))
    print(f"Using temp directory: {temp_base}\n")

    results = []

    try:
        for bm in benchmarks:
            name = bm["name"]
            workspace_src = bm["workspace_src"]
            repo_url = bm["source_repo"]
            version = bm["known_version"]

            print(f"=== {name} ===")
            print(f"  Repo: {repo_url}")

            if not workspace_src.exists():
                print(f"  ERROR: workspace/src not found")
                continue

            # Determine which version to try
            if not version:
                version = get_latest_tag(repo_url)
                print(f"  Using latest tag: {version}")
            else:
                print(f"  Using known version: {version}")

            # Clone repo
            clone_dir = temp_base / name
            print(f"  Cloning...")

            if not clone_repo(repo_url, clone_dir, version):
                results.append({"name": name, "status": "clone_failed"})
                continue

            commit = get_commit_hash(clone_dir)
            print(f"  Commit: {commit[:12]}")

            # Compare directories
            print(f"  Comparing files...")
            match_pct, diffs = compare_directories(clone_dir, workspace_src)

            print(f"  Match: {match_pct:.1f}%")

            if match_pct >= 95:
                print(f"  ✓ MATCH FOUND")
                results.append({
                    "name": name,
                    "status": "match",
                    "version": version,
                    "commit": commit,
                    "match_pct": match_pct,
                })
            else:
                print(f"  ✗ No match ({len(diffs)} differences)")
                if len(diffs) <= 10:
                    for d in diffs:
                        print(d)
                else:
                    for d in diffs[:5]:
                        print(d)
                    print(f"  ... and {len(diffs) - 5} more differences")
                results.append({
                    "name": name,
                    "status": "no_match",
                    "version": version,
                    "commit": commit,
                    "match_pct": match_pct,
                    "diff_count": len(diffs),
                })

            print()

    finally:
        if not args.keep_temp:
            shutil.rmtree(temp_base, ignore_errors=True)
        else:
            print(f"Temp directory kept: {temp_base}")

    # Summary
    print("\n" + "=" * 70)
    print("SUMMARY")
    print("=" * 70)
    print(f"{'Benchmark':<25} {'Status':<12} {'Version':<15} {'Commit':<12} {'Match %'}")
    print("-" * 70)

    for r in results:
        status = r.get("status", "unknown")
        version = r.get("version", "-")[:14]
        commit = r.get("commit", "-")[:12] if r.get("commit") else "-"
        match_pct = f"{r.get('match_pct', 0):.1f}%" if "match_pct" in r else "-"
        print(f"{r['name']:<25} {status:<12} {version:<15} {commit:<12} {match_pct}")


if __name__ == "__main__":
    main()
