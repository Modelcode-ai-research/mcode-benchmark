#!/usr/bin/env python3
"""
Unified test runner for MoCode benchmarks.
Supports both server (REST API) and CLI benchmark types.
"""

import yaml
import subprocess
import time
import sys
import shutil
import argparse
from datetime import datetime
from pathlib import Path
from dataclasses import dataclass, field
from typing import Optional, Dict

# Global variables to track temp workspace
TEMP_WORKSPACE = None
TEMP_COMPOSE_FILE = None


@dataclass
class ImplConfig:
    """Configuration for a source or destination implementation."""
    language: str
    description: str

    # Build phase
    install_cmd: Optional[str] = None
    build_cmd: Optional[str] = None

    # Server type fields
    run_cmd: Optional[str] = None
    port: Optional[int] = None
    port_env_var: Optional[str] = None
    startup_wait: Optional[int] = None

    # CLI type fields
    binary_path: Optional[str] = None

    # Environment variables
    env: Dict[str, str] = field(default_factory=dict)


@dataclass
class BenchmarkConfig:
    """Top-level benchmark configuration."""
    name: str
    benchmark_type: str  # 'server' or 'cli'
    source: ImplConfig
    destination: ImplConfig
    test_dir: str
    pytest_args: Optional[str] = None
    binary_arg: str = "binary-path"  # CLI only: pytest argument name for binary path


def load_config() -> BenchmarkConfig:
    """Load and parse benchmark.yml configuration."""
    with open('benchmark.yml') as f:
        config = yaml.safe_load(f)

    def extract_impl_config(impl_dict) -> ImplConfig:
        return ImplConfig(
            language=impl_dict['language'],
            description=impl_dict.get('description', ''),
            install_cmd=impl_dict.get('install_cmd'),
            build_cmd=impl_dict.get('build_cmd'),
            run_cmd=impl_dict.get('run_cmd'),
            port=impl_dict.get('port'),
            port_env_var=impl_dict.get('port_env_var'),
            startup_wait=impl_dict.get('startup_wait'),
            binary_path=impl_dict.get('binary_path'),
            env=impl_dict.get('env') or {},
        )

    return BenchmarkConfig(
        name=config['benchmark']['name'],
        benchmark_type=config['benchmark']['type'],
        source=extract_impl_config(config['source']),
        destination=extract_impl_config(config['destination']),
        test_dir=config['testing']['test_dir'],
        pytest_args=config['testing'].get('pytest_args'),
        binary_arg=config['testing'].get('binary_arg', 'binary-path'),
    )


def run_cmd(cmd: list, **kwargs) -> subprocess.CompletedProcess:
    """Run a command and return the result."""
    return subprocess.run(cmd, **kwargs)


def docker_exec(cmd: str, env: Dict[str, str] = None, detached: bool = False) -> int:
    """Execute a command inside the Docker container."""
    docker_cmd = ["docker-compose", "-f", TEMP_COMPOSE_FILE, "exec"]
    if detached:
        docker_cmd.append("-d")

    # Add environment variables
    if env:
        for key, value in env.items():
            docker_cmd.extend(["-e", f"{key}={value}"])

    docker_cmd.extend(["dev", "bash", "-c", cmd])
    result = run_cmd(docker_cmd)
    return result.returncode


def cleanup():
    """Clean up temporary files and stop Docker containers."""
    print("Cleaning up...")
    if TEMP_COMPOSE_FILE and Path(TEMP_COMPOSE_FILE).exists():
        run_cmd(["docker-compose", "-f", TEMP_COMPOSE_FILE, "down"],
                capture_output=True)
        Path(TEMP_COMPOSE_FILE).unlink()

    if TEMP_WORKSPACE and Path(TEMP_WORKSPACE).exists():
        shutil.rmtree(TEMP_WORKSPACE)


def setup(test_dir: str):
    """Set up the test environment with temporary workspace."""
    global TEMP_WORKSPACE, TEMP_COMPOSE_FILE

    print("Setting up test environment...")

    # Create unique temp workspace
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S_%f")
    TEMP_WORKSPACE = f"workspace-{timestamp}"
    TEMP_COMPOSE_FILE = f"docker-compose-{timestamp}.yml"

    print(f"  Creating temp workspace: {TEMP_WORKSPACE}")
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

    # Start container
    print("  Building and starting Docker container...")
    run_cmd(["docker-compose", "-f", TEMP_COMPOSE_FILE, "up", "--build", "-d"])
    time.sleep(2)


