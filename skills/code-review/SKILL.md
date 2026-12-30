---
name: code-review
description: Review a pull request or diff for real problems, verify each finding against the current code, and fix what is valid. Use when asked to check comments, review a PR, or prepare code to merge.
---

# Code review

A review comment is a claim. Check it before you act on it.

## Checking comments

1. Count every thread, with full pagination. Say the count.
   "None yet at check time" is honest. "None" on a fresh PR
   is a guess.
2. Verify each finding against the current code, not the code
   the reviewer saw. Some are already fixed. Some were never
   true.
3. Sort them: valid, partly valid, invalid, duplicate. Fix the
   valid ones. Say plainly why the rest do not hold.
4. Recount after pushing fixes. A fix push can trigger a fresh
   review round, and merging on a stale count is how findings
   slip through.

## Reviewing code yourself

- Read the diff, then the code around it. Bugs live at the
  edges: empty input, big input, the second run, the other
  timezone.
- Check what the change does to security, data and money
  before checking style.
- Tests first. If a claim in the PR description has no test or
  no evidence, it is marketing.
- Small diffs, one concern each. A PR that does five things
  gets reviewed like it does none.
