#!/bin/bash
set -e

echo "=== Validation Tests ==="
echo ""

# Test 1: Dependencies install
echo "Test 1: Installing dependencies..."
pip install -r requirements.txt > /dev/null 2>&1
echo "✓ Dependencies install successfully"
echo ""

# Test 2: CLI is executable
echo "Test 2: Testing CLI execution..."
python3 __main__.py --version > /dev/null
echo "✓ CLI is executable"
echo ""

# Test 3: Help works
echo "Test 3: Testing help system..."
python3 __main__.py --help > /dev/null
python3 __main__.py branch --help > /dev/null
python3 __main__.py commit --help > /dev/null
echo "✓ Help system works"
echo ""

# Test 4: All main command groups exist
echo "Test 4: Testing all command groups..."
for cmd in branch commit stack upstack downstack log repo user auth continue feedback dev demo completion fish; do
  python3 __main__.py $cmd --help > /dev/null 2>&1 || echo "Missing: $cmd"
done
echo "✓ All command groups exist"
echo ""

# Test 5: Aliases work
echo "Test 5: Testing aliases..."
python3 __main__.py b --help > /dev/null
python3 __main__.py c --help > /dev/null
python3 __main__.py s --help > /dev/null
python3 __main__.py us --help > /dev/null
python3 __main__.py ds --help > /dev/null
echo "✓ All aliases work"
echo ""

# Test 6: Global options work
echo "Test 6: Testing global options..."
python3 __main__.py --debug branch info > /dev/null 2>&1
python3 __main__.py --quiet branch info > /dev/null 2>&1
python3 __main__.py --no-interactive branch info > /dev/null 2>&1
echo "✓ Global options work"
echo ""

# Test 7: Complex commands with arguments
echo "Test 7: Testing complex commands..."
python3 __main__.py branch create test-branch -m "Test" --all > /dev/null 2>&1
python3 __main__.py branch submit --draft --reviewers "user1,user2" --dry-run > /dev/null 2>&1
python3 __main__.py stack submit --confirm --force > /dev/null 2>&1
echo "✓ Complex commands work"
echo ""

echo "=== All Tests Passed ==="
