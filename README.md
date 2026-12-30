# ultimate-muse-skills

Install once, then just ask.

One master skill that gives your agent research, writing,
coding help, planning, meetings, data cleanup, video making,
and the good sense to check before it installs anything.

## Why this exists

Every day a new skill shows up. Some are great. Some are a
marketing funnel with a SKILL.md attached. Some ask for your
cookies. Some were good last month and quietly went bad, or
just stopped being maintained. Keeping up is a job by itself,
and most people did not sign up for it.

So we do that job. We curate the skills in this pack: read
them, cut the bad parts, pin the versions, and decide what
gets added, updated or removed. When something better shows
up, it goes through review before it reaches you. When
something rots, it comes out.

You install once. After that you just ask for what you want,
and the master skill picks the right skill for the job from
context. Research a post, clean a spreadsheet, fix a PR,
make a clip. You do not need to know which skill does what,
or whether it is still safe this week. That part is on us.

## Install

```bash
npx skills add svenkatreddy/ultimate-muse-skills
```

That is it. No accounts, no cookies, no config.

## Try saying

- "Check this post out. Anything worth stealing?"
- "What are people saying about this on Reddit and GitHub?"
- "Someone sent me this skill. Install it if it is good."
- "Rewrite this so it sounds like a person wrote it."
- "Check the comments on this PR and fix the valid ones."
- "This export keeps failing. Figure out why."
- "Turn these meeting notes into actions with owners."
- "Clean this spreadsheet and tell me what changed."
- "Make a 30 second vertical clip. A courier crosses a night
  market in the rain."
- "What skills do I have installed? Anything risky?"

You do not pick a skill. The master skill routes your ask to
the right one. Full examples in `examples/`.

## What is inside

26 skills in four groups:

- **Research**: x-research, web-reach, active-learning
- **Work**: human-writing, plan-first, meeting-actions,
  data-cleanup, prompt-library
- **Code**: code-review, debugging
- **Skills**: skill-scout, skill-manager, skill-doctor
- **Video**: twelve skills from story to export, including
  muse-video-2 and Veo through Google Flow

Plus `ultimate-muse`, the master skill that ties them together.

## The rules

Read-only first. No cookies by default. Audit before install.
Say what failed. Write like a human. Test before claiming.

## For maintainers

Video skills are not copied into this repo. They come from
the universal-video-skills npm package, locked to an exact
version in `package.json`, and get synced in at test and
release time. The published package contains all 26 skills.
Dependabot checks weekly for a newer version and opens a PR.
To update by hand, run `python3 scripts/update_video.py`.
Review the version bump before merging. Installs always get
the audited pin, never a surprise latest.

Releases publish to npm from a version tag through trusted
publishing. Run tests with `npm test`.

## Acknowledgments

Community skill projects proved these needs were real:
login-free X reading, cross-platform research, active
learning, skill scouting, prompt libraries, video prompt
craft, skill management and workspace health checks. This pack
rewrites the concepts in its own words and cuts what did not
survive an audit.

## License

MIT. See `LICENSE`.
