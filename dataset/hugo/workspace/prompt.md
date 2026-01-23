Task: Translate the Go Hugo - fast static site generator written in Go (Go) to Rust Zola-compatible static site generator in Rust (Rust).

Source: The Go implementation is located at `/workspace/src/`
Target: Create the Rust implementation in the `/workspace/dst/` directory.

Requirements:
1. Build steps:
- Build: `cd dst && cargo build --release`
2. Run with: `./target/release/hugo` (from the `/workspace/dst/` directory)
3. The Rust implementation must produce identical CLI behavior and outputs to the Go version
4. All commands, flags, and options should work the same way
5. Ensure the build succeeds without errors

Key Hugo CLI commands to support:
- `hugo` - Build the site (main command)
- `hugo new` - Create new content
- `hugo server` - Start development server
- `hugo version` - Show version info
- `hugo config` - Print site configuration
- `hugo list` - List various types of content

The implementation should:
- Read content from `content/` directory (Markdown files)
- Read templates from `layouts/` directory
- Read configuration from `hugo.toml`, `hugo.yaml`, or `hugo.json`
- Output generated static site to `public/` directory

