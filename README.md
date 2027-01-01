# ultimate-muse-skills

**Install once. Then just ask.**

73 curated skills and one master skill that picks the right
one from context. Research, writing, design, code, video,
planning, documents and everyday work, plus the good sense
to check before installing anything.

Other packs brag about thousands of skills nobody read. We
would rather ship 73 we actually checked: no cookies, no
funnels, no copied prompts, versions pinned, updates
reviewed before they reach you.

Website: https://ultimate-muse-skills.vercel.app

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

You do not pick a skill. Say what you want, the master skill
routes it. A few real asks:

**Research**
- "Check this post out. Anything worth stealing?"
- "What are people saying about this launch on Reddit,
  GitHub and X? Links, not vibes."
- "Read this repo properly. Is it safe to install, and is
  the licence actually what the README claims?"

**Skills, handled for you**
- "Someone sent me this skill. Install it if it is good,
  tell me why if it is not."
- "Find me a skill for invoices. Check it before you
  suggest it."
- "What skills do I have installed? Anything stale or
  risky?"
- "Health-check my setup. Read-only, change nothing."

**Writing**
- "Rewrite this so it sounds like a person wrote it. Keep
  my meaning, cut the slop."
- "Draft the reply, plain and human. No corporate voice."

**Coding**
- "Plan this feature first. Push back if the scope is
  silly."
- "Check the review comments on this PR. Fix the valid
  ones, prove the rest wrong."
- "This export fails every Friday. Find the real cause,
  not a workaround."

**Everyday work**
- "Turn these meeting notes into decisions and actions
  with owners and dates."
- "Clean this spreadsheet. Keep the original, tell me
  every row you changed and why."

**Video**
- "Make a 30 second vertical clip. A courier crosses a
  night market in the rain, neon reflections, no dialogue."
- "Same character as last time, new scene. Keep her face
  and outfit identical."
- "Check this cut frame by frame. Anything broken before
  I publish?"

**Learning**
- "I keep getting stuck on this kind of problem. Learn the
  method, then teach it back to me simply."

Full worked examples, with what happens next, are in
`examples/`.

## What is inside

73 skills in ten groups:

- **Research**: x-research, web-reach, active-learning
- **Work**: human-writing, plan-first, meeting-actions,
  data-cleanup, prompt-library
- **Code**: code-review, debugging
- **Design**: canvas-design, ui-ux-design, threejs-web,
  gif-maker, web-assets, shadcn-ui, web-artifacts
- **Planning**: planning-interview, spec-and-tickets, handoff,
  brainstorming, decision-making
- **Documents**: pdf-toolkit, slide-deck, spreadsheet-builder,
  fact-check, research-report, translation, summarizer
- **Building**: test-driven-development, browser-testing,
  docs-context, git-workflow, api-design, database-design,
  security-review, performance-tuning, accessibility-check,
  mcp-builder
- **Growth and life**: seo-audit, analytics-setup,
  marketing-copy, social-content, email-writing, resume-builder,
  interview-prep, study-tutor, meal-planning, travel-planning,
  budget-planning, image-prompting, logo-design, algorithmic-art
- **Skills**: skill-scout, skill-manager, skill-doctor,
  skill-creator
- **Video**: eleven skills from story to export, including
  muse-video-2, plus ten shared video skills from core

Plus `ultimate-muse`, the master skill that ties them together.

## The rules

Read-only first. No cookies by default. Audit before install.
Say what failed. Write like a human. Test before claiming.

## For maintainers

Video skills are not copied into this repo. They come from
the universal-video-skills npm package, locked to an exact
version in `package.json`, and get synced in at test and
release time. The published package contains all 73 skills.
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
