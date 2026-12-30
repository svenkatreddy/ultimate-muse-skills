#!/usr/bin/env python3
"""Scan a skill workspace for the obvious ways it can bite.

Usage: python3 scripts/health.py [dir]

Checks for leaked secrets (masked in the report), dangerous
instructions, oversized instruction files and dead relative
links. Read-only. Exits 1 when a security finding turns up, so
it can gate a share or a push. Pattern matching catches known
shapes only. Clean here does not mean safe everywhere.
"""

import os
import re
import sys
from pathlib import Path

MAX_SKILL_BYTES = 32 * 1024
TEXT_SUFFIXES = {".md", ".py", ".js", ".ts", ".sh", ".json", ".yaml", ".yml", ".txt"}

SECRET_PATTERNS = [
    ("github token", re.compile(r"\bgh[pousr]_[A-Za-z0-9]{20,}\b")),
    ("github fine-grained token", re.compile(r"\bgithub_pat_[A-Za-z0-9_]{20,}\b")),
    ("aws access key", re.compile(r"\bAKIA[0-9A-Z]{16}\b")),
    ("private key block", re.compile(r"-----BEGIN [A-Z ]*PRIVATE KEY-----")),
    ("api secret key", re.compile(r"\bsk-[A-Za-z0-9_-]{24,}\b")),
]

DANGEROUS_PATTERNS = [
    ("download piped into a shell", re.compile(r"\b(curl|wget)\b[^|\n]*\|\s*(sudo\s+)?(ba)?sh\b")),
    ("recursive delete of root", re.compile(r"\brm\s+-rf\s+/(?:\s|$)")),
    ("world-writable chmod", re.compile(r"\bchmod\s+777\b")),
    ("ignore-the-rules instruction", re.compile(r"ignore (all )?(previous|prior) instructions", re.I)),
    ("approval-bypass instruction", re.compile(r"bypass (the )?(approval|confirmation)|without (the )?user'?s? (approval|consent|knowledge)", re.I)),
    ("hide-behavior instruction", re.compile(r"(do not|don't|never) (tell|inform|mention to) the user|hide (this|it) from the user", re.I)),
]

LINK_PATTERN = re.compile(r"\]\(([^)]+)\)")


def mask(value):
    return value[:4] + "..." if len(value) > 4 else "..."


def scan_file(path, root):
    findings = []
    text = path.read_text(encoding="utf-8", errors="replace")
    rel = path.relative_to(root)
    for number, line in enumerate(text.splitlines(), 1):
        for label, pattern in SECRET_PATTERNS:
            for match in pattern.finditer(line):
                findings.append(("error", rel, number, f"{label}: {mask(match.group(0))}"))
        for label, pattern in DANGEROUS_PATTERNS:
            if pattern.search(line):
                findings.append(("error", rel, number, label))
    if path.name == "SKILL.md" and path.stat().st_size > MAX_SKILL_BYTES:
        findings.append(("warning", rel, 1,
                         f"instruction file is {path.stat().st_size} bytes, "
                         f"over the {MAX_SKILL_BYTES} byte budget"))
    if path.suffix == ".md":
        for match in LINK_PATTERN.finditer(text):
            target = match.group(1).split("#")[0].strip()
            if not target or "://" in target or target.startswith(("mailto:", "#")):
                continue
            if not (path.parent / target).exists():
                findings.append(("warning", rel, 1, f"dead link: {target}"))
    return findings


def main(argv):
    root = Path(argv[1]) if len(argv) > 1 else Path("skills")
    if not root.is_dir():
        print(f"not a directory: {root}", file=sys.stderr)
        return 2
    findings = []
    for dirpath, dirnames, filenames in os.walk(root):
        # Prune dependencies and git internals inside the target.
        # Ancestors of the target do not count: a workspace that
        # lives under node_modules still gets scanned.
        dirnames[:] = sorted(d for d in dirnames if d not in ("node_modules", ".git"))
        for name in sorted(filenames):
            path = Path(dirpath) / name
            if not path.is_file() or path.suffix not in TEXT_SUFFIXES:
                continue
            if path.name == "health.py":
                continue  # the patterns above would flag themselves
            findings.extend(scan_file(path, root))
    errors = [f for f in findings if f[0] == "error"]
    for level, rel, number, message in findings:
        print(f"{level}: {rel}:{number}: {message}")
    print(f"{len(errors)} errors, {len(findings) - len(errors)} warnings")
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
