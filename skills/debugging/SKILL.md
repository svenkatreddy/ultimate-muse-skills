---
name: debugging
description: Find the real cause of a bug before changing code. Use when something fails, breaks, or behaves differently than expected.
---

# Debugging

Fixing the symptom is how bugs come back with friends.

## The loop

1. Reproduce it. If you cannot make it fail on demand, you do
   not understand it yet. Write down the exact steps, input
   and environment.
2. Read the error like it matters. The whole message, the
   whole stack, the first failure not the last.
3. Shrink it. Smallest input, fewest steps, one variable at a
   time. Half the cause usually falls out here.
4. Name a hypothesis and test it. Change one thing, observe,
   keep or revert. Random changes that happen to work teach
   nothing.
5. Check what changed recently. The bug usually arrived with
   a commit, a version bump or a config edit.
6. Fix the cause, then add the test that would have caught
   it. Run the tests around it, not just the new one.

## Rules

- Never claim fixed without running the failing case again.
- If the fix needs a workaround, say so and say why. A silent
  workaround becomes load-bearing.
- If you are stuck after honest effort, report what you ruled
  out. That is progress the next person can use.
