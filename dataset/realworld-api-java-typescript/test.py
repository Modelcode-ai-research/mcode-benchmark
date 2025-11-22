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
    docker_cmd = ["docker-compose", "-f", "docker-compose.dev.yml", "exec"]
    if detached:
        docker_cmd.append("-d")
    docker_cmd.extend(["dev", "bash", "-c", cmd])
    return run_cmd(docker_cmd).returncode

def cleanup():
    run_cmd(["docker-compose", "-f", "docker-compose.dev.yml", "down"], 
            capture_output=True)
    shutil.rmtree("workspace/tests", ignore_errors=True)

def setup(test_dir: str):
    shutil.copytree(test_dir, "workspace/tests", dirs_exist_ok=True)
    run_cmd(["docker-compose", "-f", "docker-compose.dev.yml", "up", "-d"])
    time.sleep(2)

def test_api(api: APIConfig, dir_name: str) -> tuple[bool, bool]:
    # Build
    build_success = True
    if api.build_cmd:
        if docker_exec(f"cd {dir_name} && {api.build_cmd}") != 0:
            return False, False

    # Clean up database before starting
    docker_exec(f"cd {dir_name} && rm -f dev.db")

    # Start API
    docker_exec(f"cd {dir_name} && {api.port_env_var}={api.port} {api.run_cmd}",
                detached=True)
    time.sleep(api.startup_wait)
    
    # Test
    result = run_cmd([
        "hurl", "--variable", f"port={api.port}", 
        "workspace/tests/api_test.hurl", "--test"
    ])
    test_success = result.returncode == 0
    
    # Stop
    docker_exec(f"pkill -f '{api.run_cmd}'")
    
    return build_success, test_success

def main():
    config = load_config()
    print(f"Testing: {config.name} ({config.source.language} → {config.destination.language})\n")
    
    setup(config.test_dir)
    
    _, src_pass = test_api(config.source, "src")
    dst_build, dst_pass = test_api(config.destination, "dst")
    
    print(f"\nResults:")
    print(f"  Source ({config.source.language}): {'PASS' if src_pass else 'FAIL'}")
    print(f"  Destination ({config.destination.language}): {'PASS' if dst_pass else 'FAIL'}")
    print(f"\nBuild Success: {1 if dst_build else 0}\n")
    
    cleanup()
    sys.exit(0 if (src_pass and dst_pass) else 1)

if __name__ == "__main__":
    main()