#!/usr/bin/env python3

import yaml
import subprocess
import time
import sys
import shutil
from pathlib import Path
from dataclasses import dataclass
from typing import Optional

@dataclass
class CLIConfig:
    language: str
    build_cmd: Optional[str]
    run_cmd: str

@dataclass
class BenchmarkConfig:
    name: str
    source: CLIConfig
    destination: CLIConfig
    test_dir: str

def load_config() -> BenchmarkConfig:
    with open('benchmark.yml') as f:
        config = yaml.safe_load(f)

    def extract_cli_config(cli_dict):
        return CLIConfig(
            language=cli_dict['language'],
            build_cmd=cli_dict.get('build_cmd'),
            run_cmd=cli_dict['run_cmd']
        )

    source = extract_cli_config(config['source'])
    destination = extract_cli_config(config['destination'])

    return BenchmarkConfig(
        name=config['benchmark']['name'],
        source=source,
        destination=destination,
        test_dir=config['testing']['test_dir']
    )

def run_cmd(cmd: list, **kwargs) -> subprocess.CompletedProcess:
    return subprocess.run(cmd, **kwargs)

def docker_exec(cmd: str, detached=False) -> int:
    docker_cmd = ["docker-compose", "-f", "docker-compose.dev.yml", "exec"]
    if detached:
        docker_cmd.append("-d")
    docker_cmd.extend(["dev", "bash", "-c", cmd])
    result = run_cmd(docker_cmd)
    return result.returncode

def cleanup():
    print("Cleaning up...")
    run_cmd(["docker-compose", "-f", "docker-compose.dev.yml", "down"],
            capture_output=True)
    shutil.rmtree("workspace/tests", ignore_errors=True)

def setup(test_dir: str):
    print("Setting up test environment...")
    # Copy tests to workspace
    shutil.copytree(test_dir, "workspace/tests", dirs_exist_ok=True)
    # Start container
    run_cmd(["docker-compose", "-f", "docker-compose.dev.yml", "up", "-d"])
    time.sleep(2)

def test_cli(cli: CLIConfig, dir_name: str) -> tuple[bool, bool]:
    """Test a CLI implementation."""
    print(f"\nTesting {dir_name} ({cli.language})...")

    # Build
    build_success = True
    if cli.build_cmd:
        print(f"  Building...")
        if docker_exec(f"{cli.build_cmd}") != 0:
            print(f"  ❌ Build failed")
            return False, False
        print(f"  ✓ Build successful")

    # Determine CLI path based on implementation
    if dir_name == "src":
        # TypeScript source - tests run from src/tests with relative path
        cli_path = "/workspace/src/apps/cli/dist/src/index.js"
        test_cmd = f"cd /workspace/src/tests && pip install -q -r requirements.txt && pytest --cli-path={cli_path} -v --tb=short"
    else:
        # Python destination - tests run from workspace/tests with path to dst
        cli_path = f"/workspace/{dir_name}"
        test_cmd = f"cd /workspace/tests && pip install -q -r requirements.txt && pytest --cli-path={cli_path} -v --tb=short"

    print(f"  Running tests...")
    result = docker_exec(test_cmd)
    test_success = result == 0

    if test_success:
        print(f"  ✅ All tests passed")
    else:
        print(f"  ❌ Tests failed")

    return build_success, test_success

def main():
    config = load_config()
    print(f"=" * 70)
    print(f"MoCode Benchmark: {config.name}")
    print(f"Translation: {config.source.language} → {config.destination.language}")
    print(f"=" * 70)

    setup(config.test_dir)

    # Test source implementation
    print(f"\n{'=' * 70}")
    print(f"TESTING SOURCE IMPLEMENTATION")
    print(f"{'=' * 70}")
    _, src_pass = test_cli(config.source, "src")

    # Test destination implementation
    print(f"\n{'=' * 70}")
    print(f"TESTING DESTINATION IMPLEMENTATION")
    print(f"{'=' * 70}")
    dst_build, dst_pass = test_cli(config.destination, "dst")

    # Print results
    print(f"\n{'=' * 70}")
    print(f"BENCHMARK RESULTS")
    print(f"{'=' * 70}")
    print(f"Source ({config.source.language}): {'✅ PASS' if src_pass else '❌ FAIL'}")
    print(f"Destination ({config.destination.language}): {'✅ PASS' if dst_pass else '❌ FAIL'}")
    print(f"\nMetrics:")
    print(f"  Build Success: {1 if dst_build else 0}")
    print(f"  Pass Rate: {1.0 if dst_pass else 0.0}")
    print(f"{'=' * 70}\n")

    cleanup()
    sys.exit(0 if (src_pass and dst_pass) else 1)

if __name__ == "__main__":
    main()
