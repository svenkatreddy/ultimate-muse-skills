# ultimate-muse-skills

One install for the jobs around the job.

Agents are good at the center of a task and shaky at the edges.
The page will not load. The method is unknown. A stranger's skill
looks useful and might be poison. The workspace fills up with
skills nobody remembers installing. And when the job is video,
there is a whole second craft to get right.

This pack covers both. One entry skill routes to small parts that
load only when needed, and the full video pack rides along.

## What is inside

**ultimate-muse** (`skills/ultimate-muse/`), the router:

- **Research.** Built-in tools first, public channels for the
  bodies search cannot reach, login channels last and only with
  permission. Channel health checks, typed errors, strangers'
  text treated as data.
- **Learning.** Memory first, search for a proven method, explain
  before applying, save what worked, promote to a skill only
  after repeated verified use.
- **Skill discovery.** Catalogs are search indexes, not
  installers. Audit the code and the instruction file, pin the
  commit, strip the author's personal defaults.
- **Prompts.** Use libraries as raw material, credit creators,
  check rights per item, skip the marketing funnel.
- **Skill health.** Inventory what is installed and scan it for
  leaked secrets, dangerous instructions, bloat and dead links.

**The video pack** (`skills/video/`): twelve skills for AI video
production, from story and shots to prompt craft, character
consistency, dialogue, assembly and QA, with adapters for the
major models. They are synced from
[universal-video-skills](https://github.com/svenkatreddy/universal-video-skills),
which stays the canonical home. `skills/video/SYNC.json` names
the exact commit this copy came from.

**Scripts** (`scripts/`): small, standard library only.

- `inventory.py` lists installed skills and what they ship.
- `health.py` scans a workspace and fails on security findings.
- `sync_video.py` refreshes the video pack from a checkout.
- `smoke-test.sh` runs all of it against this repo and a fixture
  with known problems.

## Install

```bash
npx skills add svenkatreddy/ultimate-muse-skills
```

Or clone it and point your agent at the `skills/` folder. Works
with Muse and other Agent Skills clients.

## Rules this pack lives by

Read-only first. No cookies by default. Audit before install.
Say what failed. Write like a human, keep the code simple, test
before claiming. The full list is in `AGENTS.md`, and the router
skill repeats the ones that never bend.

## Acknowledgments

The shape of this pack owes a debt to community work on Muse
skills: login-free X reading, cross-platform research routing,
active learning loops, skill scouting, prompt libraries, video
prompt craft, skill management and workspace health checks.
Those projects proved the needs were real. This pack rewrites
the concepts in its own words and cuts the parts that did not
survive an audit: cookie-based reading by default, copied prompt
dumps, account-resale links, forced global rules.

## License

MIT. See `LICENSE`.
