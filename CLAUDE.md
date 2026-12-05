# skill-dojo

This repo holds Mason's Claude Code skills. It is a public plugin marketplace (see `.claude-plugin/marketplace.json`): one plugin per skill, plus `skill-dojo` with all of them. Friends install from it, so keep the README friendly to them.

## Conventions
- One skill per folder: `skills/<kebab-name>/SKILL.md`. The folder name must equal the frontmatter `name`.
- Frontmatter needs `name` and `description`. The description must say what the skill does and when to use it (max 1024 chars).
- Create new skills with `scripts/new-skill.sh <name>`, never by hand-copying. It also adds the marketplace entry.
- Keep SKILL.md concise. Put long docs in sibling `.md` files and scripts in `skills/<name>/scripts/`.
- Skills must be project-agnostic: no hard-coded paths into other repos and no secrets.
- After adding or changing a skill: run `scripts/validate.sh`, add a row to the Skills table in README.md, and bump `version` in every `.claude-plugin/marketplace.json` entry for releases.
- `maestro` finds skills on its own from their descriptions. If a new skill could be confused with an existing one, add a line to "Hints for overlaps" in `skills/maestro/SKILL.md`.
- Third-party skills keep their own LICENSE in their folder; credit the author in the README table and set `author` and `license` in their marketplace entry.
