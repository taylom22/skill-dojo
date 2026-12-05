---
name: new-skill
description: Scaffold a new skill in a skill-dojo repo (the original or a fork). Use when the user asks to create, add, or start a new skill for their skill-dojo collection.
---

# New skill

Creates a new skill folder in the skill-dojo repo from the template.

## Steps
1. Find the repo: use `$SKILL_DOJO_DIR` if set; otherwise look for a folder named `skill-dojo` (for example `~/Documents/GitHub/skill-dojo`) and ask the user if you cannot find it.
2. Choose a kebab-case name (lowercase letters, digits, hyphens; max 64 chars).
   Ask the user if the purpose is unclear.
3. Run `scripts/new-skill.sh <name>` from the repo root.
4. Fill in `skills/<name>/SKILL.md`: a precise `description` (what it does and
   when to use it), then the instructions. Keep it short and concrete.
5. In `.claude-plugin/marketplace.json`, replace the entry's TODO description
   with one line on what the skill does. Add a row to the Skills table in README.md.
6. Run `scripts/validate.sh` and fix any errors.
7. Tell the user the skill is ready, and remind them to commit and push. If they
   installed through the plugin marketplace, they also need
   `/plugin marketplace update skill-dojo` to pick it up.
