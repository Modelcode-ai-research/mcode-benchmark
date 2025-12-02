#!/usr/bin/env python3
import argparse
import shutil
from pathlib import Path
import os

parser = argparse.ArgumentParser()
parser.add_argument('--name', required=True)
parser.add_argument('--type', required=True, choices=['server', 'cli'], help='Benchmark type: server or cli')
parser.add_argument('--source', required=True)
parser.add_argument('--target', required=True)
parser.add_argument('--description', required=True)
parser.add_argument('--source-desc', default='')
parser.add_argument('--target-desc', default='')
parser.add_argument('--source-build', default='')
parser.add_argument('--source-run', default='')
parser.add_argument('--source-port-env', default='SERVER_PORT', help='Environment variable name for source port (default: SERVER_PORT)')
parser.add_argument('--target-build', default='')
parser.add_argument('--target-run', default='')
parser.add_argument('--target-port-env', default='SERVER_PORT', help='Environment variable name for target port (default: SERVER_PORT)')
args = parser.parse_args()

# Get script directory and root
script_dir = Path(__file__).parent
root_dir = script_dir.parent

dest = root_dir / 'dataset' / args.name
template = root_dir / 'benchmark-skeleton'
shutil.copytree(template, dest)

replacements = {
    '{{BENCHMARK_NAME}}': args.name,
    '{{BENCHMARK_TYPE}}': args.type,
    '{{DESCRIPTION}}': args.description,
    '{{SOURCE_LANG}}': args.source,
    '{{TARGET_LANG}}': args.target,
    '{{SOURCE_DESC}}': args.source_desc,
    '{{TARGET_DESC}}': args.target_desc,
    '{{SOURCE_BUILD}}': args.source_build,
    '{{SOURCE_RUN}}': args.source_run,
    '{{SOURCE_PORT_ENV}}': args.source_port_env,
    '{{TARGET_BUILD}}': args.target_build,
    '{{TARGET_RUN}}': args.target_run,
    '{{TARGET_PORT_ENV}}': args.target_port_env,
    '{{CONTAINER_NAME}}': f'{args.name}-dev',
}

for file_path in dest.rglob('*'):
    if file_path.is_file() and file_path.suffix in ['.yml', '.yaml']:
        content = file_path.read_text()
        for placeholder, value in replacements.items():
            content = content.replace(placeholder, value)
        file_path.write_text(content)

print(f'Created benchmark: {dest}')
