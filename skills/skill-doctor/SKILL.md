---
name: skill-doctor
description: Scan installed skills and agent workspaces for leaked secrets, dangerous instructions, oversized files and dead links. Use before sharing a workspace, after installing new skills, or when something feels off.
---

# Skill doctor

Skills run with the user's trust. Check what is actually in
them.

## The scan

```bash
python3 skills/skill-doctor/scripts/health.py <folder>
```

Run it from the pack root, or use the path where this skill is
installed. The script sits in this skill's own `scripts/`
folder.

It looks for:

- Leaked secrets: token and key shapes in text files, masked in
  the report so the scan does not spread what it found.
- Dangerous instructions: download-and-run patterns, approval
  bypasses, instructions to hide behavior from the user.
- Oversized instruction files that tax every conversation.
- Dead links to files that do not exist.

A security finding fails the run, exit code and all, no matter
how tidy everything else is. Warnings are for the user to judge.

## Honest limits

The scan catches known secret shapes and known bad patterns. A
clean result does not prove a workspace is safe to share, and
it must never be reported that way. It is a smoke alarm, not a
fire inspection.

## Rules

Read-only. The doctor diagnoses, the user decides. Nothing gets
deleted, edited or quarantined by the scan. When a real secret
is found, the advice is rotate it first, then clean the file.
Deleting the line does not un-leak the secret.
