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
echo "Created skills/$name/SKILL.md — now edit its description and instructions."
