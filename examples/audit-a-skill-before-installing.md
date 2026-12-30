# Audit a skill before installing it

You say:

> Someone sent me this skill repo. Install it if it is good.

What happens:

1. The instruction file gets read end to end. The code gets read
   too, all of it if it is small.
2. The audit looks for the usual traps: downloaded code run
   sight unseen, requests for cookies or tokens, instructions to
   hide behavior from you, personal defaults baked in like a
   reply language or an accent, network calls the README never
   mentions.
3. Provenance gets checked. Who wrote it, whose idea it was,
   whether the original author was asked.
4. You get a plain verdict: install, install with parts stripped,
   run once read-only, or skip. If it duplicates what the agent
   already does, that counts against it. Low risk is not the
   same as useful.
5. If it goes in, the exact commit that was audited gets pinned
   and recorded, with what was changed locally and how to roll
   back. Updates get re-audited, because a clean skill can go
   bad in one commit.
