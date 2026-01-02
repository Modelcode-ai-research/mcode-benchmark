#!/usr/bin/env python3
"""
Run AI agent to generate destination implementations for MCode benchmarks.
Reads config.toml for benchmark selection, runs claude headless inside docker container.

Prompts are generated on-the-fly from templates in templates/<version>/.
"""

import yaml
import subprocess
import time
import sys
import shutil
import argparse
import json
import os
import tomllib
from datetime import datetime
from pathlib import Path
from typing import Optional, Dict, List

from generate_prompts import generate_prompt, load_benchmark_config, DEFAULT_TEMPLATE_VERSION

def process_agent_config(config: dict) -> dict:
    """
    Process a single agent config, replacing template placeholders.
    Can be used after loading from agents.yml and optionally overriding model.
    """
    config = config.copy()  # Don't modify original
    cli_version = config.get('cli_version', '')
    model = config.get('model', '')
    api_key_env = config.get('api_key_env', '')

    # Replace placeholders in install_cmd and cmd_template
    if 'install_cmd' in config:
        config['install_cmd'] = config['install_cmd'].format(
            cli_version=cli_version,
            model=model,
            api_key_env=f"${api_key_env}"
        )
    if 'cmd_template' in config:
        config['cmd_template'] = config['cmd_template'].format(
            cli_version=cli_version,
            model=model,
            api_key_env=api_key_env
        )

    return config


def load_agents_config(config_path: Path) -> Dict[str, dict]:
    """Load agent configurations from agents.yml and process templates."""
    if not config_path.exists():
        print(f"Error: agents.yml not found at {config_path}")
        sys.exit(1)

    with open(config_path) as f:
        agents = yaml.safe_load(f)

    # Process templates for each agent
    for agent_id in agents:
        agents[agent_id] = process_agent_config(agents[agent_id])

    return agents

# Load .env file if exists
def load_env():
    env_file = Path(__file__).parent / ".env"
    if env_file.exists():
        with open(env_file) as f:
            for line in f:
                line = line.strip()
                if line and not line.startswith('#') and '=' in line:
                    key, value = line.split('=', 1)
                    os.environ[key.strip()] = value.strip().strip('"').strip("'")


def load_config(config_path: Path) -> dict:
    """Load configuration from TOML file."""
    if not config_path.exists():
        return {}
    with open(config_path, 'rb') as f:
        return tomllib.load(f)


def discover_benchmarks(dataset_dir: Path) -> Dict[str, dict]:
    """Discover all benchmarks in the dataset directory."""
    benchmarks = {}
    for item in dataset_dir.iterdir():
        if item.is_dir():
            benchmark_file = item / "benchmark.yml"
            metadata_file = item / "metadata.yml"
            if benchmark_file.exists():
                with open(benchmark_file) as f:
                    config = yaml.safe_load(f)
                # Skip incomplete benchmarks
                if 'type' not in config.get('benchmark', {}):
                    continue
                # Get ID from metadata
                benchmark_id = "000"
                if metadata_file.exists():
                    with open(metadata_file) as f:
                        metadata = yaml.safe_load(f)
                        benchmark_id = metadata.get("id", "000")
                benchmarks[benchmark_id] = {
                    "name": config['benchmark']['name'],
                    "type": config['benchmark']['type'],
                    "dir": item,
                }
    return benchmarks


def run_cmd(cmd: list, **kwargs) -> subprocess.CompletedProcess:
    """Run a command and return the result."""
    return subprocess.run(cmd, **kwargs)


