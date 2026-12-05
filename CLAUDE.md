# skill-dojo

This repo holds Mason's personal Claude Code skills. It is a plugin and a plugin marketplace (see `.claude-plugin/`).

## Conventions
- One skill per folder: `skills/<kebab-name>/SKILL.md`. The folder name must equal the frontmatter `name`.
- Frontmatter needs `name` and `description`. The description must say what the skill does and when to use it (max 1024 chars).
- Create new skills with `scripts/new-skill.sh <name>`, never by hand-copying.
- Keep SKILL.md concise. Put long docs in sibling `.md` files and scripts in `skills/<name>/scripts/`.
- Skills must be project-agnostic: no hard-coded paths into other repos and no secrets.
- After adding or changing a skill: run `scripts/validate.sh`, add a row to the Skills table in README.md, and bump `version` in `.claude-plugin/plugin.json` for releases.
