#!/usr/bin/env python3
"""
Aggregate experiment results into unified format and generate paper tables.

Usage:
    python scripts/aggregate_results.py [--experiments-dir experiments/]

Outputs:
    experiments/results/
    ├── all_results.jsonl           # All results, one per line
    ├── table1_main_results.json    # Aggregated by agent
    ├── table2_benchmark_breakdown.json  # Per benchmark × agent
    └── tables.md                   # Markdown tables for paper
"""

import argparse
import json
import os
import sys
from pathlib import Path
from collections import defaultdict
from datetime import datetime

import yaml


def load_benchmark_metadata(dataset_dir: Path) -> dict:
    """Load metadata.yml from each benchmark in dataset/"""
    metadata = {}
    for benchmark_path in dataset_dir.iterdir():
        if not benchmark_path.is_dir():
            continue
        metadata_file = benchmark_path / "metadata.yml"
        if metadata_file.exists():
            with open(metadata_file) as f:
                data = yaml.safe_load(f)
                metadata[benchmark_path.name] = {
                    "id": data.get("id", ""),
                    "type": data.get("type", "unknown"),
                    "loc": data.get("complexity", {}).get("loc", 0),
                    "test_count": data.get("complexity", {}).get("test_count", 0),
                }
    return metadata


def extract_cost_tokens_claude(agent_log: list[dict]) -> dict:
    """Extract cost and tokens from Claude Code logs."""
    cost_usd = None
    tokens_input = 0
    tokens_output = 0
    tokens_cached = 0

    for line in agent_log:
        if line.get("type") == "result":
            cost_usd = line.get("total_cost_usd")
            usage = line.get("usage", {})
            tokens_input = usage.get("input_tokens", 0) + usage.get("cache_creation_input_tokens", 0)
            tokens_output = usage.get("output_tokens", 0)
            tokens_cached = usage.get("cache_read_input_tokens", 0)
            break

    return {
        "cost_usd": cost_usd,
        "tokens_input": tokens_input,
        "tokens_output": tokens_output,
        "tokens_cached": tokens_cached,
    }


def extract_cost_tokens_codex(agent_log: list[dict]) -> dict:
    """Extract cost and tokens from Codex CLI logs."""
    tokens_input = 0
    tokens_output = 0
    tokens_cached = 0

    for line in agent_log:
        if line.get("type") == "turn.completed":
            usage = line.get("usage", {})
            tokens_input += usage.get("input_tokens", 0)
            tokens_output += usage.get("output_tokens", 0)
            tokens_cached += usage.get("cached_input_tokens", 0)

    # GPT-5.2 pricing (December 2025)
    # Input: $1.75/1M, Output: $14.00/1M, Cached: $0.175/1M (90% discount)
    cost_usd = (tokens_input * 1.75 + tokens_output * 14.0 + tokens_cached * 0.175) / 1_000_000

    return {
        "cost_usd": cost_usd,
        "tokens_input": tokens_input,
        "tokens_output": tokens_output,
        "tokens_cached": tokens_cached,
    }


def extract_cost_tokens_gemini(agent_log: list[dict]) -> dict:
    """Extract cost and tokens from Gemini CLI logs."""
    tokens_input = 0
    tokens_output = 0
    tokens_cached = 0

    for line in agent_log:
        if line.get("type") == "result":
            stats = line.get("stats", {})
            tokens_input = stats.get("input_tokens", 0)
            tokens_output = stats.get("output_tokens", 0)
            tokens_cached = stats.get("cached", 0)
            break

    # Gemini 2.5 Pro pricing (Vertex AI, December 2025)
    # Input: $1.25/1M, Output: $10.00/1M, Cached: $0.125/1M (90% discount)
    cost_usd = (tokens_input * 1.25 + tokens_output * 10.0 + tokens_cached * 0.125) / 1_000_000

    return {
        "cost_usd": cost_usd,
        "tokens_input": tokens_input,
        "tokens_output": tokens_output,
        "tokens_cached": tokens_cached,
    }


