Task: Translate the C++ ledger - double-entry accounting system with command-line reporting interface (Cpp) to Ruby ledger - double-entry accounting system (Ruby).

Source: The Cpp implementation is located at `/workspace/src/`
Target: Create the Ruby implementation in the `/workspace/dst/` directory.

Requirements:
1. Build steps:
- Install dependencies: `cd dst && bundle install --path vendor/bundle || true`
2. Run with: `ruby dst/ledger.rb` (from the `/workspace/dst/` directory)
3. The Ruby implementation must produce identical CLI behavior and outputs to the Cpp version
4. All commands, flags, and options should work the same way
5. Ensure the build succeeds without errors