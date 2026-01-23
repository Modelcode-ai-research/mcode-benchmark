"""
Generate prompt.md files for MCode benchmarks.

Supports both 'server' and 'cli' benchmark types.

Templates are stored in templates/<version>/ directory as Jinja2 files:
- prompt_cli.md.j2    - Template for CLI benchmark prompts
- prompt_server.md.j2 - Template for server benchmark prompts

Template versions:
- v1: Original minimal template (used by initial experiments)
- v2: Improved template with drop-in replacement emphasis
"""

import sys
import tomllib
from pathlib import Path
from typing import Dict, Optional

import yaml
from jinja2 import Environment, FileSystemLoader, TemplateNotFound

from .config import get_config

DEFAULT_TEMPLATE_VERSION = "v1"  # Default to v1 for backward compatibility

# Cache for Jinja2 environments (one per version)
_jinja_envs: Dict[str, Environment] = {}


def load_toml_config(config_path: Path) -> dict:
    """Load configuration from TOML file."""
    if not config_path.exists():
        return {}
    with open(config_path, "rb") as f:
        return tomllib.load(f)


def load_benchmark_config(benchmark_dir: Path) -> Optional[dict]:
    """Load benchmark.yml from a benchmark directory."""
    benchmark_file = benchmark_dir / "benchmark.yml"
    metadata_file = benchmark_dir / "metadata.yml"

    if not benchmark_file.exists():
        return None

    with open(benchmark_file) as f:
        config = yaml.safe_load(f)

    # Skip benchmarks missing required fields
    if "type" not in config.get("benchmark", {}):
        return None

    # Load ID from metadata.yml
    benchmark_id = "000"
    if metadata_file.exists():
        with open(metadata_file) as f:
            metadata = yaml.safe_load(f)
            benchmark_id = metadata.get("id", "000")

    config["_id"] = benchmark_id
    config["_dir"] = benchmark_dir
    return config


def discover_benchmarks(dataset_dir: Path) -> dict:
    """Discover all benchmarks in the dataset directory."""
    benchmarks = {}
    for item in dataset_dir.iterdir():
        if item.is_dir() and (item / "benchmark.yml").exists():
            config = load_benchmark_config(item)
            if config:
                benchmarks[config["_id"]] = config
    return benchmarks


def get_jinja_env(version: str = DEFAULT_TEMPLATE_VERSION) -> Environment:
    """Get or create the Jinja2 environment for a specific template version."""
    global _jinja_envs
    if version not in _jinja_envs:
        templates_dir = get_config().templates_dir / version
        if not templates_dir.exists():
            raise ValueError(f"Template version '{version}' not found at {templates_dir}")
        _jinja_envs[version] = Environment(
            loader=FileSystemLoader(templates_dir),
            trim_blocks=True,
            lstrip_blocks=True,
        )
    return _jinja_envs[version]


def generate_prompt(config: dict, template_version: str = DEFAULT_TEMPLATE_VERSION) -> str:
    """Generate prompt.md content from benchmark configuration using Jinja2 templates."""
    benchmark_type = config["benchmark"]["type"]
    source_lang = config["source"]["language"].capitalize()
    source_desc = config["source"]["description"]
    target_lang = config["destination"]["language"].capitalize()
    target_desc = config["destination"]["description"]

    # Build instructions (handle both install_cmd and build_cmd)
    install_cmd = config["destination"].get("install_cmd")
    build_cmd = config["destination"].get("build_cmd")

    build_steps = []
    if install_cmd:
        build_steps.append(f"Install dependencies: `{install_cmd}`")
    if build_cmd:
        build_steps.append(f"Build: `{build_cmd}`")

    if not build_steps:
        build_instructions = "No build steps required."
    else:
        build_instructions = "\n".join(f"- {step}" for step in build_steps)

    # Load and render template based on benchmark type
    env = get_jinja_env(template_version)
    template_name = f"prompt_{benchmark_type}.md.j2"

    try:
        template = env.get_template(template_name)
    except TemplateNotFound:
        raise ValueError(f"Unknown benchmark type: {benchmark_type} (template {template_name} not found)")

    # Prepare template variables
    template_vars = {
        "source_lang": source_lang,
        "source_desc": source_desc,
        "target_lang": target_lang,
        "target_desc": target_desc,
        "build_instructions": build_instructions,
        "run_cmd": config["destination"].get("run_cmd", ""),
    }

    # Add server-specific variables
    if benchmark_type == "server":
        template_vars["port_env_var"] = config["destination"].get("port_env_var", "SERVER_PORT")

    return template.render(**template_vars)


def run_generate_prompts(
    config_path: Optional[Path] = None,
    generate_all: bool = False,
    benchmark_id: Optional[str] = None,
    template_version: str = DEFAULT_TEMPLATE_VERSION,
) -> int:
    """
    Generate prompt.md files for MCode benchmarks.

    Args:
        config_path: Path to config.toml file (optional)
        generate_all: If True, generate prompts for all benchmarks
        benchmark_id: Generate prompt for a specific benchmark ID only
        template_version: Template version to use

    Returns:
        Exit code (0 for success, 1 for failure)
    """
    cfg = get_config()
    dataset_dir = cfg.dataset_dir

    # Load config
    if config_path:
        config = load_toml_config(config_path)
    else:
        config = load_toml_config(cfg.get_config_path())

    benchmark_ids = config.get("benchmarks", {}).get("ids", [])

    # Discover benchmarks
    benchmarks = discover_benchmarks(dataset_dir)

    if not benchmarks:
        print("No benchmarks found in dataset/")
        return 1

    # Filter benchmarks
    if benchmark_id:
        # Single benchmark by ID
        if benchmark_id not in benchmarks:
            print(f"Benchmark ID '{benchmark_id}' not found")
            print(f"Available IDs: {list(benchmarks.keys())}")
            return 1
        benchmarks = {benchmark_id: benchmarks[benchmark_id]}
    elif not generate_all and benchmark_ids:
        # Filter by config.toml
        benchmarks = {k: v for k, v in benchmarks.items() if k in benchmark_ids}
        if not benchmarks:
            print(f"No benchmarks found matching IDs in config: {benchmark_ids}")
            print(f"Available IDs: {list(discover_benchmarks(dataset_dir).keys())}")
            return 1

    # Sort by ID
    sorted_benchmarks = sorted(benchmarks.items(), key=lambda x: x[0])

    print(f"Generating prompts for {len(sorted_benchmarks)} benchmark(s)...")
    print(f"Using template version: {template_version}")
    print("=" * 60)

    for bid, bconfig in sorted_benchmarks:
        benchmark_name = bconfig["benchmark"]["name"]
        benchmark_type = bconfig["benchmark"]["type"]
        benchmark_dir = bconfig["_dir"]

        print(f"[{bid}] {benchmark_name} ({benchmark_type})")

        try:
            prompt = generate_prompt(bconfig, template_version)
            prompt_path = benchmark_dir / "workspace" / "prompt.md"

            # Ensure workspace directory exists
            prompt_path.parent.mkdir(parents=True, exist_ok=True)

            with open(prompt_path, "w") as f:
                f.write(prompt)

            print(f"  -> Generated {prompt_path.relative_to(cfg.root_dir)}")

        except KeyError as e:
            print(f"  -> ERROR: Missing required field {e}")
        except Exception as e:
            print(f"  -> ERROR: {e}")

    print("=" * 60)
    print("Done.")
    return 0
