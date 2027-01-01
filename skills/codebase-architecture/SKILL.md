---
name: codebase-architecture
description: Find where a codebase can get deeper and simpler. Use when changes keep hurting, modules feel shallow, or planning a refactor.
---

# Codebase architecture

Good architecture is depth: a lot of behavior behind a small
interface. Shallow modules, where the interface is nearly as
complex as the implementation, are where bugs breed.

## Rules

- Map the pain first: where do changes ripple, where do bugs
  cluster, what does everyone avoid touching.
- Look for seams: places behavior can change without editing
  everything around it. Tests belong at seams.
- Deepen before widening. One module that hides complexity
  beats five that pass it along.
- Delete test: if removing a module moves complexity to its
  callers, it was earning its keep. If complexity vanishes,
  it was decoration.
- Propose in small steps with tests at each step. Big-bang
  rewrites are how working systems die.