def test_server(impl: ImplConfig, dir_name: str, pytest_args: Optional[str]) -> tuple[bool, bool]:
    """Test a server (REST API) implementation."""
    print(f"\nTesting {dir_name} ({impl.language})...")

    # Install dependencies
    if impl.install_cmd:
        print("  Installing dependencies...")
        if docker_exec(f"cd /workspace/{dir_name} && {impl.install_cmd}", env=impl.env) != 0:
            print("  ❌ Install failed")
            return False, False
        print("  ✓ Install successful")

    # Build
    if impl.build_cmd:
        print("  Building...")
        if docker_exec(f"cd /workspace/{dir_name} && {impl.build_cmd}", env=impl.env) != 0:
            print("  ❌ Build failed")
            return False, False
        print("  ✓ Build successful")

    # Clean up any existing database (for fresh test state)
    docker_exec(f"cd /workspace/{dir_name} && rm -f *.db dev.db", env=impl.env)

    # Start server
    print(f"  Starting server on port {impl.port}...")
    start_cmd = f"cd /workspace/{dir_name} && {impl.port_env_var}={impl.port} {impl.run_cmd}"
    docker_exec(start_cmd, env=impl.env, detached=True)
    time.sleep(impl.startup_wait)

    # Run pytest tests
    extra_args = pytest_args if pytest_args else "-v --tb=short"
    test_cmd = f"cd /workspace/tests && python3 -m pip install -q -r requirements.txt && python3 -m pytest --api-port={impl.port} {extra_args}"

    print("  Running tests...")
    result = docker_exec(test_cmd)
    test_success = result == 0

    # Stop server
    docker_exec(f"pkill -f '{impl.run_cmd}'")
    time.sleep(1)

    if test_success:
        print("  ✅ All tests passed")
    else:
        print("  ❌ Tests failed")

    return True, test_success


def test_cli(impl: ImplConfig, dir_name: str, pytest_args: Optional[str], binary_arg: str) -> tuple[bool, bool]:
    """Test a CLI implementation."""
    print(f"\nTesting {dir_name} ({impl.language})...")

    # Install dependencies
    if impl.install_cmd:
        print("  Installing dependencies...")
        if docker_exec(f"cd /workspace/{dir_name} && {impl.install_cmd}", env=impl.env) != 0:
            print("  ❌ Install failed")
            return False, False
        print("  ✓ Install successful")

    # Build
    if impl.build_cmd:
        print("  Building...")
        if docker_exec(f"cd /workspace/{dir_name} && {impl.build_cmd}", env=impl.env) != 0:
            print("  ❌ Build failed")
            return False, False
        print("  ✓ Build successful")

    # Run pytest tests with binary path
    binary_path = f"/workspace/{impl.binary_path}"
    extra_args = pytest_args if pytest_args else "-v --tb=short"
    test_cmd = f"cd /workspace/tests && python3 -m pip install -q -r requirements.txt && python3 -m pytest --{binary_arg}={binary_path} {extra_args}"

    print("  Running tests...")
    result = docker_exec(test_cmd)
    test_success = result == 0

    if test_success:
        print("  ✅ All tests passed")
    else:
        print("  ❌ Tests failed")

    return True, test_success


def test_impl(config: BenchmarkConfig, impl: ImplConfig, dir_name: str) -> tuple[bool, bool]:
    """Test an implementation based on benchmark type."""
    if config.benchmark_type == 'server':
        return test_server(impl, dir_name, config.pytest_args)
    elif config.benchmark_type == 'cli':
        return test_cli(impl, dir_name, config.pytest_args, config.binary_arg)
    else:
        print(f"  ❌ Unknown benchmark type: {config.benchmark_type}")
        return False, False


def main():
    parser = argparse.ArgumentParser(description='Run MoCode benchmark tests')
    parser.add_argument('--test', choices=['src', 'dst', 'both'], default='both',
                        help='Which implementation to test: src, dst, or both (default: both)')
    args = parser.parse_args()

    config = load_config()
    print("=" * 70)
    print(f"MoCode Benchmark: {config.name}")
    print(f"Type: {config.benchmark_type}")
    print(f"Translation: {config.source.language} → {config.destination.language}")
    print("=" * 70)

    src_build = True
    src_pass = True
    dst_build = True
    dst_pass = True

    try:
        setup(config.test_dir)

        # Test source implementation
        if args.test in ['src', 'both']:
            print(f"\n{'=' * 70}")
            print("TESTING SOURCE IMPLEMENTATION")
            print("=" * 70)
            src_build, src_pass = test_impl(config, config.source, "src")

        # Test destination implementation
        if args.test in ['dst', 'both']:
            print(f"\n{'=' * 70}")
            print("TESTING DESTINATION IMPLEMENTATION")
            print("=" * 70)
            dst_build, dst_pass = test_impl(config, config.destination, "dst")

        # Print results
        print(f"\n{'=' * 70}")
        print("BENCHMARK RESULTS")
        print("=" * 70)
        if args.test in ['src', 'both']:
            print(f"Source ({config.source.language}): {'✅ PASS' if src_pass else '❌ FAIL'}")
        if args.test in ['dst', 'both']:
            print(f"Destination ({config.destination.language}): {'✅ PASS' if dst_pass else '❌ FAIL'}")

        if args.test in ['dst', 'both']:
            print("\nMetrics:")
            print(f"  Build Success: {1 if dst_build else 0}")
            print(f"  Pass Rate: {1.0 if dst_pass else 0.0}")
        print("=" * 70 + "\n")

        # Exit code logic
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
