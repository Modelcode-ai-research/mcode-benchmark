---
description: Review all experiments in a folder with parallel subagents
argument-hint: <experiments-folder>
---

For each benchmark repo in `$ARGUMENTS`, spawn an experiment-reviewer subagent in parallel to review it and write a review.md file.

After all subagents complete, write a summary table to `$ARGUMENTS/reviews_summary.md` with all results.
