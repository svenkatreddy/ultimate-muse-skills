---
name: code-review
description: Review a pull request or diff for real problems and verify each finding against the current code. Fix valid findings only when the user asks for fixes. Use when asked to check comments, review a PR, or prepare code to merge.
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
3. Sort them: valid, partly valid, invalid, duplicate. When
   the user asked for fixes, fix the valid ones and the valid
   part of partly valid ones. Say plainly which part does not
   hold. A review-only ask changes nothing.
4. Recount after pushing fixes. A fix push can trigger a fresh
   review round, and merging on a stale count is how findings
   slip through.

## Reviewing code yourself

- Read the diff, then the code around it. Bugs live at the
  edges: empty input, big input, the second run, the other
  timezone.
- Check what the change does to security, data and money
  before checking style.
- Tests first. A claim in the PR description with no test and
  no other evidence is unverified. Say so, do not repeat it
  as fact. Documentation changes may not need tests.
- Small diffs, one concern each. When a PR does five things,
  ask for smaller diffs and still review each concern on its
  own. Broad is not a reason to skip.