class AgentRunner:
    """Runs the AI agent for a single benchmark."""

    def __init__(self, benchmark_id: str, benchmark_info: dict, log_file: Path, timeout: int, agent_config: dict, workspace_dir: Path = None, template_version: str = None):
        self.benchmark_id = benchmark_id
        self.benchmark_info = benchmark_info
        self.benchmark_dir = benchmark_info["dir"]
        self.log_file = log_file
        self.timeout = timeout
        self.agent_config = agent_config
        self.temp_compose_file = None
        # Use custom workspace_dir if provided, otherwise default to benchmark_dir/workspace
        self.workspace_dir = workspace_dir if workspace_dir else self.benchmark_dir / "workspace"
        # Template version for prompt generation (None means use existing prompt.md)
        self.template_version = template_version

    def generate_prompt_file(self) -> bool:
        """Generate prompt.md on-the-fly from template."""
        if self.template_version is None:
            # No template version specified, use existing prompt.md
            prompt_path = self.workspace_dir / "prompt.md"
            if not prompt_path.exists():
                print(f"  ❌ No prompt.md found and no template_version specified")
                return False
            print(f"  Using existing prompt.md")
            return True

        # Load benchmark config to generate prompt
        benchmark_config = load_benchmark_config(self.benchmark_dir)
        if benchmark_config is None:
            print(f"  ❌ Failed to load benchmark config from {self.benchmark_dir}")
            return False

        try:
            prompt_content = generate_prompt(benchmark_config, self.template_version)
            prompt_path = self.workspace_dir / "prompt.md"
            with open(prompt_path, 'w') as f:
                f.write(prompt_content)
            print(f"  Generated prompt.md (template: {self.template_version})")
            return True
        except Exception as e:
            print(f"  ❌ Failed to generate prompt: {e}")
            return False

    def setup(self):
        """Prepare docker-compose file for running commands."""
        print(f"  Preparing docker environment...")

        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S_%f")
        self.temp_compose_file = self.benchmark_dir / f"docker-compose-agent-{timestamp}.yml"

        # Copy docker-compose file
        with open(self.benchmark_dir / "docker-compose.dev.yml", "r") as f:
            compose_content = f.read()

        # Remove port mapping to avoid conflicts (not needed for run)
        compose_content = compose_content.replace(
            "    ports:\n      - \"3000:3000\"\n",
            ""
        )

        # Replace workspace mount with custom workspace path for isolation
        # Original: ./workspace:/workspace
        # New: /absolute/path/to/experiment/workspace:/workspace
        import re
        compose_content = re.sub(
            r'\./workspace:/workspace',
            f'{self.workspace_dir.absolute()}:/workspace',
            compose_content
        )

        with open(self.temp_compose_file, "w") as f:
            f.write(compose_content)

        return True

    def cleanup(self):
        """Clean up temporary files."""
        if self.temp_compose_file and self.temp_compose_file.exists():
            # Clean up any containers created by 'run'
            run_cmd(
                ["docker", "compose", "-f", str(self.temp_compose_file), "down", "--remove-orphans"],
                cwd=self.benchmark_dir,
                capture_output=True
            )
            self.temp_compose_file.unlink()

    def count_commits(self) -> int:
        """Count the number of commits in workspace/dst."""
        dst_dir = self.workspace_dir / "dst"
        if not (dst_dir / ".git").exists():
            return 0
        result = run_cmd(
            ["git", "rev-list", "--count", "HEAD"],
            cwd=dst_dir,
            capture_output=True,
            text=True
        )
        if result.returncode == 0:
            try:
                return int(result.stdout.strip())
            except ValueError:
                return 0
        return 0

    def run(self) -> bool:
        """Run the agent and return success status."""
        # Build environment variables to pass to container
        env_flags = []

        # Handle traditional API key authentication
        api_key_env = self.agent_config.get("api_key_env")
        if api_key_env:
            api_key = os.environ.get(api_key_env)
            if not api_key:
                print(f"  ❌ {api_key_env} not set")
                return False
            env_flags.extend(["-e", f"{api_key_env}={api_key}"])

        # Handle additional env_vars (e.g., for Vertex AI)
        env_vars = self.agent_config.get("env_vars", {})
        for key, value in env_vars.items():
            env_flags.extend(["-e", f"{key}={value}"])

        # For Vertex AI ADC, we need to mount the gcloud credentials
        # Also mount ~/.gemini for cached OAuth credentials (needed for Gemini 3 models)
        auth_type = self.agent_config.get("auth_type")
        extra_mounts = []
        if auth_type == "vertex_ai_adc":
            # Mount the Application Default Credentials from host
            adc_path = Path.home() / ".config" / "gcloud"
            if not adc_path.exists():
                print(f"  ❌ gcloud config not found at {adc_path}")
                print(f"  Run: gcloud auth application-default login")
                return False
            extra_mounts.extend(["-v", f"{adc_path}:/root/.config/gcloud:ro"])

            # Mount ~/.gemini for cached OAuth credentials (read-write needed for tmp files)
            gemini_path = Path.home() / ".gemini"
            if gemini_path.exists():
                extra_mounts.extend(["-v", f"{gemini_path}:/root/.gemini"])

        # Generate prompt on-the-fly if template_version is specified
        if not self.generate_prompt_file():
            return False

        try:
            if not self.setup():
                return False

            print(f"  Running {self.agent_config['name']} (timeout: {self.timeout}s)...")

            # Temp output file inside container (workspace is mounted)
            container_output = "/workspace/agent_output.jsonl"
            host_output = self.workspace_dir / "agent_output.jsonl"

            # Run agent headless inside container using 'run' (creates container, runs command, exits)
            # Agent output is redirected to a file inside container to keep it separate from Docker build logs
            install_cmd = self.agent_config['install_cmd']
            run_cmd_str = self.agent_config['cmd_template']
            # Use subshell and ensure output file is created; redirect both stdout and stderr
            agent_cmd = [
                "docker", "compose", "-f", str(self.temp_compose_file), "run",
                "--rm",  # Remove container after it exits
                "--build",  # Build image if needed
                *env_flags,  # Environment variables
                *extra_mounts,  # Mount gcloud and gemini credentials
                "-T",  # Disable pseudo-TTY
                "dev", "bash", "-c",
                f"{install_cmd} && cd /workspace && touch {container_output} && ({run_cmd_str}) > {container_output} 2>&1"
            ]

            start_time = time.time()
            timed_out = False
            exit_code = -1

            try:
                # Run agent, Docker build logs go to stdout (not captured)
                result = run_cmd(
                    agent_cmd,
                    cwd=self.benchmark_dir,
                    timeout=self.timeout
                )
                elapsed = time.time() - start_time
                exit_code = result.returncode
                success = exit_code == 0

            except subprocess.TimeoutExpired:
                elapsed = time.time() - start_time
                timed_out = True
                success = False

            # Write final log file with metadata + agent output + status
            with open(self.log_file, 'w') as log:
                # Write metadata as first JSON line
                metadata = {
                    "type": "mcode_metadata",
                    "agent": self.agent_config['name'],
                    "cli_version": self.agent_config.get('cli_version', 'unknown'),
                    "model": self.agent_config.get('model', 'unknown'),
                    "benchmark": self.benchmark_info['name'],
                    "id": self.benchmark_id,
                    "timestamp": datetime.now().isoformat(),
                    "timeout": self.timeout
                }
                log.write(json.dumps(metadata) + "\n")

                # Append agent's output if it exists
                if host_output.exists():
                    with open(host_output, 'r') as agent_log:
                        log.write(agent_log.read())
                    host_output.unlink()  # Clean up temp file

                # Count commits made by agent
                commits = self.count_commits()

                # Determine termination reason
                if success:
                    termination_reason = "success"
                elif timed_out:
                    termination_reason = "timeout"
                else:
                    termination_reason = "error"

                # Write final status
                status = {
                    "type": "mcode_status",
                    "exit_code": exit_code,
                    "elapsed_seconds": round(elapsed, 1),
                    "success": success,
                    "timed_out": timed_out,
                    "termination_reason": termination_reason,
                    "commits": commits
                }
                log.write(json.dumps(status) + "\n")

            if success:
                print(f"  ✅ Agent completed ({elapsed:.1f}s)")
            else:
                print(f"  ❌ Agent failed ({elapsed:.1f}s)")

            return success

        finally:
            self.cleanup()


