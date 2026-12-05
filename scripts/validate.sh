#!/usr/bin/env bash
# Check every skills/*/SKILL.md for valid frontmatter.
set -uo pipefail
ROOT="$(cd "$(dirname "$0")/.." && pwd)"
fail=0
for dir in "$ROOT"/skills/*/; do
  dir="${dir%/}"; folder="$(basename "$dir")"; file="$dir/SKILL.md"
  err() { echo "✗ $folder: $1"; fail=1; }
  [[ -f "$file" ]] || { err "missing SKILL.md"; continue; }
  [[ "$(head -n1 "$file")" == "---" ]] || { err "SKILL.md must start with '---' frontmatter"; continue; }
  fm="$(awk 'NR==1{next} /^---$/{exit} {print}' "$file")"
  name="$(echo "$fm" | sed -n 's/^name:[[:space:]]*//p' | head -n1)"
  desc="$(echo "$fm" | sed -n 's/^description:[[:space:]]*//p' | head -n1)"
  [[ -n "$name" ]] || err "frontmatter missing 'name'"
  [[ -z "$name" || "$name" == "$folder" ]] || err "name '$name' does not match folder '$folder'"
  [[ -z "$name" || "$name" =~ ^[a-z0-9]+(-[a-z0-9]+)*$ ]] || err "name must be kebab-case"
  [[ -n "$desc" ]] || err "frontmatter missing 'description'"
  (( ${#desc} <= 1024 )) || err "description longer than 1024 chars"
  grep -q 'SKILL_NAME\|SKILL_TITLE\|One or two sentences saying' "$file" && err "still contains template placeholders"
done
for f in "$ROOT"/.claude-plugin/*.json; do
  python3 -m json.tool "$f" >/dev/null 2>&1 || { echo "✗ invalid JSON: ${f#$ROOT/}"; fail=1; }
done
# Every skill needs its own marketplace entry, and every entry must point at real skills.
python3 - "$ROOT" <<'PY' || fail=1
import json, os, sys
root = sys.argv[1]
m = json.load(open(os.path.join(root, ".claude-plugin/marketplace.json")))
skills = sorted(d for d in os.listdir(os.path.join(root, "skills")) if os.path.isdir(os.path.join(root, "skills", d)))
names = {p["name"] for p in m["plugins"]}
bad = False
for s in skills:
    if s not in names:
        print(f"✗ {s}: no entry in .claude-plugin/marketplace.json (scripts/new-skill.sh adds one)"); bad = True
for p in m["plugins"]:
    for path in p.get("skills", []):
        if not os.path.isdir(os.path.join(root, path)):
            print(f"✗ marketplace entry '{p['name']}': {path} does not exist"); bad = True
    if "TODO" in p.get("description", ""):
        print(f"✗ marketplace entry '{p['name']}': description still says TODO"); bad = True
sys.exit(1 if bad else 0)
PY
(( fail == 0 )) && echo "✓ all skills valid"
exit $fail
