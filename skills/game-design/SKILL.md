---
name: game-design
description: Designs, builds and reviews how a game plays, teaches and guides, with principles drawn from Zelda, Shovel Knight, Mario, Portal, Celeste and other well-made games. Centres on conveyance - teaching through play instead of tutorials and dialogue, introducing each mechanic somewhere safe and then growing it in harder and more creative ways, and using landmarks and layout to lead players without them feeling led. Also covers core loops, mechanics, level and world design, dungeons, enemies, bosses, difficulty, pacing, game feel, puzzles, rewards, story through play, playtesting and scope. Use when the user wants to design, plan, build or improve a game, mechanic, level, world, enemy, boss, puzzle, onboarding, difficulty curve or progression, asks how to teach players without a tutorial, or asks why a game feels confusing, boring, unfair, aimless or not fun. Works for any genre or engine.
---

# Game Design

The player should feel that *they* worked it out. The designer's job is to arrange things
so that they almost always do.

## Principles

1. **Teach through play.** The level is the teacher. Text, dialogue and pop-ups are the
   last resort, not the first draft.
2. **Safe first.** A new idea appears where failing costs nothing and nothing else
   competes for attention.
3. **Then grow it.** Use it for real, change it, combine it with what they know, test it.
   An idea used once is wasted; an idea repeated unchanged is dull.
4. **Never test what you haven't taught.** If an obstacle needs a skill, the player has
   already used that skill.
5. **Pull, don't push.** Landmarks, light, layout and curiosity lead the player. They
   should be able to say "I wanted to see what that was".
6. **Few verbs, many uses.** Give one action five meanings before adding a second action.
7. **One visual language.** Things that look alike behave alike, everywhere, always.
8. **Fair failure.** The player can say why they failed and what to try next, and is
   trying it within seconds.
9. **Rhythm.** Rise, peak, rest. Constant intensity is as flat as none.
10. **Reward curiosity.** When someone looks behind the waterfall, something is there.
11. **Confusion is the design's bug**, never the player's. Change the game, not the hint.
12. **Cut.** Remove whatever the game would not miss.

## Pick the job

| The user wants | Read | Produce |
|---|---|---|
| To teach a mechanic, or drop a tutorial | [conveyance.md](conveyance.md) | A lesson plan, then the rooms |
| A level, world, dungeon or hub, or players get lost | [guidance.md](guidance.md), and conveyance.md for anything new in it | A layout with beats and sightlines |
| Enemies, bosses, difficulty, pacing, controls that feel wrong | [challenge.md](challenge.md) | Tuned values, encounter list or intensity plan |
| A whole level reviewed or redesigned | conveyance.md, guidance.md and challenge.md | A ranked review, then a lesson plan |
| A new game idea, mechanics, rewards, economy, puzzles, story | [systems.md](systems.md) | A one-page design |
| To start, scope, playtest or review a project | [process.md](process.md) | A plan, test script or ranked review |

Read only what the job needs. [sources.md](sources.md) says where each idea comes from and
how solid it is.

## Working rules

- **Look at the real game first.** Read the movement and combat code, and play or
  screenshot what exists. Work out real reach: how high and far the player jumps, how fast
  they move, how long attacks take. Every gap, ledge and enemy is placed against these. See
  "Measuring reach" in process.md. If the code lacks a mechanic that the level relies on, say so
  before designing around it.
- **Follow the user's vision.** Ask what the player should feel if it isn't clear. Principles
  serve that feeling. Break one on purpose when the game gains from it, and say so.
- **Don't reach for words.** Don't add tutorial screens, guide characters, objective arrows
  or waypoints unless asked, or unless the list in "When words are right" in conveyance.md leads there.
- **Build it plain, then test.** Simple blocks first. Art that arrives before the layout
  works gets thrown away.
- **Recommend one thing.** Give a clear pick and the reason, not a menu of theories.
- **Be honest about what you can't know.** You can check reach, timing, sightlines, order and
  consistency. Only people can show whether it is clear, fair and fun. End with what to watch
  for when someone plays it.
- **Learn from games, don't copy them.** Name what to learn. Never reuse their levels,
  characters or assets.

## The lesson plan

The main tool. Fill it in before building any level with something new in it.

| Step | Room or moment | What the player sees | What they do | Why they can't miss it | Cost of failing |
|---|---|---|---|---|---|
| Show | | | | | none |
| Try | | | | | none |
| Use | | | | | small |
| Twist | | | | | fair |
| Combine | | | | | fair |
| Prove | | | | | full |

One row can cover several rooms, and one room can cover two rows. Conveyance.md has a filled-in
example. Across the whole game, keep a second table of mechanic against level, marking each
step, so gaps and pile-ups are easy to see.

### Check your own plan
Do this before showing it. Plans often break the rules they were written to follow.
- Compare **every** gap, step and warning time with the measured limits. Write the percentage beside
  each one. Nothing on the main route is near the maximum, above all in the first uses.
- For each obstacle, name the earlier room that taught it.
- Count the new things in each room. More than one: split the room.
- For each "only way on", look for another way past.
- Check that objects from the old version, such as enemies, junctions and secrets, were placed again or
  cut on purpose.

## Reviewing a game or level

Walk it as a new player who reads nothing. At each new screen ask:

1. What do I notice first? Is that what matters?
2. What do I think I can do here? Am I right?
3. Where do I want to go? Why?
4. If I fail, do I know why, and how long until I try again?
5. What did I just learn? Is it true, and will it stay true?

Report each finding as **where → what the player will think → fix**, worst first. Prefer fixes
in this order: remove something, move something, change how it looks, change how it behaves,
add something, and only then add words. Name what already works so that it isn't lost.
