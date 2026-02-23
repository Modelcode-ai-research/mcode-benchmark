---
name: scan-candidates
description: Search GitHub for candidate repos and run /evaluate-benchmark on each; output accepted list for approval.
argument-hint: "[github-search-query]"
allowed-tools: Bash(gh:*), Bash(bash:*), Read, Write
---

## Inputs
GitHub search query (optional): $ARGUMENTS

## Candidate discovery (runs BEFORE Claude sees this prompt)
TSV: url <TAB> stars <TAB> updatedAt <TAB> fullName <TAB> description

CANDIDATES:
!`bash -lc '
  set -euo pipefail
  QUERY="${ARGUMENTS:-}"
  if [ -z "$QUERY" ]; then
    QUERY="topic:YOUR_TOPIC stars:>50 pushed:>2025-01-01 archived:false"
  fi

  gh search repos "$QUERY" \
    --limit 30 \
    --json url,stargazersCount,updatedAt,fullName,description \
    --jq ".[] | [ .url, (.stargazersCount|tostring), .updatedAt, .fullName, (.description//\"\") ] | @tsv"
'`

## Task (PHASE A: review-only)
1) Parse the TSV under CANDIDATES.
2) For each repo URL:
   - Run `/evaluate-benchmark <URL>`.
   - Classify into ACCEPT / REJECT / ERROR, capturing a short reason.
3) Output to the chat:
   - A numbered **ACCEPTED SHORTLIST** (URLs + 1-line rationale)
   - Rejected count + top reasons (brief)
4) Persist artifacts:
   - Write accepted URLs (one per line) to: `.claude/scan-candidates/shortlist-${CLAUDE_SESSION_ID}.txt`
   - Write full report to: `.claude/scan-candidates/report-${CLAUDE_SESSION_ID}.md`
5) STOP. Do NOT run `/add-benchmark`.
6) At the end, tell the user to run:
   `/apply-shortlist .claude/scan-candidates/shortlist-${CLAUDE_SESSION_ID}.txt`
   once they approve.