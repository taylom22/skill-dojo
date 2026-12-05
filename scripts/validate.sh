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
(( fail == 0 )) && echo "✓ all skills valid"
exit $fail
