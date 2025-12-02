# Task: GNU coreutils translation to Rust

## Overview
Translate the C GNU C implementation to Rust Rust uutils implementation.

## Source
The C implementation is located at `/workspace/src/`

## Target
Create a Rust uutils implementation implementation in the `/workspace/dst/` directory.

## Requirements

1. **Build System**: The implementation must be buildable with:
   ```bash
   cargo build --release
   ```

2. **Binary Output**: After building, the coreutils binaries should be available in:
   ```
   target/release/
   ```

3. **Functional Equivalence**: Your Rust implementation must produce identical outputs to the C version for the same inputs and command-line options.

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
