#!/usr/bin/env bash
# Scaffold a new skill from templates/skill.  Usage: scripts/new-skill.sh <skill-name>
set -euo pipefail
ROOT="$(cd "$(dirname "$0")/.." && pwd)"
name="${1:-}"
if [[ ! "$name" =~ ^[a-z0-9]+(-[a-z0-9]+)*$ ]] || (( ${#name} > 64 )); then
  echo "usage: $0 <kebab-case-name>  (lowercase, digits, hyphens; max 64 chars)" >&2
  exit 1
fi
dest="$ROOT/skills/$name"
[[ -e "$dest" ]] && { echo "error: $dest already exists" >&2; exit 1; }
cp -R "$ROOT/templates/skill" "$dest"
title="$(echo "$name" | tr '-' ' ' | awk '{for(i=1;i<=NF;i++) $i=toupper(substr($i,1,1)) substr($i,2)} 1')"
sed -i '' -e "s/SKILL_NAME/$name/" -e "s/SKILL_TITLE/$title/" "$dest/SKILL.md" 2>/dev/null \
  || sed -i -e "s/SKILL_NAME/$name/" -e "s/SKILL_TITLE/$title/" "$dest/SKILL.md"
python3 - "$ROOT/.claude-plugin/marketplace.json" "$name" <<'PY'
import json, sys
path, name = sys.argv[1], sys.argv[2]
m = json.load(open(path))
bundle = next(p for p in m["plugins"] if p["name"] == "skill-dojo")
entry = {k: bundle[k] for k in ("source", "version", "repository", "strict") if k in bundle}
entry.update(name=name, description="TODO: one line on what this skill does.",
             author=m["owner"], license="MIT", skills=[f"./skills/{name}"])
m["plugins"].append(entry)
m["plugins"][1:] = sorted(m["plugins"][1:], key=lambda p: p["name"])
with open(path, "w") as f:
    json.dump(m, f, indent=2); f.write("\n")
PY
echo "Created skills/$name/SKILL.md and a marketplace entry."
echo "Next: write the SKILL.md, replace the TODO description in .claude-plugin/marketplace.json, add a README row, run scripts/validate.sh."