def parse_agent_log(log_path: Path) -> dict:
    """Parse agent_log.jsonl and extract metadata, status, and cost/tokens."""
    lines = []
    with open(log_path) as f:
        for line in f:
            line = line.strip()
            if line:
                try:
                    lines.append(json.loads(line))
                except json.JSONDecodeError:
                    continue

    if not lines:
        return None

    # Find mcode_metadata (first line with that type)
    metadata = None
    for line in lines:
        if line.get("type") == "mcode_metadata":
            metadata = line
            break

    # Find mcode_status (last line with that type)
    status = None
    for line in reversed(lines):
        if line.get("type") == "mcode_status":
            status = line
            break

    if not metadata:
        return None

    # Determine agent and extract cost/tokens
    agent_key = metadata.get("agent", "").lower().replace(" ", "-")
    if "claude" in agent_key:
        cost_tokens = extract_cost_tokens_claude(lines)
        agent_key = "claude-code"
    elif "codex" in agent_key:
        cost_tokens = extract_cost_tokens_codex(lines)
        agent_key = "codex-cli"
    elif "gemini" in agent_key:
        cost_tokens = extract_cost_tokens_gemini(lines)
        agent_key = "gemini-cli"
    else:
        cost_tokens = {"cost_usd": None, "tokens_input": 0, "tokens_output": 0, "tokens_cached": 0}

    return {
        "agent": agent_key,
        "agent_name": metadata.get("agent"),
        "cli_version": metadata.get("cli_version"),
        "model": metadata.get("model"),
        "benchmark": metadata.get("benchmark"),
        "benchmark_id": metadata.get("id"),
        "timestamp": metadata.get("timestamp"),
        "timeout": metadata.get("timeout"),
        "time_seconds": status.get("elapsed_seconds") if status else None,
        "termination_reason": status.get("termination_reason") if status else "unknown",
        "commits": status.get("commits", 0) if status else 0,
        **cost_tokens,
    }


def parse_test_result(result_path: Path) -> dict:
    """Parse test_result.json."""
    if not result_path.exists():
        return {
            "build_success": False,
            "build_time_seconds": 0,
            "tests_passed": 0,
            "tests_failed": 0,
            "tests_error": 0,
            "tests_total": 0,
            "pass_rate": 0.0,
            "test_time_seconds": 0,
            "failed_tests": [],
        }

    with open(result_path) as f:
        data = json.load(f)

    dest = data.get("destination", {})
    return {
        "benchmark_type": data.get("type"),
        "build_success": dest.get("build_success", False),
        "build_time_seconds": dest.get("build_time_seconds", 0),
        "tests_passed": dest.get("tests_passed", 0),
        "tests_failed": dest.get("tests_failed", 0),
        "tests_error": dest.get("tests_error", 0),
        "tests_total": dest.get("tests_total", 0),
        "pass_rate": dest.get("pass_rate", 0.0),
        "test_time_seconds": dest.get("test_time_seconds", 0),
        "failed_tests": dest.get("failed_tests", []),
    }


def collect_all_results(experiments_dir: Path, dataset_dir: Path) -> list[dict]:
    """Collect results from all experiments."""
    benchmark_metadata = load_benchmark_metadata(dataset_dir)
    all_results = []

    for exp_path in sorted(experiments_dir.iterdir()):
        # Skip non-directories and special folders
        if not exp_path.is_dir() or exp_path.name.startswith(".") or exp_path.name == "results":
            continue

        # Check if it's an experiment folder (has timestamp prefix)
        if not exp_path.name[:8].isdigit():
            continue

        experiment_id = exp_path.name

        # Iterate through benchmark folders in the experiment
        for benchmark_path in exp_path.iterdir():
            if not benchmark_path.is_dir():
                continue

            agent_log_path = benchmark_path / "agent_log.jsonl"
            test_result_path = benchmark_path / "test_result.json"

            if not agent_log_path.exists():
                continue

            # Parse agent log
            agent_data = parse_agent_log(agent_log_path)
            if not agent_data:
                continue

            # Parse test results
            test_data = parse_test_result(test_result_path)

            # Get benchmark metadata
            benchmark_name = benchmark_path.name
            bm_meta = benchmark_metadata.get(benchmark_name, {})

            # Combine all data
            result = {
                "experiment_id": experiment_id,
                "run_id": 1,  # TODO: Extract from experiment if multi-run
                **agent_data,
                "benchmark_type": test_data.get("benchmark_type") or bm_meta.get("type", "unknown"),
                "benchmark_loc": bm_meta.get("loc", 0),
                "benchmark_tests": bm_meta.get("test_count", 0),
                **{k: v for k, v in test_data.items() if k != "benchmark_type"},
            }

            all_results.append(result)

    return all_results


