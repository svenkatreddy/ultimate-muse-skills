#!/usr/bin/env python3
"""Sync shared skills from pinned ultimate-ai-skills core.

Core is source of truth. This repo keeps only Muse layer:
ultimate-muse master, muse-video-2 from universal-video-skills.
Synced folders gitignored, copied at test and release time.
"""
import json, shutil, sys
from datetime import date
from pathlib import Path
ROOT=Path(__file__).resolve().parent.parent
SOURCE=ROOT/"node_modules"/"ultimate-ai-skills"
SKILLS=ROOT/"skills"; MANIFEST=ROOT/"core-sync.json"
def main():
    pf=SOURCE/"package.json"
    if not pf.is_file():
        print("Run npm install first",file=sys.stderr); return 2
    version=json.loads(pf.read_text())["version"]
    old=json.loads(MANIFEST.read_text()).get("skills",[]) if MANIFEST.is_file() else []
    for n in old:
        t=SKILLS/n
        if t.is_dir(): shutil.rmtree(t)
    names=[]
    for f in sorted((SOURCE/"skills").iterdir()):
        if (f/"SKILL.md").is_file():
            if (SKILLS/f.name).exists(): shutil.rmtree(SKILLS/f.name)
            shutil.copytree(f,SKILLS/f.name); names.append(f.name)
    synced=date.today().isoformat()
    if MANIFEST.is_file():
        prev=json.loads(MANIFEST.read_text())
        if prev.get("version")==version and prev.get("skills")==names: synced=prev.get("synced",synced)
    MANIFEST.write_text(json.dumps({"package":"ultimate-ai-skills","version":version,"skills":names,"synced":synced},indent=2)+"\n")
    print(f"synced {len(names)} core skills from ultimate-ai-skills {version}")
    return 0
if __name__=="__main__": sys.exit(main())
