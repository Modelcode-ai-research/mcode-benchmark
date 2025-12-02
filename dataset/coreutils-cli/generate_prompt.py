#!/usr/bin/env python3
import yaml

with open('benchmark.yml') as f:
    config = yaml.safe_load(f)

benchmark_name = config['benchmark']['name']
benchmark_desc = config['benchmark']['description']
source_lang = config['source']['language'].upper()
source_desc = config['source']['description']
target_lang = config['destination']['language'].capitalize()
target_desc = config['destination']['description']
build_cmd = config['destination']['build_cmd']
binary_dir = config['destination'].get('binary_dir', '.')

prompt = f"""# Task: {benchmark_desc}

## Overview
Translate the {source_lang} {source_desc} to {target_lang} {target_desc}.

## Source
The {source_lang} implementation is located at `/workspace/src/`

## Target
Create a {target_desc} implementation in the `/workspace/dst/` directory.

## Requirements

1. **Build System**: The implementation must be buildable with:
   ```bash
   {build_cmd}
   ```

2. **Binary Output**: After building, the coreutils binaries should be available in:
   ```
   {binary_dir}/
   ```

3. **Functional Equivalence**: Your {target_lang} implementation must produce identical outputs to the {source_lang} version for the same inputs and command-line options.

4. **All Utilities**: Translate ALL coreutils programs, not just individual utilities.

5. **Build Success**: Ensure the build completes without errors.

## Testing
The implementation will be tested with automated tests that verify:
- Command-line argument parsing
- File I/O operations
- Standard input/output handling
- Exit codes
- Error messages

Focus on core functionality and POSIX compliance.
"""

with open('workspace/prompt.md', 'w') as f:
    f.write(prompt)
