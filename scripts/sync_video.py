#!/usr/bin/env python3
"""Refresh the bundled video skills from the npm dependency.

Usage: npm install && python3 scripts/sync_video.py

universal-video-skills is a real npm package, so this pack
depends on it the normal way instead of copying files out of a
git checkout. The dependency is pinned to an exact version in
package.json. This script copies its skills next to ours, flat,
so every video skill is discoverable on its own, and records
what it copied in video-sync.json.

The copy is gitignored. This repo depends on the package, it
does not re-publish its files as its own. Test and release
workflows run this sync so the published package contains
muse-video-2, core sync brings the rest to 73 at the locked version.
"""

import json
import shutil
import sys
from datetime import date
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SOURCE = ROOT / "node_modules" / "universal-video-skills"
SKILLS = ROOT / "skills"
MANIFEST = ROOT / "video-sync.json"


def main():
    package_file = SOURCE / "package.json"
    if not package_file.is_file():
        print("node_modules/universal-video-skills not found. "
              "Run npm install first.", file=sys.stderr)
        return 2
    version = json.loads(package_file.read_text())["version"]
    old = []
    if MANIFEST.is_file():
        old = json.loads(MANIFEST.read_text()).get("skills", [])
    stale = ["assembly-and-delivery","character-consistency","cinematic-direction","dialogue-and-audio","editing-existing-footage","model-adapters","muse-google-veo-web","story-and-shots","video-production","video-prompt-craft","video-qa"]
    for name in set(old) | set(stale):
        target = SKILLS / name
        if target.is_dir():
            shutil.rmtree(target)
    names = []
    for folder in sorted((SOURCE / "skills").iterdir()):
        if folder.name != "muse-video-2":
            continue
        if (folder / "SKILL.md").is_file():
            shutil.copytree(folder, SKILLS / folder.name)
            names.append(folder.name)
    # Keep the old date when nothing changed, so re-running the
    # sync on a later day does not dirty the manifest. The
    # publish check depends on this being deterministic.
    synced = date.today().isoformat()
    if MANIFEST.is_file():
        previous = json.loads(MANIFEST.read_text())
        if previous.get("version") == version and previous.get("skills") == names:
            synced = previous.get("synced", synced)
    manifest = {
        "package": "universal-video-skills",
        "version": version,
        "skills": names,
        "synced": synced,
    }
    MANIFEST.write_text(json.dumps(manifest, indent=2) + "\n")
    print(f"synced {len(names)} video skills from universal-video-skills {version}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
