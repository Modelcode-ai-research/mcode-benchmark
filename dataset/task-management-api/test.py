#!/usr/bin/env python3

import yaml
import subprocess
import time
import sys
import shutil
import argparse
from datetime import datetime
from pathlib import Path
from dataclasses import dataclass
from typing import Optional

# Global variables to track temp workspace
TEMP_WORKSPACE = None
TEMP_COMPOSE_FILE = None

@dataclass
class APIConfig:
    language: str
    build_cmd: Optional[str]
    run_cmd: str
    port: int
    port_env_var: str
    startup_wait: int

@dataclass
class BenchmarkConfig:
    name: str
    source: APIConfig
    destination: APIConfig
    test_dir: str

def load_config() -> BenchmarkConfig:
    with open('benchmark.yml') as f:
        config = yaml.safe_load(f)

    def extract_api_config(api_dict):
        return APIConfig(
            language=api_dict['language'],
            build_cmd=api_dict.get('build_cmd'),
            run_cmd=api_dict['run_cmd'],
            port=api_dict['port'],
            port_env_var=api_dict['port_env_var'],
            startup_wait=api_dict['startup_wait']
        )

    source = extract_api_config(config['source'])
    destination = extract_api_config(config['destination'])

    return BenchmarkConfig(
        name=config['benchmark']['name'],
        source=source,
        destination=destination,
        test_dir=config['testing']['test_dir']
    )

def run_cmd(cmd: list, **kwargs) -> subprocess.CompletedProcess:
    return subprocess.run(cmd, **kwargs)

def docker_exec(cmd: str, detached=False) -> int:
    docker_cmd = ["docker-compose", "-f", TEMP_COMPOSE_FILE, "exec"]
    if detached:
        docker_cmd.append("-d")
    docker_cmd.extend(["dev", "bash", "-c", cmd])
    result = run_cmd(docker_cmd)
    return result.returncode

def cleanup():
    print("Cleaning up...")
    if TEMP_COMPOSE_FILE and Path(TEMP_COMPOSE_FILE).exists():
        run_cmd(["docker-compose", "-f", TEMP_COMPOSE_FILE, "down"],
                capture_output=True)
        Path(TEMP_COMPOSE_FILE).unlink()

    if TEMP_WORKSPACE and Path(TEMP_WORKSPACE).exists():
        shutil.rmtree(TEMP_WORKSPACE)

def setup(test_dir: str):
    global TEMP_WORKSPACE, TEMP_COMPOSE_FILE

    print("Setting up test environment...")

    # Create unique temp workspace
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S_%f")
    TEMP_WORKSPACE = f"workspace-{timestamp}"
    TEMP_COMPOSE_FILE = f"docker-compose-{timestamp}.yml"

    print(f"  Creating temp workspace: {TEMP_WORKSPACE}")
    # Copy workspace to temp location
    shutil.copytree("workspace", TEMP_WORKSPACE)

    # Copy tests into temp workspace
    shutil.copytree(test_dir, f"{TEMP_WORKSPACE}/tests", dirs_exist_ok=True)

    # Create temp docker-compose file
    print(f"  Creating temp compose file: {TEMP_COMPOSE_FILE}")
    with open("docker-compose.dev.yml", "r") as f:
        compose_content = f.read()

    # Replace workspace mount with temp workspace mount
    compose_content = compose_content.replace("./workspace:", f"./{TEMP_WORKSPACE}:")

    with open(TEMP_COMPOSE_FILE, "w") as f:
        f.write(compose_content)

    # Start container (rebuild image to ensure latest Dockerfile changes)
    print("  Building and starting Docker container...")
    run_cmd(["docker-compose", "-f", TEMP_COMPOSE_FILE, "up", "--build", "-d"])
    time.sleep(2)

def test_api(api: APIConfig, dir_name: str) -> tuple[bool, bool]:
    """Test an API implementation."""
    print(f"\nTesting {dir_name} ({api.language})...")

    # Build
    build_success = True
    if api.build_cmd:
        print(f"  Building...")
        if docker_exec(f"cd /workspace/{dir_name} && {api.build_cmd}") != 0:
            print(f"  ❌ Build failed")
            return False, False
        print(f"  ✓ Build successful")

    # Start API
    print(f"  Starting API on port {api.port}...")
    docker_exec(f"cd /workspace/{dir_name} && {api.port_env_var}={api.port} {api.run_cmd}",
                detached=True)
    time.sleep(api.startup_wait)

    # Run pytest tests
    test_cmd = f"cd /workspace/tests && pip install -q -r requirements.txt && pytest --api-port={api.port} -v --tb=short"

    print(f"  Running pytest tests...")
    result = docker_exec(test_cmd)
    test_success = result == 0

    # Stop API
    docker_exec(f"pkill -f '{api.run_cmd}'")
    time.sleep(1)

    if test_success:
        print(f"  ✅ All tests passed")
    else:
        print(f"  ❌ Tests failed")

    return build_success, test_success

def main():
    parser = argparse.ArgumentParser(description='Run MoCode benchmark tests')
    parser.add_argument('--test', choices=['src', 'dst', 'both'], default='both',
                        help='Which implementation to test: src, dst, or both (default: both)')
    args = parser.parse_args()

    config = load_config()
    print(f"=" * 70)
    print(f"MoCode Benchmark: {config.name}")
    print(f"Translation: {config.source.language} → {config.destination.language}")
    print(f"=" * 70)

    src_pass = True
    dst_build = True
    dst_pass = True

    try:
        setup(config.test_dir)

        # Test source implementation
        if args.test in ['src', 'both']:
            print(f"\n{'=' * 70}")
            print(f"TESTING SOURCE IMPLEMENTATION")
            print(f"{'=' * 70}")
            _, src_pass = test_api(config.source, "src")

        # Test destination implementation
        if args.test in ['dst', 'both']:
            print(f"\n{'=' * 70}")
            print(f"TESTING DESTINATION IMPLEMENTATION")
            print(f"{'=' * 70}")
            dst_build, dst_pass = test_api(config.destination, "dst")

        # Print results
        print(f"\n{'=' * 70}")
        print(f"BENCHMARK RESULTS")
        print(f"{'=' * 70}")
        if args.test in ['src', 'both']:
            print(f"Source ({config.source.language}): {'✅ PASS' if src_pass else '❌ FAIL'}")
        if args.test in ['dst', 'both']:
            print(f"Destination ({config.destination.language}): {'✅ PASS' if dst_pass else '❌ FAIL'}")

        if args.test in ['dst', 'both']:
            print(f"\nMetrics:")
            print(f"  Build Success: {1 if dst_build else 0}")
            print(f"  Pass Rate: {1.0 if dst_pass else 0.0}")
        print(f"{'=' * 70}\n")

        # Exit code logic based on what was tested
        if args.test == 'src':
            sys.exit(0 if src_pass else 1)
        elif args.test == 'dst':
            sys.exit(0 if (dst_build and dst_pass) else 1)
        else:  # both
            sys.exit(0 if (src_pass and dst_pass) else 1)
    finally:
        cleanup()

if __name__ == "__main__":
    main()
