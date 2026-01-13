#!/usr/bin/env python3
"""
Aggregate iteration experiment results (Ralph Wiggum experiments).

Parses test_log.txt files to extract per-iteration pass rates and generates
Table 3 for the paper (N=1 vs N=5 comparison).

Usage:
    python scripts/aggregate_iteration_results.py [--experiment-dir DIR]

Outputs:
    experiments/results/
    ├── iteration_results.json      # Per-iteration data for all benchmarks
    ├── table3_iteration.md         # Markdown table for paper
    ├── table3_iteration.tex        # LaTeX table for paper
    └── iteration_curves.pdf        # Line graph of accuracy curves
"""

import argparse
import json
import re
from pathlib import Path
from datetime import datetime

try:
    import matplotlib.pyplot as plt
    import matplotlib
    matplotlib.use('Agg')  # Non-interactive backend
    HAS_MATPLOTLIB = True
except ImportError:
    HAS_MATPLOTLIB = False


def parse_test_log(test_log_path: Path) -> list[dict]:
    """
    Parse test_log.txt to extract per-iteration results.

    Each iteration produces a pytest summary line like:
    ============ 682 failed, 182 passed, 1 warning, 51 errors in 40.08s ============
    or
    ============================== 6 passed in 0.09s ===============================
    """
    if not test_log_path.exists():
        return []

    content = test_log_path.read_text()

    # Pattern to match pytest summary lines
    # Matches various formats:
    # "6 passed in 0.09s"
    # "682 failed, 182 passed, 1 warning, 51 errors in 40.08s"
    # "75 failed, 5 passed, 9 skipped, 1 warning, 115 errors in 11.21s"
    summary_pattern = re.compile(
        r'={3,}\s*'
        r'(?:(\d+)\s+failed,?\s*)?'
        r'(?:(\d+)\s+passed)?'
        r'(?:,?\s*(\d+)\s+skipped)?'
        r'(?:,?\s*\d+\s+warnings?)?'
        r'(?:,?\s*(\d+)\s+errors?)?'
        r'\s+in\s+[\d.]+s\s*'
        r'={3,}'
    )

    iteration_results = []
    iteration = 0

    for match in summary_pattern.finditer(content):
        iteration += 1
        failed = int(match.group(1)) if match.group(1) else 0
        passed = int(match.group(2)) if match.group(2) else 0
        skipped = int(match.group(3)) if match.group(3) else 0
        errors = int(match.group(4)) if match.group(4) else 0

        # Total excludes skipped tests (consistent with benchmark methodology)
        total = passed + failed + errors
        pass_rate = passed / total if total > 0 else 0.0

        iteration_results.append({
            "iteration": iteration,
            "tests_passed": passed,
            "tests_failed": failed,
            "tests_skipped": skipped,
            "tests_error": errors,
            "tests_total": total,
            "pass_rate": round(pass_rate, 4),
        })

    return iteration_results


def collect_iteration_results(experiment_dir: Path) -> dict:
    """
    Collect iteration results from all benchmarks in an experiment.
    """
    results = {
        "experiment": experiment_dir.name,
        "timestamp": datetime.now().isoformat(),
        "benchmarks": {}
    }

    for benchmark_dir in sorted(experiment_dir.iterdir()):
        if not benchmark_dir.is_dir():
            continue

        test_log = benchmark_dir / "test_log.txt"
        if not test_log.exists():
            continue

        iteration_results = parse_test_log(test_log)
        if iteration_results:
            results["benchmarks"][benchmark_dir.name] = {
                "iterations": len(iteration_results),
                "iteration_results": iteration_results,
                "n1_pass_rate": iteration_results[0]["pass_rate"] if iteration_results else 0,
                "final_pass_rate": iteration_results[-1]["pass_rate"] if iteration_results else 0,
            }

    return results


