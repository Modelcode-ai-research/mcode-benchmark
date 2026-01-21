Task: Translate the lz4 - Extremely fast compression algorithm CLI (C) to Rust implementation of lz4 CLI (Rust).

Source: The C implementation is located at `/workspace/src/`
Target: Create the Rust implementation in the `/workspace/dst/` directory.

Requirements:
1. Build steps:
- Build: `cargo build --release && cp target/release/lz4 ./lz4`
2. Run with: `./lz4` (from the `/workspace/dst/` directory)
3. The Rust implementation must produce identical CLI behavior and outputs to the C version
4. All commands, flags, and options should work the same way
5. Ensure the build succeeds without errors