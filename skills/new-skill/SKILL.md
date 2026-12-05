---
name: new-skill
description: Scaffold a new skill in Mason's skill-dojo repo. Use when the user asks to create, add, or start a new skill for their personal skill collection.
---

# New skill

Creates a new skill folder in the skill-dojo repo from the template.

## Steps
1. Find the repo: use `$SKILL_DOJO_DIR` if set, otherwise `~/Documents/GitHub/skill-dojo`.
2. Choose a kebab-case name (lowercase letters, digits, hyphens; max 64 chars).
   Ask the user if the purpose is unclear.
3. Run `scripts/new-skill.sh <name>` from the repo root.
4. Fill in `skills/<name>/SKILL.md`: a precise `description` (what it does and
   when to use it), then the instructions. Keep it short and concrete.
5. Run `scripts/validate.sh` and fix any errors.
6. Tell the user the skill is ready, and remind them to commit and push. If they
   installed through the plugin marketplace, they also need
   `/plugin marketplace update skill-dojo` to pick it up.
