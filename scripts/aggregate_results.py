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
from statistics import mean, stdev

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
    agent_name = metadata.get("agent", "")
    agent_key = agent_name.lower().replace(" ", "-")

    # Handle OpenCode agents (must check before generic claude/openai checks)
    if "opencode" in agent_key:
        if "claude" in agent_key:
            cost_tokens = extract_cost_tokens_claude(lines)
            agent_key = "opencode-claude"
        elif "openai" in agent_key:
            cost_tokens = extract_cost_tokens_codex(lines)  # Uses same API as Codex
            agent_key = "opencode-openai"
        else:
            cost_tokens = {"cost_usd": None, "tokens_input": 0, "tokens_output": 0, "tokens_cached": 0}
    elif "claude" in agent_key:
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


def collect_all_results(experiments_dir: Path, dataset_dir: Path, filter_pattern: str = None) -> list[dict]:
    """Collect results from all experiments.

    Args:
        experiments_dir: Path to experiments directory
        dataset_dir: Path to dataset directory with benchmark metadata
        filter_pattern: Optional string to filter experiment folders (e.g., "v3" to match "test-v3-claude")
    """
    benchmark_metadata = load_benchmark_metadata(dataset_dir)
    all_results = []

    for exp_path in sorted(experiments_dir.iterdir()):
        # Skip non-directories and special folders
        if not exp_path.is_dir() or exp_path.name.startswith(".") or exp_path.name == "results":
            continue

        # Check if it's an experiment folder (has timestamp prefix)
        if not exp_path.name[:8].isdigit():
            continue

        # Apply filter if specified (supports comma-separated patterns with OR logic)
        if filter_pattern:
            patterns = [p.strip() for p in filter_pattern.split(",")]
            if not any(p in exp_path.name for p in patterns):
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


def generate_table1(results: list[dict], agents_to_include: list[str] = None) -> dict:
    """Generate Table 1: Main Results aggregated by agent with mean ± std across runs.

    Args:
        results: List of result dicts
        agents_to_include: Optional list of agents to include (e.g., ["claude-code", "codex-cli"])
    """
    # Group results by agent -> experiment_id -> list of benchmark results
    agent_run_results = defaultdict(lambda: defaultdict(list))

    for r in results:
        agent = r["agent"]
        if agents_to_include and agent not in agents_to_include:
            continue
        exp_id = r["experiment_id"]
        agent_run_results[agent][exp_id].append(r)

    def fmt_mean_std(values: list, multiplier: float = 1, decimals: int = 1) -> str:
        """Format as 'mean ± std' or just 'mean' if only one value."""
        if not values:
            return "0"
        scaled = [v * multiplier for v in values]
        m = mean(scaled)
        if len(scaled) > 1:
            s = stdev(scaled)
            return f"{m:.{decimals}f} ± {s:.{decimals}f}"
        return f"{m:.{decimals}f}"

    table1 = []
    for agent in sorted(agent_run_results.keys()):
        run_results = agent_run_results[agent]

        # Calculate per-run averages (average across benchmarks for each run)
        run_pass_rates = []
        run_times = []
        run_costs = []
        run_build_successes = []
        model = None
        cli_version = None
        total_benchmarks = 0

        for exp_id, benchmarks in run_results.items():
            # Average across benchmarks for this run
            pass_rates = [r["pass_rate"] for r in benchmarks]
            times = [r["time_seconds"] or 0 for r in benchmarks]
            costs = [r["cost_usd"] or 0 for r in benchmarks]
            build_success = sum(1 for r in benchmarks if r["build_success"]) / len(benchmarks)

            run_pass_rates.append(mean(pass_rates))
            run_times.append(mean(times))
            run_costs.extend(costs)  # Collect all benchmark costs
            run_build_successes.append(build_success)
            model = benchmarks[0]["model"]
            cli_version = benchmarks[0]["cli_version"]
            total_benchmarks = len(benchmarks)

        n_runs = len(run_results)

        table1.append({
            "agent": agent,
            "model": model,
            "cli_version": cli_version,
            "benchmarks_run": total_benchmarks,
            "n_runs": n_runs,
            "build_success_pct": round(mean(run_build_successes) * 100, 1) if run_build_successes else 0,
            "avg_pass_rate_pct": fmt_mean_std(run_pass_rates, 100),
            "avg_time_minutes": round(mean(run_times) / 60, 1),  # No std, just mean
            "total_cost_usd": round(sum(run_costs), 2),
            "avg_cost_usd": round(mean(run_costs), 2),  # Avg cost per benchmark, no std
        })

    return {"table": table1, "generated_at": datetime.now().isoformat()}


