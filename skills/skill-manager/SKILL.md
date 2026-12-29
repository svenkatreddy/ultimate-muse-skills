---
name: skill-manager
description: List what agent skills are installed, what each one ships, and which ones look unused, duplicated or risky. Use when someone asks what skills they have or wants a cleanup.
---

# Skill manager

You cannot manage what you cannot list.

## Inventory

```bash
python3 scripts/inventory.py <skills-folder>
```

Run it against every place skills live: the workspace custom
skills, the home skills folder, any project skills folder. The
report names each skill, its size, whether it ships code, and
whether its description mentions keys, tokens or payment.

Usage is reported as unknown unless there is a real call log.
File timestamps are not usage. Inventing a number would be
worse than saying so.

## Reading the report

- Duplicates: two skills claiming the same job. One of them
  wins triggers by luck. Merge or remove, with the user's yes.
- Code shippers: skills that run scripts deserve a read, the
  way skill-scout audits before install.
- Bloat: a huge instruction file taxes every conversation it
  loads into. Split it or trim it.
- Dead weight: skills for tools no longer used. Flag them.

## Rules

Flagging is a suggestion, never an action taken alone. Nothing
gets deleted, disabled or rewritten without the user saying so.
The inventory is read-only and stays that way.
