Task: Translate the tokei - fast code statistics tool (Rust) to tokei - Go port with identical behavior (Go).

Source: The Rust implementation is located at `/workspace/src/`
Target: Create the Go implementation in the `/workspace/dst/` directory.

Requirements:
1. Build steps:
   - Build: `go build -o tokei .`
2. Run with: `./tokei` (from the `/workspace/dst/` directory)
3. The Go implementation must produce identical CLI behavior and outputs to the Rust version
4. All commands, flags, and options should work the same way
5. Ensure the build succeeds without errors
