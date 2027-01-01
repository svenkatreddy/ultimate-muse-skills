# Changelog

## 1.2.0

- Shared skills now come from ultimate-ai-skills core 1.0.0,
  pinned exact and synced at release. This repo keeps the
  Muse layer: ultimate-muse and muse-video-2. 73 total.

## 1.1.0

- Three more from the trending boards: codebase-architecture,
  issue-triage, react-best-practices. 73 skills total.

## 1.0.0

- Thirty-seven more skills chosen from what people actually
  install: planning, documents, building software, growth
  and everyday life. 70 skills total.

- Seven creative studio skills: canvas-design, ui-ux-design,
  threejs-web, gif-maker, web-assets, shadcn-ui and
  web-artifacts. 33 skills total. Remotion stays out on
  licence grounds, HyperFrames covers that job cleanly.

- Six more skills from the categories people actually install:
  human-writing, code-review, debugging, plan-first,
  meeting-actions and data-cleanup. 26 skills total.
- ultimate-muse is now the master skill: one front door that
  routes every ask to the apt skill and holds the rules.
- README tells the story: new skills every day, some rot,
  we curate and pin, the master skill picks from context.
- README cut down to install, things to say, and what is
  inside. Simple enough to read in a minute.
- Video skills are no longer copied into this repo. They are
  locked as an npm dependency and synced in at test and
  release time, so the published package has all 26 skills
  and the repo shows a dependency, not a copy.
- Updates stay reviewed: Dependabot checks weekly for a newer
  universal-video-skills, and scripts/update_video.py pulls
  the latest, syncs and tests in one step. Installs always
  get the audited pin, never a surprise latest.

- Every concept from the original eight tools is now its own
  skill: x-research, web-reach, active-learning, skill-scout,
  prompt-library, skill-manager and skill-doctor, next to the
  router and the twelve video skills. Twenty skills, one
  install, each triggering on its own. The router references
  they replaced are gone.
- README rewritten for the person installing: install first,
  then the sentences you can say, with examples. How it works
  moved to the bottom where maintainers look for it.
- Video skills flattened into `skills/` next to the router, so
  each of the twelve is discoverable and triggers on its own.
  The router now names the apt skill per job instead of sending
  everything through video-production.
- universal-video-skills is now a pinned npm dependency. The
  sync script copies from `node_modules` and records the version
  in `video-sync.json`.
- Publish workflow: version tags publish to npm with provenance
  through trusted publishing, after checking the tag, the
  vendored skills and the smoke test.
- Examples folder with eight worked jobs, each starting with
  the sentence a user would actually say, and the same examples
  in short form in the README.

## 0.1.0 (2026-12-29)

First release.

- `ultimate-muse` router skill with five references: research,
  learning, skill discovery, prompts, skill health.
- The twelve universal-video-skills bundled under `skills/video/`,
  synced from a pinned commit recorded in `SYNC.json`.
- `inventory.py`, `health.py` and `sync_video.py`: small,
  standard library only, read-only where they inspect.
- Smoke test covering inventory counts, health checks on this
  repo and on fixtures with known problems, the sync manifest,
  and skill frontmatter.
