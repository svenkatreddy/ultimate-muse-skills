---
name: react-best-practices
description: Build React that stays fast and simple. Use for components, data fetching, performance and structure decisions.
---

# React best practices

Most React slowness is self-inflicted: waterfalls, re-renders,
and bundles carrying the kitchen sink.

## Rules

- Fetch in parallel, never in waterfalls. Start independent
  requests together, render as data lands.
- Server components by default where the framework supports
  them, client components only where interaction lives.
- State as low as it can go. Lift only what siblings share.
  Derive instead of syncing with effects.
- Memoize after measuring. A profiler trace beats a guess,
  and most re-renders are cheap.
- Bundle budget: lazy-load heavy routes and editors, check
  what a new dependency costs before adding it.
- Keys stable, lists virtualized when long, images sized.
  The boring stuff is the performance work.
