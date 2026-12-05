# skill-dojo

My personal [Claude Code skills](https://docs.claude.com/en/docs/claude-code/skills), kept in one repo and used in all my projects.

## Layout

```
.claude-plugin/
  plugin.json         # the repo is one plugin: "skill-dojo"
  marketplace.json    # ...and its own marketplace, so it installs with /plugin
skills/
  <skill-name>/
    SKILL.md          # required: frontmatter (name, description) + instructions
    reference.md      # optional: extra docs, loaded only when needed
    scripts/          # optional: helper scripts the skill calls
templates/skill/      # starting point for new skills
scripts/
  new-skill.sh        # scaffold a skill:   scripts/new-skill.sh my-skill
  validate.sh         # check every SKILL.md (also runs in CI)
  link.sh             # symlink skills into ~/.claude/skills
```

## Using the skills

Pick **one** of these two options. Don't use both, or each skill will load twice.

### Option A: symlink (best on the machine where you edit skills)

```bash
scripts/link.sh
```

Each skill gets linked into `~/.claude/skills/`, so it works in every project, and edits here take effect right away. Run it again after you add a skill. Undo with `scripts/link.sh --unlink`.

### Option B: plugin marketplace (best for other machines and teammates)

In Claude Code:

```
/plugin marketplace add taylom22/skill-dojo
/plugin install skill-dojo@skill-dojo
```

Skills show up with the namespace `skill-dojo:<name>`. To pull new changes, run `/plugin marketplace update skill-dojo`. To make a project ask its collaborators to install the plugin, add this to that project's `.claude/settings.json`:

```json
{
  "extraKnownMarketplaces": {
    "skill-dojo": { "source": { "source": "github", "repo": "taylom22/skill-dojo" } }
  },
  "enabledPlugins": { "skill-dojo@skill-dojo": true }
}
```

## Adding a skill

```bash
scripts/new-skill.sh my-skill
```

```bash
scripts/validate.sh
```

Or just ask Claude to "create a new skill for X". The included `new-skill` skill handles it.

Tips for writing a good skill:
- The `description` decides when Claude loads the skill. Say what it does **and** when to use it, with concrete trigger words.
- Keep `SKILL.md` short. Put long reference material in sibling files and link to them.
- `name` must be kebab-case and match the folder name.

## Skills

| Skill | What it does |
|---|---|
| [new-skill](skills/new-skill/SKILL.md) | Creates a new skill in this repo from the template |
| [ui-craft](skills/ui-craft/SKILL.md) | Checklist of UI/UX principles (motion, the 12 animation principles, UX laws, focus, speed, ergonomics, forms, state, safety, accessibility) for building and reviewing interfaces |
| [ste](skills/ste/SKILL.md) | Makes Claude write in Simplified Technical English (ASD-STE100): approved words, short sentences, active voice, imperative procedures; also rewrites or checks text for STE |