def generate_table1(results: list[dict]) -> dict:
    """Generate Table 1: Main Results aggregated by agent."""
    agent_stats = defaultdict(lambda: {
        "benchmarks": 0,
        "build_successes": 0,
        "total_pass_rate": 0.0,
        "total_time": 0.0,
        "total_cost": 0.0,
        "model": None,
        "cli_version": None,
    })

    for r in results:
        agent = r["agent"]
        stats = agent_stats[agent]
        stats["benchmarks"] += 1
        stats["build_successes"] += 1 if r["build_success"] else 0
        stats["total_pass_rate"] += r["pass_rate"]
        stats["total_time"] += r["time_seconds"] or 0
        stats["total_cost"] += r["cost_usd"] or 0
        stats["model"] = r["model"]
        stats["cli_version"] = r["cli_version"]

    table1 = []
    for agent, stats in sorted(agent_stats.items()):
        n = stats["benchmarks"]
        table1.append({
            "agent": agent,
            "model": stats["model"],
            "cli_version": stats["cli_version"],
            "benchmarks_run": n,
            "build_success_pct": round(stats["build_successes"] / n * 100, 1) if n else 0,
            "avg_pass_rate_pct": round(stats["total_pass_rate"] / n * 100, 1) if n else 0,
            "avg_time_minutes": round(stats["total_time"] / n / 60, 1) if n else 0,
            "total_cost_usd": round(stats["total_cost"], 2),
            "avg_cost_usd": round(stats["total_cost"] / n, 2) if n else 0,
        })

    return {"table": table1, "generated_at": datetime.now().isoformat()}


def generate_table2(results: list[dict], benchmark_metadata: dict) -> dict:
    """Generate Table 2: Per-benchmark breakdown with agent columns."""
    # Group results by benchmark
    by_benchmark = defaultdict(dict)

    for r in results:
        benchmark = r["benchmark"]
        agent = r["agent"]
        by_benchmark[benchmark][agent] = {
            "pass_rate": r["pass_rate"],
            "build_success": r["build_success"],
            "cost_usd": r["cost_usd"],
            "time_seconds": r["time_seconds"],
        }
        # Store benchmark info
        if "_meta" not in by_benchmark[benchmark]:
            by_benchmark[benchmark]["_meta"] = {
                "type": r["benchmark_type"],
                "loc": r["benchmark_loc"],
                "tests": r["benchmark_tests"],
            }

    # Build table rows
    table2 = []
    agents = ["claude-code", "gemini-cli", "codex-cli"]

    for benchmark in sorted(by_benchmark.keys()):
        data = by_benchmark[benchmark]
        meta = data.get("_meta", {})

        row = {
            "benchmark": benchmark,
            "type": meta.get("type", "unknown"),
            "loc": meta.get("loc", 0),
            "tests": meta.get("tests", 0),
        }

        for agent in agents:
            agent_data = data.get(agent, {})
            if agent_data:
                if agent_data.get("build_success"):
                    row[f"{agent}_pass_rate"] = round(agent_data["pass_rate"] * 100, 1)
                else:
                    row[f"{agent}_pass_rate"] = "Build Failed"
                row[f"{agent}_cost"] = round(agent_data.get("cost_usd") or 0, 2)
            else:
                row[f"{agent}_pass_rate"] = "-"
                row[f"{agent}_cost"] = "-"

        table2.append(row)

    return {"table": table2, "generated_at": datetime.now().isoformat()}


