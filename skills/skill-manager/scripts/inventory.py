#!/usr/bin/env python3
"""List installed skills. Read-only.

Usage: python3 scripts/inventory.py [dir ...]

With no arguments it scans ./skills. A skill is a folder with a
SKILL.md in it. The report says what is there, how big it is, and
whether it ships code. It does not guess how often a skill runs.
"""

import json
import sys
from pathlib import Path

CODE_SUFFIXES = {".py", ".js", ".ts", ".sh", ".rb", ".go"}
WATCH_WORDS = ("api key", "apikey", "token", "password", "payment", "cookie")


def read_frontmatter(text):
    """Pull name and description out of a SKILL.md header.

    Deliberately small. Full YAML parsing is not needed to answer
    "what is installed", and a broken header should be reported,
    not crash the scan.
    """
    fields = {}
    if not text.startswith("---"):
        return fields
    for line in text.splitlines()[1:]:
        if line.strip() == "---":
            break
        if ":" in line:
            key, value = line.split(":", 1)
            fields[key.strip()] = value.strip().strip('"')
    return fields


def describe_skill(folder):
    skill_file = folder / "SKILL.md"
    text = skill_file.read_text(encoding="utf-8", errors="replace")
    fields = read_frontmatter(text)
    files = [p for p in folder.rglob("*") if p.is_file()]
    lowered = text.lower()
    return {
        "name": fields.get("name", folder.name),
        "path": str(folder),
        "description": fields.get("description", ""),
        "skill_md_bytes": skill_file.stat().st_size,
        "files": len(files),
        "ships_code": any(p.suffix in CODE_SUFFIXES for p in files),
        "mentions_secrets_or_payment": any(w in lowered for w in WATCH_WORDS),
        "usage": "unknown",
    }


def find_skills(root):
    if (root / "SKILL.md").is_file():
        return [root]
    return sorted(p.parent for p in root.rglob("SKILL.md"))


def main(argv):
    roots = [Path(a) for a in argv[1:]] or [Path("skills")]
    skills = []
    for root in roots:
        if not root.is_dir():
            print(f"not a directory: {root}", file=sys.stderr)
            return 2
        skills.extend(describe_skill(folder) for folder in find_skills(root))
    print(json.dumps({"count": len(skills), "skills": skills}, indent=2))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