def generate_table2(results: list[dict], benchmark_metadata: dict, agents_to_include: list[str] = None) -> dict:
    """Generate Table 2: Per-benchmark breakdown with agent columns and mean ± std.

    Args:
        results: List of result dicts
        benchmark_metadata: Dict of benchmark metadata
        agents_to_include: Optional list of agents to include (e.g., ["claude-code", "codex-cli"])
    """
    # Group results by benchmark -> agent -> list of runs
    by_benchmark = defaultdict(lambda: defaultdict(list))

    for r in results:
        benchmark = r["benchmark"]
        agent = r["agent"]
        if agents_to_include and agent not in agents_to_include:
            continue
        by_benchmark[benchmark][agent].append({
            "pass_rate": r["pass_rate"],
            "build_success": r["build_success"],
            "cost_usd": r["cost_usd"],
            "time_seconds": r["time_seconds"],
        })
        # Store benchmark info (from first result)
        if "_meta" not in by_benchmark[benchmark]:
            by_benchmark[benchmark]["_meta"] = {
                "type": r["benchmark_type"],
                "loc": r["benchmark_loc"],
                "tests": r["benchmark_tests"],
            }

    # Build table rows
    table2 = []
    agents = agents_to_include or ["claude-code", "codex-cli"]

    def fmt_mean_std(values: list, multiplier: float = 1, decimals: int = 1) -> str:
        """Format as 'mean ± std' or just 'mean' if only one value."""
        if not values:
            return "-"
        scaled = [v * multiplier for v in values]
        m = mean(scaled)
        if len(scaled) > 1:
            s = stdev(scaled)
            return f"{m:.{decimals}f} ± {s:.{decimals}f}"
        return f"{m:.{decimals}f}"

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
            runs = data.get(agent, [])
            if runs:
                # Build failure = 0% pass rate (included in mean)
                pass_rates = [r["pass_rate"] for r in runs]
                row[f"{agent}_pass_rate"] = fmt_mean_std(pass_rates, 100)
                costs = [r["cost_usd"] or 0 for r in runs]
                row[f"{agent}_cost"] = fmt_mean_std(costs, 1, 2)
                times = [r["time_seconds"] or 0 for r in runs]
                row[f"{agent}_time"] = fmt_mean_std(times, 1/60, 1)  # Convert to minutes
            else:
                row[f"{agent}_pass_rate"] = "-"
                row[f"{agent}_cost"] = "-"
                row[f"{agent}_time"] = "-"

        table2.append(row)

    return {"table": table2, "generated_at": datetime.now().isoformat()}


def generate_markdown_tables(table1: dict, table2: dict, agents: list[str] = None) -> str:
    """Generate markdown formatted tables for paper.

    Args:
        table1: Table 1 data (agent summary)
        table2: Table 2 data (per-benchmark breakdown)
        agents: List of agents to include in Table 2
    """
    agents = agents or ["claude-code", "codex-cli"]
    md = []
    md.append("# Experiment Results\n")
    md.append(f"Generated: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n")

    # Table 1: Main Results
    md.append("## Table 1: Main Results by Agent\n")
    md.append("| Agent | Model | N Runs | Build Success (%) | Pass Rate (%) | Avg Time (min) | Avg Cost ($) |")
    md.append("|-------|-------|--------|-------------------|---------------|----------------|--------------|")

    for row in table1["table"]:
        md.append(f"| {row['agent']} | {row['model']} | {row.get('n_runs', 1)} | {row['build_success_pct']} | {row['avg_pass_rate_pct']} | {row['avg_time_minutes']} | {row['avg_cost_usd']} |")

    md.append("")

    # Table 2: Per-Benchmark Breakdown (2 agents only)
    md.append("## Table 2: Per-Benchmark Breakdown\n")

    # Build header based on agents
    header = "| Benchmark | Type | Tests |"
    separator = "|-----------|------|-------|"
    for agent in agents:
        short_name = agent.replace("-code", "").replace("-cli", "").title()
        header += f" {short_name} Pass (%) | {short_name} Time (min) | {short_name} Cost ($) |"
        separator += "--------------|----------------|--------------|"
    md.append(header)
    md.append(separator)

    for row in table2["table"]:
        line = f"| {row['benchmark']} | {row['type']} | {row['tests']} |"
        for agent in agents:
            pr = row.get(f"{agent}_pass_rate", "-")
            time_min = row.get(f"{agent}_time", "-")
            cost = row.get(f"{agent}_cost", "-")

            # Values already formatted with mean ± std, no extra symbols needed
            line += f" {pr} | {time_min} | {cost} |"
        md.append(line)

    return "\n".join(md)


def main():
    parser = argparse.ArgumentParser(description="Aggregate experiment results")
    parser.add_argument("--experiments-dir", default="experiments", help="Experiments directory")
    parser.add_argument("--dataset-dir", default="dataset", help="Dataset directory with benchmark metadata")
    parser.add_argument("--filter", default=None, help="Filter experiments by folder name (e.g., 'v3' to match 'test-v3-claude')")
    parser.add_argument("--agents", default="claude-code,codex-cli", help="Comma-separated list of agents to include")
    args = parser.parse_args()

    # Parse agents
    agents_to_include = [a.strip() for a in args.agents.split(",")]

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
    if args.filter:
        print(f"Filtering experiments containing: '{args.filter}'")
    print(f"Including agents: {agents_to_include}")

    # Collect all results
    all_results = collect_all_results(experiments_dir, dataset_dir, filter_pattern=args.filter)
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
    table1 = generate_table1(all_results, agents_to_include=agents_to_include)
    table1_file = results_dir / "table1_main_results.json"
    with open(table1_file, "w") as f:
        json.dump(table1, f, indent=2)
    print(f"Wrote: {table1_file}")

    # Generate and write Table 2
    benchmark_metadata = load_benchmark_metadata(dataset_dir)
    table2 = generate_table2(all_results, benchmark_metadata, agents_to_include=agents_to_include)
    table2_file = results_dir / "table2_benchmark_breakdown.json"
    with open(table2_file, "w") as f:
        json.dump(table2, f, indent=2)
    print(f"Wrote: {table2_file}")

    # Generate and write markdown tables
    markdown = generate_markdown_tables(table1, table2, agents=agents_to_include)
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