def generate_full_iteration_table(results: dict) -> str:
    """
    Generate markdown table showing all iterations.
    """
    lines = []
    lines.append("# Per-Iteration Pass Rates")
    lines.append("")
    lines.append(f"Generated: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    lines.append("")
    lines.append("| Benchmark | Iter 1 | Iter 2 | Iter 3 | Iter 4 | Iter 5 |")
    lines.append("|-----------|--------|--------|--------|--------|--------|")

    for benchmark in sorted(results["benchmarks"].keys()):
        data = results["benchmarks"][benchmark]
        iter_results = data["iteration_results"]

        # Pad to 5 iterations if needed
        rates = []
        for i in range(5):
            if i < len(iter_results):
                rates.append(f"{iter_results[i]['pass_rate'] * 100:.1f}")
            else:
                rates.append("-")

        lines.append(f"| {benchmark} | {rates[0]} | {rates[1]} | {rates[2]} | {rates[3]} | {rates[4]} |")

    return "\n".join(lines)


def generate_table3_markdown(results: dict) -> str:
    """
    Generate Table 3 markdown: N=1 vs N=5 comparison.
    """
    lines = []
    lines.append("# Table 3: Iterative Improvement Results")
    lines.append("")
    lines.append(f"Generated: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    lines.append("")
    lines.append("| Benchmark | N=1 (%) | N=5 (%) | Δ (pp) |")
    lines.append("|-----------|---------|---------|--------|")

    total_n1 = 0
    total_n5 = 0
    count = 0

    for benchmark in sorted(results["benchmarks"].keys()):
        data = results["benchmarks"][benchmark]
        n1 = data["n1_pass_rate"] * 100
        n5 = data["final_pass_rate"] * 100
        delta = n5 - n1

        delta_str = f"+{delta:.1f}" if delta >= 0 else f"{delta:.1f}"
        lines.append(f"| {benchmark} | {n1:.1f} | {n5:.1f} | {delta_str} |")

        total_n1 += n1
        total_n5 += n5
        count += 1

    if count > 0:
        avg_n1 = total_n1 / count
        avg_n5 = total_n5 / count
        avg_delta = avg_n5 - avg_n1
        delta_str = f"+{avg_delta:.1f}" if avg_delta >= 0 else f"{avg_delta:.1f}"
        lines.append("|-----------|---------|---------|--------|")
        lines.append(f"| **Average** | **{avg_n1:.1f}** | **{avg_n5:.1f}** | **{delta_str}** |")

    return "\n".join(lines)


def generate_csv_for_plotting(results: dict, output_path: Path):
    """
    Generate CSV file for easy plotting in external tools.
    """
    lines = ["benchmark,iteration,pass_rate"]

    for benchmark in sorted(results["benchmarks"].keys()):
        data = results["benchmarks"][benchmark]
        for r in data["iteration_results"]:
            lines.append(f"{benchmark},{r['iteration']},{r['pass_rate'] * 100:.1f}")

    with open(output_path, "w") as f:
        f.write("\n".join(lines))


def generate_iteration_graph(results: dict, output_path: Path) -> bool:
    """
    Generate a line graph showing pass rate vs iteration for each benchmark.
    """
    if not HAS_MATPLOTLIB:
        print("Warning: matplotlib not installed, skipping graph generation")
        return False

    plt.figure(figsize=(10, 6))

    # Color palette for benchmarks
    colors = plt.cm.tab10.colors

    # Sort benchmarks by final pass rate for legend ordering
    benchmarks = sorted(
        results["benchmarks"].keys(),
        key=lambda b: results["benchmarks"][b]["final_pass_rate"],
        reverse=True
    )

    for i, benchmark in enumerate(benchmarks):
        data = results["benchmarks"][benchmark]
        iterations = [r["iteration"] for r in data["iteration_results"]]
        pass_rates = [r["pass_rate"] * 100 for r in data["iteration_results"]]

        plt.plot(
            iterations,
            pass_rates,
            marker='o',
            label=benchmark,
            color=colors[i % len(colors)],
            linewidth=2,
            markersize=6
        )

    plt.xlabel('Iteration', fontsize=12)
    plt.ylabel('Pass Rate (%)', fontsize=12)
    plt.title('Iterative Improvement: Pass Rate by Iteration', fontsize=14)
    plt.legend(bbox_to_anchor=(1.05, 1), loc='upper left', fontsize=9)
    plt.grid(True, alpha=0.3)
    plt.xlim(0.5, 5.5)
    plt.ylim(0, 105)
    plt.xticks([1, 2, 3, 4, 5])

    plt.tight_layout()
    plt.savefig(output_path, dpi=150, bbox_inches='tight')
    plt.close()

    return True


def generate_latex_table(results: dict) -> str:
    """
    Generate LaTeX table for the paper.
    """
    lines = []
    lines.append(r"\begin{table}[h]")
    lines.append(r"\caption{Iterative improvement results comparing first iteration (N=1) with final iteration (N=5) pass rates using Claude Code. $\Delta$ shows percentage point improvement.}")
    lines.append(r"\label{tab:iteration-results}")
    lines.append(r"\centering")
    lines.append(r"\begin{tabular}{lrrr}")
    lines.append(r"\toprule")
    lines.append(r"\textbf{Benchmark} & \textbf{N=1 (\%)} & \textbf{N=5 (\%)} & \textbf{$\Delta$ (pp)} \\")
    lines.append(r"\midrule")

    total_n1 = 0
    total_n5 = 0
    count = 0

    for benchmark in sorted(results["benchmarks"].keys()):
        data = results["benchmarks"][benchmark]
        n1 = data["n1_pass_rate"] * 100
        n5 = data["final_pass_rate"] * 100
        delta = n5 - n1

        delta_str = f"+{delta:.1f}" if delta >= 0 else f"{delta:.1f}"
        lines.append(f"{benchmark} & {n1:.1f} & {n5:.1f} & {delta_str} \\\\")

        total_n1 += n1
        total_n5 += n5
        count += 1

    if count > 0:
        avg_n1 = total_n1 / count
        avg_n5 = total_n5 / count
        avg_delta = avg_n5 - avg_n1
        delta_str = f"+{avg_delta:.1f}" if avg_delta >= 0 else f"{avg_delta:.1f}"
        lines.append(r"\midrule")
        lines.append(f"\\textbf{{Average}} & \\textbf{{{avg_n1:.1f}}} & \\textbf{{{avg_n5:.1f}}} & \\textbf{{{delta_str}}} \\\\")

    lines.append(r"\bottomrule")
    lines.append(r"\end{tabular}")
    lines.append(r"\end{table}")

    return "\n".join(lines)


def main():
    parser = argparse.ArgumentParser(description="Aggregate iteration experiment results")
    parser.add_argument(
        "--experiment-dir",
        default="experiments/20260111_133202_iteration-n5-all-per-iter",
        help="Path to iteration experiment directory"
    )
    parser.add_argument(
        "--output-dir",
        default="experiments/results",
        help="Output directory for results"
    )
    args = parser.parse_args()

    # Resolve paths
    script_dir = Path(__file__).parent
    repo_root = script_dir.parent
    experiment_dir = repo_root / args.experiment_dir
    output_dir = repo_root / args.output_dir

    print(f"Processing experiment: {experiment_dir}")

    if not experiment_dir.exists():
        print(f"Error: Experiment directory not found: {experiment_dir}")
        return 1

    # Collect results
    results = collect_iteration_results(experiment_dir)
    print(f"Found {len(results['benchmarks'])} benchmarks with iteration data")

    # Create output directory
    output_dir.mkdir(exist_ok=True)

    # Write JSON results
    json_file = output_dir / "iteration_results.json"
    with open(json_file, "w") as f:
        json.dump(results, f, indent=2)
    print(f"Wrote: {json_file}")

    # Write markdown table (N=1 vs N=5 summary)
    markdown = generate_table3_markdown(results)
    md_file = output_dir / "table3_iteration.md"
    with open(md_file, "w") as f:
        f.write(markdown)
    print(f"Wrote: {md_file}")

    # Write full iteration table
    full_table = generate_full_iteration_table(results)
    full_md_file = output_dir / "iteration_per_round.md"
    with open(full_md_file, "w") as f:
        f.write(full_table)
    print(f"Wrote: {full_md_file}")

    # Write LaTeX table
    latex = generate_latex_table(results)
    latex_file = output_dir / "table3_iteration.tex"
    with open(latex_file, "w") as f:
        f.write(latex)
    print(f"Wrote: {latex_file}")

    # Generate CSV for plotting
    csv_file = output_dir / "iteration_curves.csv"
    generate_csv_for_plotting(results, csv_file)
    print(f"Wrote: {csv_file}")

    # Generate graph (if matplotlib available)
    graph_file = output_dir / "iteration_curves.png"
    if generate_iteration_graph(results, graph_file):
        print(f"Wrote: {graph_file}")

    # Print summary
    print("\n" + "=" * 60)
    print("ITERATION RESULTS SUMMARY (N=1 vs N=5)")
    print("=" * 60)
    print(markdown)
    print("\n" + "=" * 60)
    print("PER-ITERATION PASS RATES")
    print("=" * 60)
    print(full_table)

    return 0


if __name__ == "__main__":
    exit(main())
