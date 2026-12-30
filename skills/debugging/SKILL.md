---
name: debugging
description: Find the real cause of a bug before changing code. Use when something fails, breaks, or behaves differently than expected.
---

# Debugging

Fixing the symptom is how bugs come back with friends.

## The loop

1. Reproduce it. Write down the exact steps, input and
   environment. Intermittent and race bugs may not fail on
   demand: then gather evidence from logs, traces and
   repeated runs until the pattern shows.
2. Read the error like it matters. The whole message, the
   whole stack, the first failure not the last.
3. Shrink it. Smallest input, fewest steps, one variable at a
   time. Half the cause usually falls out here.
4. Name a hypothesis and test it. Change one thing, observe,
   keep or revert. Random changes that happen to work teach
   nothing.
5. Check what changed recently. The bug usually arrived with
   a commit, a version bump or a config edit.
6. Turn the shrunk reproduction into a test and watch it
   fail on the buggy code. Then fix the cause and run the
   new test with the tests around it.

## Rules

- Never claim fixed without running the failing case again.
- If the fix needs a workaround, say so and say why. A silent
  workaround becomes load-bearing.
- If you are stuck after honest effort, report what you ruled
  out. That is progress the next person can use.
