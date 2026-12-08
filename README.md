# skill-dojo

A collection of [Claude Code skills](https://docs.claude.com/en/docs/claude-code/skills). Install them once, and they work in every project.

## You only need to remember one: maestro

You don't have to learn what every skill does or pick the right one. Install the full set, then start your request with `/skill-dojo:maestro` (or just say "maestro"):

```
/skill-dojo:maestro make the settings screen feel less janky
```

Maestro reads every skill in the collection, picks the ones that fit your task, tells you which it chose, and runs them in the right order. For the request above it might say:

```
Using: unslop → ui-craft (generic-looking screen, then a UX and motion pass)
```

If nothing fits, it does the task normally. New skills added here are picked up automatically, so maestro stays the only name you need.

## Install

Run one line in Claude Code. The skills work in every project after that.

**All skills (recommended, and what maestro needs):**

```
/plugin install skill-dojo --marketplace taylom22/skill-dojo
```

**One skill:**

```
/plugin install ui-craft --marketplace taylom22/skill-dojo
```

Change `ui-craft` to the name of any skill in the table below. Maestro installed on its own can only use the skills you also installed.

Install the full set **or** individual skills, not both, or a skill will load twice.

**If `/plugin` doesn't work** (for example in the Claude desktop app), run the same thing from a terminal, then start a new Claude Code session:

```bash
claude plugin install skill-dojo --marketplace taylom22/skill-dojo
```

**Older Claude Code (before 2.1.275):** add the marketplace first, then install:

```
/plugin marketplace add taylom22/skill-dojo
/plugin install ui-craft@skill-dojo
```

**Get updates:** `/plugin marketplace update skill-dojo`, then start a new session. Browse everything with `/plugin`.

If `/plugin` doesn't work, update from a terminal instead (use the name of each skill you installed, or `skill-dojo` for the full set), then start a new session:

```bash
claude plugin marketplace update skill-dojo
claude plugin update skill-dojo@skill-dojo
```

**Don't use Claude Code plugins?** Each skill is a self-contained folder. Copy `skills/<name>/` into `~/.claude/skills/` (or into the skills folder of any agent that reads `SKILL.md`).

## Skills

| Skill | What it does | Install |
|---|---|---|
| [maestro](skills/maestro/SKILL.md) | **Start here.** Picks the right skills for your task and runs them in order, so you never have to remember which skill does what. Best with the full `skill-dojo` install | `/plugin install maestro --marketplace taylom22/skill-dojo` |
| [ui-craft](skills/ui-craft/SKILL.md) | Checklist of UI/UX principles (motion, the 12 animation principles, UX laws and psychology, focus, spacing, depth, color, speed, ergonomics, forms, state, safety, accessibility) for building and reviewing interfaces, plus suggested component and animation libraries and DESIGN.md style references | `/plugin install ui-craft --marketplace taylom22/skill-dojo` |
| [unslop](skills/unslop/SKILL.md) | Turns vibecoded, AI-looking UI into a designed interface: picks a direction, then fixes spacing, color, icons, copy, type, layout, visuals and motion. By [Damir Sokolovsky](https://github.com/heydamir/unslop), CC BY 4.0 | `/plugin install unslop --marketplace taylom22/skill-dojo` |
| [ste](skills/ste/SKILL.md) | Makes Claude write in Simplified Technical English (ASD-STE100): approved words, short sentences, active voice, imperative procedures; also rewrites or checks text for STE | `/plugin install ste --marketplace taylom22/skill-dojo` |
| [icm-architect](skills/icm-architect/SKILL.md) | Designs a process or body of knowledge into an ICM workspace (folder structure as agent architecture), or restructures an existing folder, repo or vault into one. By [Jake Van Clief](https://github.com/RinDig/icm-architect), MIT | `/plugin install icm-architect --marketplace taylom22/skill-dojo` |
| [online-multiplayer](skills/online-multiplayer/SKILL.md) | Plans and builds online play for a turn-based game: authoritative server, shared rules engine, versioned protocol, per-player hidden info, reconnect and resync, rooms and lobbies, bots for dropped seats, tests | `/plugin install online-multiplayer --marketplace taylom22/skill-dojo` |
| [game-design](skills/game-design/SKILL.md) | Designs and reviews how a game plays, with lessons from Zelda, Shovel Knight, Mario, Portal, Celeste and more. Teach through play instead of tutorials, introduce mechanics safely and grow them, and lead players with landmarks. Also covers levels, worlds, enemies, bosses, difficulty, game feel, puzzles, rewards, story and playtesting | `/plugin install game-design --marketplace taylom22/skill-dojo` |
| [game-style](skills/game-style/SKILL.md) | Designs and builds games and assets in an era or art style. Ships with a Nintendo 64 pack: what made the look, triangle and texture budgets, Godot shaders, texture and vertex-light tools, a guide to building your own fitting soundfont, music and sound effects, plus movement and level advice. Also has an animation guide for any style (anticipation, overshoot, squash and stretch, smears, hit stop, impact frames, springs) with tools to check motion. More styles can be added as folders | `/plugin install game-style --marketplace taylom22/skill-dojo` |
| [frugal-fleet](skills/frugal-fleet/SKILL.md) | Splits a big task across a team of subagents and gives each job the cheapest model that can do it well: Haiku for search and mechanical edits, Sonnet for building, Opus or Fable only for design, hard bugs and the final review | `/plugin install frugal-fleet --marketplace taylom22/skill-dojo` |
| [brag](skills/brag/SKILL.md) | Turns the project you built into a 15-25 second launch video with music, motion and share copy. Needs FFmpeg, and Node.js 22+ for the full Hyperframes workflow. By [Shunit Haviv Hakimi](https://github.com/latent-spaces/brag), MIT (bundled music by Sascha Ende, CC BY 4.0) | `/plugin install brag --marketplace taylom22/skill-dojo` |
| [new-skill](skills/new-skill/SKILL.md) | Creates a new skill in this repo (or your fork) from the template. Only useful if you keep your own copy of skill-dojo | `/plugin install new-skill --marketplace taylom22/skill-dojo` |

## Use it in a team project

To have Claude Code offer these skills to everyone who opens a project, add this to the project's `.claude/settings.json`:

```json
{
  "extraKnownMarketplaces": {
    "skill-dojo": { "source": { "source": "github", "repo": "taylom22/skill-dojo" } }
  },
  "enabledPlugins": { "ui-craft@skill-dojo": true }
}
```

## Make your own

Fork this repo to start your own collection with the same tooling. Replace `taylom22` with your GitHub username in this README and in `.claude-plugin/marketplace.json`.

```
.claude-plugin/
  marketplace.json    # one plugin per skill, plus "skill-dojo" with all of them
skills/
  <skill-name>/
    SKILL.md          # required: frontmatter (name, description) + instructions
    reference.md      # optional: extra docs, loaded only when needed
    scripts/          # optional: helper scripts the skill calls
templates/skill/      # starting point for new skills
scripts/
  new-skill.sh        # scaffold a skill and its marketplace entry
  validate.sh         # check every skill and the marketplace (also runs in CI)
  link.sh             # symlink skills into ~/.claude/skills
```

**Add a skill:**

```bash
scripts/new-skill.sh my-skill
```

Then write the `SKILL.md`, replace the TODO description in `.claude-plugin/marketplace.json`, add a row to the table above, and check:

```bash
scripts/validate.sh
```

Or ask Claude to "create a new skill for X". The `new-skill` skill does all of this.

**Tips for a good skill:**
- The `description` decides when Claude loads the skill. Say what it does **and** when to use it, with concrete trigger words.
- Keep `SKILL.md` short. Put long reference material in sibling files and link to them.
- `name` must be kebab-case and match the folder name.

**Working on skills locally:** on the machine where you edit skills, link them instead of installing the plugin, so edits take effect right away:

```bash
scripts/link.sh
```

Run it again after you add a skill. Undo with `scripts/link.sh --unlink`. Don't link and install the plugin on the same machine, or each skill loads twice.

## License

MIT, except skills that include their own `LICENSE` file, which keep it. See [LICENSE](LICENSE).
