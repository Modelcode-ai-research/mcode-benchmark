#!/usr/bin/env python3
import yaml

with open('benchmark.yml') as f:
    config = yaml.safe_load(f)

source_lang = config['source']['language'].capitalize()
source_desc = config['source']['description']
target_lang = config['destination']['language'].capitalize()
target_desc = config['destination']['description']
build_cmd = config['destination']['build_cmd']
run_cmd = config['destination']['run_cmd']
port_env_var = config['destination']['port_env_var']

prompt = f"""Task: Translate the {source_lang} {source_desc} API to {target_lang} {target_desc}.

Source: The {source_lang} implementation is located at `/workspace/src/`
Target: Create a {target_desc} implementation in the `/workspace/dst/` directory with all necessary files.

Requirements:
1. Must be buildable with: `{build_cmd}`
2. Must be runnable with: `{run_cmd}`
3. The application must read the port from the {port_env_var} environment variable
4. The {target_lang} implementation must produce identical outputs to the {source_lang} version for the same inputs
5. Ensure the build succeeds without errors
"""

with open('workspace/prompt.md', 'w') as f:
    f.write(prompt)
