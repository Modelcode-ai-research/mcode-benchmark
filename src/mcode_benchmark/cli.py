"""
MCode Benchmark CLI.

Command-line interface for the MCode Benchmark framework.
"""

import sys
from pathlib import Path
from typing import Optional

import click

from . import __version__
from .config import init_config


@click.group()
@click.version_option(version=__version__, prog_name="mcode-bench")
@click.option(
    "--root-dir",
    type=click.Path(exists=True, file_okay=False, dir_okay=True, path_type=Path),
    default=None,
    help="Path to mcode-benchmark root directory. Auto-detects from current directory if not specified.",
)
@click.pass_context
def main(ctx: click.Context, root_dir: Optional[Path]) -> None:
    """MCode Benchmark - Software Translation Evaluation Framework.

    Evaluate AI agents' ability to translate software projects from one
    language/framework to another while maintaining functional equivalence.

    Run from the mcode-benchmark repository root, or use --root-dir to specify the path.
    """
    ctx.ensure_object(dict)
    # Initialize configuration with optional root directory
    cfg = init_config(root_dir)
    ctx.obj["config"] = cfg


@main.command()
@click.option(
    "--config",
    "config_path",
    required=True,
    type=click.Path(exists=True, dir_okay=False, path_type=Path),
    help="Path to experiment config YAML file.",
)
@click.pass_context
def experiment(ctx: click.Context, config_path: Path) -> None:
    """Run a complete experiment (agent + tests).

    Reads experiment configuration from a YAML file, runs the specified agent
    on all benchmarks, then runs tests to evaluate the results.

    Example:
        mcode-bench experiment --config experiments/my-experiment.yml
    """
    from .experiment import run_experiment

    exit_code = run_experiment(config_path)
    sys.exit(exit_code)


@main.command()
@click.option(
    "--config",
    "config_path",
    type=click.Path(exists=True, dir_okay=False, path_type=Path),
    default=None,
    help="Path to config.toml file. Uses config.toml in root directory if not specified.",
)
@click.option(
    "--test",
    "test_target",
    type=click.Choice(["src", "dst", "both"]),
    default="src",
    help="Which implementation to test: src (source), dst (destination), or both.",
)
@click.pass_context
def benchmark(ctx: click.Context, config_path: Optional[Path], test_target: str) -> None:
    """Run benchmark tests.

    Runs tests for benchmarks specified in config.toml (or all benchmarks if no config).
    Tests can be run against source implementation, destination implementation, or both.

    Example:
        mcode-bench benchmark --test src
        mcode-bench benchmark --config config.toml --test both
    """
    from .benchmark import run_benchmark_cli

    exit_code = run_benchmark_cli(config_path=config_path, test_target=test_target)
    sys.exit(exit_code)


@main.command()
@click.option(
    "--agent",
    "agent_name",
    type=str,
    default="claude-code",
    help="Agent to use (from agents.yml). Default: claude-code.",
)
@click.option(
    "--config",
    "config_path",
    type=click.Path(exists=True, dir_okay=False, path_type=Path),
    default=None,
    help="Path to config.toml file. Uses config.toml in root directory if not specified.",
)
@click.option(
    "--timeout",
    type=int,
    default=3600,
    help="Timeout per benchmark in seconds. Default: 3600 (1 hour).",
)
@click.pass_context
def agent(ctx: click.Context, agent_name: str, config_path: Optional[Path], timeout: int) -> None:
    """Run AI agent to generate implementations.

    Runs the specified AI agent on benchmarks to generate destination implementations.
    Does not run tests - use 'benchmark' command to test results.

    Example:
        mcode-bench agent --agent claude-code --timeout 1800
        mcode-bench agent --config config.toml --agent gemini-cli
    """
    from .agent import run_agent_cli

    exit_code = run_agent_cli(agent_name=agent_name, config_path=config_path, timeout=timeout)
    sys.exit(exit_code)


@main.command()
@click.option(
    "--config",
    "config_path",
    type=click.Path(exists=True, dir_okay=False, path_type=Path),
    default=None,
    help="Path to config.toml file. Uses config.toml in root directory if not specified.",
)
@click.option(
    "--all",
    "generate_all",
    is_flag=True,
    default=False,
    help="Generate prompts for all benchmarks, ignoring config.toml filter.",
)
@click.option(
    "--benchmark",
    "benchmark_id",
    type=str,
    default=None,
    help="Generate prompt for a specific benchmark ID only.",
)
@click.option(
    "--template-version",
    "template_version",
    type=str,
    default="v1",
    help="Template version to use. Default: v1.",
)
@click.pass_context
def prompts(
    ctx: click.Context,
    config_path: Optional[Path],
    generate_all: bool,
    benchmark_id: Optional[str],
    template_version: str,
) -> None:
    """Generate prompt.md files for benchmarks.

    Generates prompt files from Jinja2 templates for use by AI agents.
    Templates are stored in templates/<version>/ directory.

    Example:
        mcode-bench prompts --all --template-version v2
        mcode-bench prompts --benchmark 001
    """
    from .prompts import run_generate_prompts

    exit_code = run_generate_prompts(
        config_path=config_path,
        generate_all=generate_all,
        benchmark_id=benchmark_id,
        template_version=template_version,
    )
    sys.exit(exit_code)


@main.command()
@click.pass_context
def info(ctx: click.Context) -> None:
    """Show configuration and environment information.

    Displays the current configuration paths and validates that required
    resources are present.
    """
    cfg = ctx.obj["config"]

    click.echo("MCode Benchmark Configuration")
    click.echo("=" * 50)
    click.echo(f"Version: {__version__}")
    click.echo(f"Root directory: {cfg.root_dir}")
    click.echo()

    # Check directories
    click.echo("Directories:")
    dirs_to_check = [
        ("Dataset", cfg.dataset_dir),
        ("Templates", cfg.templates_dir),
        ("Experiments", cfg.experiments_dir),
        ("Results", cfg.results_dir),
        ("Logs", cfg.logs_dir),
    ]

    for name, path in dirs_to_check:
        exists = "✓" if path.exists() else "✗"
        click.echo(f"  {exists} {name}: {path}")

    click.echo()

    # Check files
    click.echo("Files:")
    files_to_check = [
        ("Agents config", cfg.agents_config_path),
        ("Config (toml)", cfg.get_config_path()),
    ]

    for name, path in files_to_check:
        exists = "✓" if path.exists() else "✗"
        click.echo(f"  {exists} {name}: {path}")

    click.echo()

    # List available agents if agents.yml exists
    if cfg.agents_config_path.exists():
        from .agent import load_agents_config

        try:
            agents = load_agents_config(cfg.agents_config_path)
            click.echo(f"Available agents ({len(agents)}):")
            for agent_id, agent_cfg in agents.items():
                click.echo(f"  - {agent_id}: {agent_cfg.get('name', 'unknown')}")
        except Exception as e:
            click.echo(f"  Error loading agents: {e}")

    click.echo()

    # Count benchmarks
    if cfg.dataset_dir.exists():
        benchmark_count = sum(1 for d in cfg.dataset_dir.iterdir() if d.is_dir() and (d / "benchmark.yml").exists())
        click.echo(f"Benchmarks found: {benchmark_count}")


if __name__ == "__main__":
    main()
