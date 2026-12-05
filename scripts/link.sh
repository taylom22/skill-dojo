#!/usr/bin/env bash
# Symlink every skill into ~/.claude/skills so it's available in all projects
# and edits in this repo take effect immediately (no reinstall needed).
# Usage: scripts/link.sh            link all skills
#        scripts/link.sh --unlink   remove links that point into this repo
set -euo pipefail
ROOT="$(cd "$(dirname "$0")/.." && pwd)"
TARGET="${CLAUDE_SKILLS_DIR:-$HOME/.claude/skills}"
mkdir -p "$TARGET"
if [[ "${1:-}" == "--unlink" ]]; then
  for link in "$TARGET"/*; do
    [[ -L "$link" && "$(readlink "$link")" == "$ROOT/skills/"* ]] && rm "$link" && echo "unlinked $(basename "$link")"
  done
  exit 0
fi
for dir in "$ROOT"/skills/*/; do
  dir="${dir%/}"; name="$(basename "$dir")"; dest="$TARGET/$name"
  if [[ -L "$dest" ]]; then
    ln -sfn "$dir" "$dest"
  elif [[ -e "$dest" ]]; then
    echo "skip $name: $dest exists and is not a symlink"; continue
  else
    ln -s "$dir" "$dest"
  fi
  echo "linked $name -> $dest"
done
