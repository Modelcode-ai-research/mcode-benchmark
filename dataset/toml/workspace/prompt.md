Task: Translate the BurntSushi/toml - Go TOML parser with toml-test decoder (Go) to TOML parser in Python with toml-test compatible decoder (Python).

Source: The Go implementation is located at `/workspace/src/`
Target: Create the Python implementation in the `/workspace/dst/` directory.

Requirements:
1. Build steps:
   - Install dependencies: `pip install -e .`
2. Run with: `python3 toml_decoder.py` (from the `/workspace/dst/` directory)
3. The Python implementation must produce identical CLI behavior and outputs to the Go version
4. All commands, flags, and options should work the same way
5. Ensure the build succeeds without errors