def run_agent_for_benchmark(
    benchmark_name: str,
    benchmark_dir: Path,
    agent_config: dict,
    output_dir: Path,
    timeout: int = 3600,
    workspace_dir: Path = None,
    template_version: str = None
) -> dict:
    """
    Run agent for a single benchmark. Designed to be called from run_experiment.py.

    Args:
        benchmark_name: Name of the benchmark
        benchmark_dir: Path to benchmark directory (e.g., dataset/jq-gojq)
        agent_config: Agent configuration dict (from agents.yml, already processed)
        output_dir: Directory to save agent_log.jsonl
        timeout: Timeout in seconds
        workspace_dir: Optional custom workspace path for isolation
        template_version: Template version for prompt generation (None = use existing prompt.md)

    Returns:
        dict with keys: success, elapsed_seconds, commits, termination_reason
    """
    load_env()

    # Load benchmark metadata to get ID
    metadata_file = benchmark_dir / "metadata.yml"
    benchmark_id = "000"
    if metadata_file.exists():
        with open(metadata_file) as f:
            metadata = yaml.safe_load(f)
            benchmark_id = metadata.get("id", "000")

    # Create benchmark info dict
    benchmark_info = {
        "name": benchmark_name,
        "type": "unknown",  # Not strictly needed for agent run
        "dir": benchmark_dir,
    }

    # Output file
    log_file = output_dir / "agent_log.jsonl"

    # Run agent
    runner = AgentRunner(benchmark_id, benchmark_info, log_file, timeout, agent_config, workspace_dir, template_version)
    success = runner.run()

    # Read back the status from the log file to get full results
    result = {
        "success": success,
        "elapsed_seconds": 0,
        "commits": 0,
        "termination_reason": "unknown"
    }

    if log_file.exists():
        with open(log_file, 'r') as f:
            for line in f:
                try:
                    data = json.loads(line)
                    if data.get("type") == "mcode_status":
                        result["elapsed_seconds"] = data.get("elapsed_seconds", 0)
                        result["commits"] = data.get("commits", 0)
                        result["termination_reason"] = data.get("termination_reason", "unknown")
                        break
                except json.JSONDecodeError:
                    continue

    return result


