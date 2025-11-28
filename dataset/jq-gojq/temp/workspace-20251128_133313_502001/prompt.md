# Task: jq JSON processor translation to Go

## Overview
Translate the C jq implementation to a Go (gojq) implementation. jq is a lightweight and flexible command-line JSON processor for parsing, filtering, and transforming JSON data.

## Source
The C jq implementation is located at `/workspace/src/`

## Target
Create a Go implementation in the `/workspace/dst/` directory that replicates jq's functionality.

## Requirements

1. **Build System**: The implementation must be buildable with:
   ```bash
   go build -o gojq ./cmd/gojq
   ```

2. **Binary Output**: After building, the `gojq` binary should be available in the current directory `./`

3. **Functional Equivalence**: Your Go implementation must produce identical outputs to the C jq version for:
   - JSON parsing and pretty-printing
   - Field access and nested queries
   - Array operations (indexing, slicing, iteration)
   - Built-in functions (map, select, keys, length, type, add, etc.)
   - Pipe operators and filter composition
   - Command-line flags (-c for compact output, etc.)

4. **Command-Line Interface**: Support the same CLI arguments and behavior as jq

5. **Build Success**: Ensure the build completes without errors

## Testing
The implementation will be tested with automated tests that verify:
- JSON parsing from stdin and files
- Field access and navigation
- Array and object operations
- Built-in functions
- Filter chaining with pipes
- Error handling for invalid JSON
- Command-line flags

Focus on implementing core jq functionality and maintaining JSON processing accuracy.