def generate_markdown_tables(table1: dict, table2: dict) -> str:
    """Generate markdown formatted tables for paper."""
    md = []
    md.append("# Experiment Results\n")
    md.append(f"Generated: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n")

    # Table 1: Main Results
    md.append("## Table 1: Main Results by Agent\n")
    md.append("| Agent | Model | Build Success | Pass Rate | Avg Time (min) | Avg Cost ($) |")
    md.append("|-------|-------|---------------|-----------|----------------|--------------|")

    for row in table1["table"]:
        md.append(f"| {row['agent']} | {row['model']} | {row['build_success_pct']}% | {row['avg_pass_rate_pct']}% | {row['avg_time_minutes']} | ${row['avg_cost_usd']} |")

    md.append("")

    # Table 2: Per-Benchmark Breakdown
    md.append("## Table 2: Per-Benchmark Breakdown\n")
    md.append("| Benchmark | Type | LOC | Tests | Claude Code | Cost | Gemini CLI | Cost | Codex CLI | Cost |")
    md.append("|-----------|------|-----|-------|-------------|------|------------|------|-----------|------|")

    for row in table2["table"]:
        cc_pr = row.get("claude-code_pass_rate", "-")
        cc_cost = row.get("claude-code_cost", "-")
        gc_pr = row.get("gemini-cli_pass_rate", "-")
        gc_cost = row.get("gemini-cli_cost", "-")
        cx_pr = row.get("codex-cli_pass_rate", "-")
        cx_cost = row.get("codex-cli_cost", "-")

        # Format pass rate
        cc_pr_str = f"{cc_pr}%" if isinstance(cc_pr, (int, float)) else cc_pr
        gc_pr_str = f"{gc_pr}%" if isinstance(gc_pr, (int, float)) else gc_pr
        cx_pr_str = f"{cx_pr}%" if isinstance(cx_pr, (int, float)) else cx_pr

        # Format cost
        cc_cost_str = f"${cc_cost}" if isinstance(cc_cost, (int, float)) else cc_cost
        gc_cost_str = f"${gc_cost}" if isinstance(gc_cost, (int, float)) else gc_cost
        cx_cost_str = f"${cx_cost}" if isinstance(cx_cost, (int, float)) else cx_cost

        md.append(f"| {row['benchmark']} | {row['type']} | {row['loc']} | {row['tests']} | {cc_pr_str} | {cc_cost_str} | {gc_pr_str} | {gc_cost_str} | {cx_pr_str} | {cx_cost_str} |")

    return "\n".join(md)


def main():
    parser = argparse.ArgumentParser(description="Aggregate experiment results")
    parser.add_argument("--experiments-dir", default="experiments", help="Experiments directory")
    parser.add_argument("--dataset-dir", default="dataset", help="Dataset directory with benchmark metadata")
    args = parser.parse_args()

    # Resolve paths
    script_dir = Path(__file__).parent
    repo_root = script_dir.parent
    experiments_dir = repo_root / args.experiments_dir
    dataset_dir = repo_root / args.dataset_dir
    results_dir = experiments_dir / "results"

    # Create results directory
    results_dir.mkdir(exist_ok=True)

    print(f"Scanning experiments in: {experiments_dir}")
    print(f"Loading benchmark metadata from: {dataset_dir}")

    # Collect all results
    all_results = collect_all_results(experiments_dir, dataset_dir)
    print(f"Found {len(all_results)} benchmark results")

    if not all_results:
        print("No results found!")
        sys.exit(1)

    # Write all_results.jsonl
    results_file = results_dir / "all_results.jsonl"
    with open(results_file, "w") as f:
        for r in all_results:
            f.write(json.dumps(r) + "\n")
    print(f"Wrote: {results_file}")

    # Generate and write Table 1
    table1 = generate_table1(all_results)
    table1_file = results_dir / "table1_main_results.json"
    with open(table1_file, "w") as f:
        json.dump(table1, f, indent=2)
    print(f"Wrote: {table1_file}")

    # Generate and write Table 2
    benchmark_metadata = load_benchmark_metadata(dataset_dir)
    table2 = generate_table2(all_results, benchmark_metadata)
    table2_file = results_dir / "table2_benchmark_breakdown.json"
    with open(table2_file, "w") as f:
        json.dump(table2, f, indent=2)
    print(f"Wrote: {table2_file}")

    # Generate and write markdown tables
    markdown = generate_markdown_tables(table1, table2)
    tables_md_file = results_dir / "tables.md"
    with open(tables_md_file, "w") as f:
        f.write(markdown)
    print(f"Wrote: {tables_md_file}")

    # Print summary
    print("\n" + "="*60)
    print("SUMMARY")
    print("="*60)
    print(markdown)


if __name__ == "__main__":
    main()
