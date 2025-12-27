Task: Translate the go-jmespath with jpgo CLI (Go) to jmespath.rs with jp CLI (Rust).

Source: The Go implementation is located at `/workspace/src/`
Target: Create the Rust implementation in the `/workspace/dst/` directory.

Requirements:
1. Build steps:
   - Build: `cargo build --release -p jmespath-cli`
2. Run with: `./target/release/jp` (from the `/workspace/dst/` directory)
3. The Rust implementation must produce identical CLI behavior and outputs to the Go version
4. All commands, flags, and options should work the same way
5. Ensure the build succeeds without errors
6. Translate the core logic from the source implementation. External libraries that implement the same functionality are not allowed. Utility libraries (JSON parsing, CLI frameworks, I/O) are permitted.