def main():
    load_env()

    # Setup paths
    root_dir = Path(__file__).parent
    agents_config_path = root_dir / "agents.yml"

    # Load agents config first to get available choices
    agents = load_agents_config(agents_config_path)

    parser = argparse.ArgumentParser(description='Run AI agent to generate dst implementations')
    parser.add_argument('--agent', type=str, default='claude-code',
                        choices=list(agents.keys()),
                        help=f'Agent to use (default: claude-code). Options: {", ".join(agents.keys())}')
    parser.add_argument('--config', type=str, default='config.toml',
                        help='Path to config file (default: config.toml)')
    parser.add_argument('--timeout', type=int, default=3600,
                        help='Timeout per benchmark in seconds (default: 3600 = 1 hour)')
    args = parser.parse_args()

    # Get agent configuration
    agent_config = agents[args.agent]

    dataset_dir = root_dir / "dataset"
    logs_dir = root_dir / "logs"
    config_path = root_dir / args.config

    # Load config
    config = load_config(config_path)
    benchmark_ids = config.get('benchmarks', {}).get('ids', [])

    # Create log directory (include agent name for easy identification)
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    log_session_dir = logs_dir / f"{args.agent}-{timestamp}"
    log_session_dir.mkdir(parents=True, exist_ok=True)

    # Discover benchmarks
    benchmarks = discover_benchmarks(dataset_dir)

    if not benchmarks:
        print("No benchmarks found in dataset/")
        sys.exit(1)

    # Filter by IDs from config
    if benchmark_ids:
        benchmarks = {k: v for k, v in benchmarks.items() if k in benchmark_ids}
        if not benchmarks:
            print(f"No benchmarks found matching IDs: {benchmark_ids}")
            sys.exit(1)

    # Sort by ID
    sorted_benchmarks = sorted(benchmarks.items(), key=lambda x: x[0])

    print("="*70)
    print("MCode Agent Runner")
    print(f"Agent: {agent_config['name']}")
    print(f"CLI Version: {agent_config.get('cli_version', 'unknown')}")
    print(f"Model: {agent_config.get('model', 'unknown')}")
    print(f"Running {len(sorted_benchmarks)} benchmark(s)")
    print(f"Timeout: {args.timeout}s per benchmark")
    print("="*70)

    results = []

    for benchmark_id, info in sorted_benchmarks:
        print(f"\n{'='*70}")
        print(f"[{benchmark_id}] {info['name']}")
        print("="*70)

        log_file = log_session_dir / f"{info['name']}.jsonl"
        runner = AgentRunner(benchmark_id, info, log_file, args.timeout, agent_config)
        success = runner.run()
        results.append({"id": benchmark_id, "name": info["name"], "success": success})

    # Print summary
    print(f"\n{'='*70}")
    print("SUMMARY")
    print("="*70)
    for r in results:
        status = "✅" if r["success"] else "❌"
        print(f"[{r['id']}] {r['name']}: {status}")
    print("="*70)

    print(f"\nLogs saved to: {log_session_dir}/")

    # Exit code
    all_success = all(r["success"] for r in results)
    sys.exit(0 if all_success else 1)


if __name__ == "__main__":
    main()
