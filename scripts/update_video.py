#!/usr/bin/env python3
"""Pull the latest universal-video-skills and refresh the copy.

Usage: python3 scripts/update_video.py

Checks npm for the newest published version. If it is newer
than the pin in package.json, installs it, syncs the skills
into skills/, and leaves the change ready to review, test and
commit. If the pin is already latest, says so and changes
nothing.

This runs when a maintainer asks, never at install time.
People installing this pack get the audited, pinned copy.
Latest arrives through a reviewed update, not by surprise.
"""

import json
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def version_tuple(version):
    # Plain x.y.z only. Anything fancier is a human decision.
    parts = version.split(".")
    if len(parts) != 3 or not all(p.isdigit() for p in parts):
        raise SystemExit(f"unexpected version shape: {version}")
    return tuple(int(p) for p in parts)


def run(*args):
    print("+", " ".join(args))
    subprocess.run(args, cwd=ROOT, check=True)


def main():
    package = json.loads((ROOT / "package.json").read_text())
    pinned = package["dependencies"]["universal-video-skills"]
    latest = subprocess.run(
        ["npm", "view", "universal-video-skills", "version"],
        cwd=ROOT, capture_output=True, text=True, check=True,
    ).stdout.strip()
    print(f"pinned {pinned}, latest on npm {latest}")
    if version_tuple(latest) <= version_tuple(pinned):
        print("pin is already at or ahead of latest, nothing to do")
        return 0
    run("npm", "install", "--ignore-scripts", "--save-exact",
        f"universal-video-skills@{latest}")
    run(sys.executable, "scripts/sync_core.py")
    run(sys.executable, "scripts/sync_video.py")
    run("npm", "test")
    print(f"updated to {latest}. Review the diff, then commit "
          "package.json, package-lock.json, skills/ and video-sync.json")
    return 0


if __name__ == "__main__":
    sys.exit(main())
