---
name: maestro
description: Picks and runs the right skill-dojo skills for a task, so you don't have to remember which skill does what. Reads every sibling skill's description, chooses the ones that fit the request (none, one, or several in order), says which it picked and why, then loads and follows them. Use when the user says "maestro", "use the right skills", "which skill should I use", "use my skills for this", "apply whatever skills fit", or hands over a task and wants the relevant skill-dojo skills applied without naming them.
---

# Maestro

Routes a task to the skill-dojo skills that fit it, then runs them. It does
not hard-code the list: it reads what is installed, so new skills join
automatically.

## Steps

1. **Get the task.** Use the arguments passed to maestro. If there are none,
   use the user's latest request. If both are empty, ask what they want done.

2. **Find the skills.** List the sibling skill folders:
   `../*/SKILL.md` relative to this skill's base directory. Read only the
   frontmatter (`name`, `description`) of each. Skip `maestro` itself.
   If no siblings are found (maestro was installed on its own), use the
   skills in your available-skills list whose name starts with `skill-dojo:`
   or that the user calls theirs.

3. **Choose.** Match the task to each description's "what it does" and
   "use when" triggers. Pick every skill that clearly applies and none that
   only loosely applies. Use the hints below for common overlaps.
   - No match: say so in one line and do the task normally.
   - Unsure between a skill and none, or the task is ambiguous enough that
     the choice changes the outcome: ask one short question.

4. **Order them.** Plan and build skills first, then polish and review
   skills, then output-style skills last (they shape how you write the
   final answer). Example: build the feature, then audit its UI, then
   write in the requested style.

5. **Announce.** One line before starting, e.g.
   `Using: online-multiplayer → ui-craft (lobby screen needs UX review).`

6. **Run them.** For each chosen skill, in order, load it with the Skill
   tool using the name exactly as it appears in your available-skills list
   (for example `skill-dojo:ui-craft` or `ui-craft`). If it is not in that
   list, Read its `SKILL.md` and follow it. Follow each skill fully,
   including its own reference files. Carry results forward: the next skill
   works on what the previous one produced.

7. **Report.** End with which skills ran and what each contributed, in a
   line or two.

## Hints for overlaps

- **ui-craft vs unslop:** unslop when the UI looks generic or AI-made and
  needs a visual identity. ui-craft for usability, motion, forms, states and
  accessibility. A full "make this screen good" pass uses unslop, then
  ui-craft.
- **ste** changes how you write, not what you build. Apply it only when the
  user asks for STE, controlled English or text for manuals and procedures.
- **new-skill** only when the user wants to add a skill to their skill-dojo
  repo.
- **icm-architect** for structuring folders, workspaces or knowledge for
  agents, not for ordinary code changes.
- **online-multiplayer** for netcode, servers, rooms and sync in a game or
  shared-state app; pair with ui-craft if lobby or game screens are built.
- **game-design vs game-style:** game-design for how a game plays, teaches,
  guides and challenges. game-style for how a game in an era or art style (such
  as N64) looks, moves and sounds, and for character and effect animation in
  any game. A new game in a style uses game-design first,
  then game-style. For menus and HUD in that game, let game-style set the look
  and add ui-craft for usability.
- **frugal-fleet** when the task is big enough to split across subagents
  or the user wants to save tokens. It is about how the work is staffed, so
  it can run alongside other skills: frugal-fleet plans the crew, and the
  agents follow the domain skills (for example ui-craft) in their briefs.

## Rules

- Never run a skill just because it exists. Fewer, well-matched skills beat
  many loose ones.
- If the user names a skill, use it, and add others only if they clearly fit.
- Skills that have side effects (publishing, committing) still need the
  user's go-ahead as usual; maestro does not grant it.
