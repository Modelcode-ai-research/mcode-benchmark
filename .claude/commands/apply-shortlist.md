---
name: apply-shortlist
description: Add repos from a shortlist file by running /add-benchmark on each URL.
argument-hint: "<path-to-shortlist.txt>"
allowed-tools: Read, Write
---

## Input
Shortlist path: $ARGUMENTS

## Task (PHASE B: add)
1) Read the shortlist file at `$ARGUMENTS`.
2) For each non-empty line (a repo URL):
   - Run `/add-benchmark <URL>`.
3) Output a summary:
   - Added OK
   - Already present / skipped
   - Errors
4) Write a log to: `.claude/scan-candidates/applied-${CLAUDE_SESSION_ID}.md`