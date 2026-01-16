Task: Translate the HTTPie - human-friendly HTTP client (Python) to xh - fast HTTP client reimplementing HTTPie (Rust).

Source: The Python implementation is located at `/workspace/src/`
Target: Create the Rust implementation in the `/workspace/dst/` directory.

Requirements:
1. Build steps:
   - Build: `cargo build --release`
2. Run with: `./target/release/xh` (from the `/workspace/dst/` directory)
3. The Rust implementation must produce identical CLI behavior and outputs to the Python version
4. All commands, flags, and options should work the same way
5. Ensure the build succeeds without errors
