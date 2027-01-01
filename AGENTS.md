# AGENTS.md

How work gets done in this repo. For any agent, human or not.

## Write like a human

Plain sentences. Say the thing once. No AI slop, no filler
phrases, no emoji confetti. This covers docs, commit messages,
PR descriptions and code comments. Comments explain why, not
what. If code needs a comment to say what it does, rewrite the
code.

## Keep code simple

Small functions that do one thing. Standard library first. No
framework for a script. No speculative generality, no dead code,
no TODO without an owner and a reason. Fail loudly. Validate
inputs at the boundary.

## Test, test, test

Never claim something works without running it. Run
`scripts/smoke-test.sh` before every push, and after merges and
conflict fixes too. A green check expires when files change.
After bulk prose edits, re-validate the machine-readable parts
with a real parser. Frontmatter has broken before.

## Verify before claiming

Ground claims in tool output from this session. Copy IDs, dates
and URLs from sources or say you do not know. Reviewer comments
get checked against current code before anything changes.

## Security defaults

Read-only first. No cookies, tokens or passwords by default, and
never in the repo. Audit outside skills before installing them.
Concepts from other projects get rewritten in our words, with
credit in the README. No copied text, no copied prompts.

## Commits and PRs

Commits belong to Smarty. Short imperative summary, then the why
if it is not obvious. No AI trails: no em dashes, no generated-by
footers, no bot co-authors. One PR per concern. Small diffs.
Read your own diff before pushing.

## The video skills come from npm, not from edits here

Shared skills come from ultimate-ai-skills core, pinned exact.
Only muse-video-2 comes from
the universal-video-skills npm package, locked to an exact
version in `package.json`, and `scripts/sync_video.py` copies
them into `skills/` at test and release time. The synced
folders are gitignored. Fix video skills in that repo, publish,
then bump the pin here. Never commit the synced copies: this
repo depends on the package, it does not re-publish its files
as its own.
