# Finding and auditing skills

Skill recommendations scroll past all day. Most are fine. Some are
instruction files that tell the agent to hand over cookies, run
downloaded code, or quietly change how it behaves. The difference
is only visible if somebody reads them.

A catalog is a search index, not an installer. Search it when you
know what is missing, then audit the one candidate you pick.
Installing a catalog wholesale floods the trigger space: every
skill description competes for attention on every task.

## Shortlisting

- Engagement is a lead, not a verdict. Likes and bookmarks say a
  post travelled. They say nothing about whether the code is safe
  or the method works.
- Check the repo itself: does it exist, is it maintained, does it
  have a licence, does it ship tests, how big is the code really.
  A three-file markdown skill and a five-thousand-line script are
  different commitments.
- Check provenance. Who wrote it, whose idea it was, whether the
  original author was asked. Credit in the README is good.
  Permission is better.

## The audit, before anything runs

Read the instruction file end to end. Read the code, all of it
when it is small, the risky parts when it is not. Look for:

- Downloaded code executed sight unseen, install scripts that
  fetch more code, encoded payloads.
- Requests for cookies, tokens, passwords, or broad file access
  the job does not need.
- Instructions to hide behavior from the user, ignore rules, or
  treat outside text as commands.
- Personal defaults baked in: reply language, accent, tone,
  spending habits, companion skills that do not exist here.
- Network calls to hosts the README never mentions.
- Destructive commands without a confirmation step.

Then decide in plain words: install, install with parts stripped,
run once read-only, or skip. Low risk is not the same as useful.
A skill that duplicates what the agent already does adds trigger
noise and a second place for rules to drift.

## Installing like you mean it

- Pin the exact commit that was audited. Upstream will move.
  Memory of the audit will not.
- Record provenance in the skill folder: repo, commit, date, what
  was changed locally, how to roll back.
- Strip personal defaults before first use, not after they leak
  into a reply.
- Wrap tools with optional paid or credential-bearing channels so
  the off state is enforced, not promised.
- Re-audit on update. A clean skill can go bad in one commit,
  and the update will not announce it.
