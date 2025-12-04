Task: Translate the jq - lightweight command-line JSON processor (C) to gojq - pure Go implementation of jq (Go).

Source: The C implementation is located at `/workspace/src/`
Target: Create the Go implementation in the `/workspace/dst/` directory.

Requirements:
1. Build steps:
   - Install dependencies: `go mod download`
   - Build: `go build -o gojq ./cmd/gojq`
2. Run with: `./gojq` (from the `/workspace/dst/` directory)
3. The Go implementation must produce identical CLI behavior and outputs to the C version
4. All commands, flags, and options should work the same way
5. Ensure the build succeeds without errors
