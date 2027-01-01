#!/bin/bash
# Smoke test. Runs the scripts against this repo and against a
# throwaway fixture with known problems in it.
set -euo pipefail

ROOT="$(cd "$(dirname "$0")/.." && pwd)"
TMP="$(mktemp -d)"
trap 'rm -rf "$TMP"' EXIT

pass() { echo "PASS: $1"; }
fail() { echo "FAIL: $1"; exit 1; }

echo "== 1. inventory counts every skill =="
python3 "$ROOT/skills/skill-manager/scripts/inventory.py" "$ROOT/skills" > "$TMP/inventory.json"
python3 - "$TMP/inventory.json" <<'PY' || fail "inventory count"
import json, sys
data = json.load(open(sys.argv[1]))
names = {s["name"] for s in data["skills"]}
assert data["count"] == 73, data["count"]
assert {"ultimate-muse","x-research","web-reach","active-learning","skill-scout","prompt-library","skill-manager","skill-doctor","video-production"} <= names, names
PY
pass "inventory"

echo "== 2. health check is clean on this repo =="
python3 "$ROOT/skills/skill-doctor/scripts/health.py" "$ROOT" > "$TMP/health.txt" || fail "health on repo"
grep -q "^0 errors" "$TMP/health.txt" || fail "health errors on repo"
pass "health clean"

echo "== 3. health check catches a planted secret =="
mkdir -p "$TMP/bad"
printf 'token = "ghp_%s"\n' "$(printf 'a%.0s' $(seq 1 30))" > "$TMP/bad/notes.md"
if python3 "$ROOT/skills/skill-doctor/scripts/health.py" "$TMP/bad" > "$TMP/bad.txt"; then
  fail "health missed the secret"
fi
grep -q "github token: ghp_..." "$TMP/bad.txt" || fail "secret not masked in report"
pass "health catches secret"

echo "== 4. health check catches a dead link =="
mkdir -p "$TMP/dead"
printf '[gone](missing.md)\n' > "$TMP/dead/page.md"
python3 "$ROOT/skills/skill-doctor/scripts/health.py" "$TMP/dead" > "$TMP/dead.txt"
grep -q "dead link: missing.md" "$TMP/dead.txt" || fail "dead link not reported"
pass "health catches dead link"

echo "== 5. sync manifest matches the pinned dependency =="
python3 - "$ROOT" <<'PY' || fail "sync manifest"
import json, pathlib, sys
root = pathlib.Path(sys.argv[1])
manifest = json.load(open(root / "video-sync.json"))
package = json.load(open(root / "package.json"))
assert manifest["package"] == "universal-video-skills", manifest
assert manifest["version"] == package["dependencies"]["universal-video-skills"], manifest
assert manifest["skills"] == ["muse-video-2"], manifest
for name in manifest["skills"]:
    assert (root / "skills" / name / "SKILL.md").is_file(), name
PY
pass "sync manifest"

echo "== 6. every SKILL.md has a name and description =="
python3 - "$ROOT" <<'PY' || fail "frontmatter"
import pathlib, sys
root = pathlib.Path(sys.argv[1])
for skill in root.rglob("SKILL.md"):
    text = skill.read_text(encoding="utf-8")
    assert text.startswith("---"), skill
    assert "\nname:" in text and "\ndescription:" in text, skill
print("frontmatter ok")
PY
pass "frontmatter"

echo "ALL SMOKE TESTS PASSED"
