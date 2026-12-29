#!/usr/bin/env python3
"""Sync the bundled video skills from a universal-video-skills checkout.

Usage: python3 scripts/sync_video.py <path-to-checkout>

The video skills live in their own repo and keep their own
releases. This pack carries a copy so one install gets
everything. Copying by hand is how the two drift apart, so the
copy happens here, from a named checkout, and the commit it came
from lands in skills/video/SYNC.json.
"""

import json
import shutil
import subprocess
import sys
from datetime import date
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
TARGET = ROOT / "skills" / "video"


def git_head(checkout):
    result = subprocess.run(
        ["git", "-C", str(checkout), "rev-parse", "HEAD"],
        capture_output=True, text=True)
    if result.returncode != 0:
        raise SystemExit(f"cannot read git HEAD in {checkout}: {result.stderr.strip()}")
    return result.stdout.strip()


def main(argv):
    if len(argv) != 2:
        print(__doc__.strip(), file=sys.stderr)
        return 2
    source = Path(argv[1]) / "skills"
    if not source.is_dir():
        print(f"no skills folder in {argv[1]}", file=sys.stderr)
        return 2
    commit = git_head(Path(argv[1]))
    if TARGET.exists():
        shutil.rmtree(TARGET)
    shutil.copytree(source, TARGET)
    manifest = {
        "source": "https://github.com/svenkatreddy/universal-video-skills",
        "commit": commit,
        "synced": date.today().isoformat(),
    }
    (TARGET / "SYNC.json").write_text(json.dumps(manifest, indent=2) + "\n")
    count = len(list(TARGET.rglob("SKILL.md")))
    print(f"synced {count} video skills from {commit[:7]}")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
