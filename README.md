# ultimate-muse-skills

Install once. Then just ask.

Twenty skills for Muse and other agents, in one install:
research, learning, skill safety, prompts, and the full video
pack. You do not pick skills. You say what you want done, and
the apt skill picks itself up.

## Install

```bash
npx skills add svenkatreddy/ultimate-muse-skills
```

That is the whole setup. No accounts, no cookies, no config.

## Then ask for things

> "Check this post out. Anything worth stealing for our repo?"
> `https://x.com/<handle>/status/<post-id>`

The post and its comments get read through public channels,
without logging in, and if a channel is blocked you hear that
plainly instead of getting a guess. Every
tool it names gets checked on its own: licence, last commit,
what the code does. You get a verdict per item. Use it, borrow
the concept, or skip it.
([example](examples/research-an-x-post.md))

> "What are people saying about this library on Reddit, YouTube
> and GitHub?"

One research job across all of them, safest channel first, with
dates checked. Old advice gets flagged as old.
([example](examples/research-across-platforms.md))

> "Someone sent me this skill repo. Install it if it is good."

The instruction file and the code get read before anything
runs. Cookies, tokens, hidden behavior and baked-in personal
defaults all count against it. If it goes in, the audited
commit gets pinned.
([example](examples/audit-a-skill-before-installing.md))

> "Find me a skill for turning meetings into action items."

Candidates get found, then audited the same way, and checked
against what your agent already does. Popularity alone never
wins.
([example](examples/find-a-skill.md))

> "The export keeps failing and I have never done this before."

Memory first, then a proven method, explained before it gets
applied, tried small, and saved so the same wall never costs
twice.
([example](examples/get-unstuck-and-remember-it.md))

> "What skills do I actually have installed? Anything risky?"

One skill lists them. Another scans for leaked secrets and
dangerous instructions, masked in the report. Nothing gets
deleted without your say-so.
([example](examples/health-check-your-skills.md))

> "Make a 30 second vertical clip. A courier crosses a night
> market in the rain."

The video skills split the job: story, camera, character,
prompt, QA, assembly. The ones the job needs, not all twelve.
([example](examples/make-a-video.md))

> "This repo has 132 ready-made prompts. Grab the good ones."

The structure gets borrowed, the text does not. Creators get
credited, the marketing funnel gets left alone.
([example](examples/use-a-prompt-library.md))

More in `examples/`. Every example starts with the sentence you
would actually say.

## What you get

| Skill | Ask it for |
| --- | --- |
| ultimate-muse | Anything vague. It routes to the apt skill. |
| x-research | X posts and threads, read without an account |
| web-reach | Research across GitHub, YouTube, Reddit, feeds, web |
| active-learning | Getting unstuck on something new |
| skill-scout | Finding skills, auditing them before install |
| prompt-library | Prompt collections, used without copying |
| skill-manager | What is installed, what overlaps |
| skill-doctor | Leaked secrets, dangerous instructions, bloat |
| video-production | A whole video job, start to finish |
| story-and-shots | Beats and shot lists |
| cinematic-direction | Camera, lighting, blocking |
| video-prompt-craft | Writing the generation prompt |
| character-consistency | Same character across shots |
| dialogue-and-audio | Dialogue, voice, music, subtitles |
| model-adapters | Which video model, what it costs |
| muse-video-2 | Muse Video 2 jobs |
| muse-google-veo-web | Veo through Google Flow |
| editing-existing-footage | Cutting footage you already have |
| video-qa | Whether a clip is good enough to ship |
| assembly-and-delivery | Stitching and exporting the final cut |

## The short version of the rules

Read-only first. No cookies by default. Audit before install.
Say what failed. Write like a human, keep the code simple, test
before claiming.

## For maintainers

The twelve video skills come from
[universal-video-skills](https://github.com/svenkatreddy/universal-video-skills)
on npm, pinned to an exact version in `package.json`.
`npm install` then `python3 scripts/sync_video.py` refreshes
the copies in `skills/` and records the version in
`video-sync.json`. Do not edit the copies here.

Releases publish to npm from a version tag. Bump the version,
merge to main, tag it, push the tag. The workflow checks the
tag, the vendored skills and the smoke test, then publishes
with provenance through trusted publishing.

Run the tests with `npm test`.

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
