#!/usr/bin/env python3
"""
Run AI agent to generate destination implementations for MCode benchmarks.
Reads config.toml for benchmark selection, runs claude headless inside docker container.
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

    def __init__(self, benchmark_id: str, benchmark_info: dict, log_file: Path, timeout: int):
        self.benchmark_id = benchmark_id
        self.benchmark_info = benchmark_info
        self.benchmark_dir = benchmark_info["dir"]
        self.log_file = log_file
        self.timeout = timeout
        self.temp_compose_file = None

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

    def run(self) -> bool:
        """Run the agent and return success status."""
        api_key = os.environ.get("ANTHROPIC_API_KEY")
        if not api_key:
            print(f"  ❌ ANTHROPIC_API_KEY not set")
            return False

        try:
            if not self.setup():
                return False

            print(f"  Running agent (timeout: {self.timeout}s)...")

            # Temp output file inside container (workspace is mounted)
            container_output = "/workspace/agent_output.jsonl"
            host_output = self.benchmark_dir / "workspace" / "agent_output.jsonl"

            # Run claude headless inside container using 'run' (creates container, runs command, exits)
            # Claude output is redirected to a file inside container to keep it separate from Docker build logs
            agent_cmd = [
                "docker", "compose", "-f", str(self.temp_compose_file), "run",
                "--rm",  # Remove container after it exits
                "--build",  # Build image if needed
                "-e", f"ANTHROPIC_API_KEY={api_key}",
                "-T",  # Disable pseudo-TTY
                "dev", "bash", "-c",
                f"cd /workspace && cat prompt.md | IS_SANDBOX=true claude -p --dangerously-skip-permissions --model claude-opus-4-5-20251101 --output-format stream-json --verbose > {container_output}"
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

            # Write final log file with metadata + claude output + status
            with open(self.log_file, 'w') as log:
                # Write metadata as first JSON line
                metadata = {
                    "type": "mcode_metadata",
                    "benchmark": self.benchmark_info['name'],
                    "id": self.benchmark_id,
                    "timestamp": datetime.now().isoformat(),
                    "timeout": self.timeout
                }
                log.write(json.dumps(metadata) + "\n")

                # Append Claude's output if it exists
                if host_output.exists():
                    with open(host_output, 'r') as claude_log:
                        log.write(claude_log.read())
                    host_output.unlink()  # Clean up temp file

                # Write final status
                status = {
                    "type": "mcode_status",
                    "exit_code": exit_code,
                    "elapsed_seconds": round(elapsed, 1),
                    "success": success,
                    "timeout": timed_out
                }
                log.write(json.dumps(status) + "\n")

            if success:
                print(f"  ✅ Agent completed ({elapsed:.1f}s)")
            else:
                print(f"  ❌ Agent failed ({elapsed:.1f}s)")

            return success

        finally:
            self.cleanup()


def main():
    load_env()

    parser = argparse.ArgumentParser(description='Run AI agent to generate dst implementations')
    parser.add_argument('--config', type=str, default='config.toml',
                        help='Path to config file (default: config.toml)')
    parser.add_argument('--timeout', type=int, default=3600,
                        help='Timeout per benchmark in seconds (default: 600 = 10 min)')
    args = parser.parse_args()

    # Setup paths
    root_dir = Path(__file__).parent
    dataset_dir = root_dir / "dataset"
    logs_dir = root_dir / "logs"
    config_path = root_dir / args.config

    # Load config
    config = load_config(config_path)
    benchmark_ids = config.get('benchmarks', {}).get('ids', [])

    # Create log directory
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    log_session_dir = logs_dir / f"agent-{timestamp}"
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
    print(f"Running {len(sorted_benchmarks)} benchmark(s)")
    print(f"Timeout: {args.timeout}s per benchmark")
    print("="*70)

    results = []

    for benchmark_id, info in sorted_benchmarks:
        print(f"\n{'='*70}")
        print(f"[{benchmark_id}] {info['name']}")
        print("="*70)

        log_file = log_session_dir / f"{info['name']}.jsonl"
        runner = AgentRunner(benchmark_id, info, log_file, args.timeout)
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
