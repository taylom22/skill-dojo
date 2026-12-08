# Challenge: feel, enemies, difficulty and pacing

Numbers marked * are starting points to tune by play. Sources are in [sources.md](sources.md).

## Movement first
If moving through an empty room isn't enjoyable, levels won't save it. Build that room first: flat
ground, a few steps, a gap, a wall, something to hit.

**Respond.** The character reacts on the same frame as the press. Put weight in the follow-through, not
in a delay before the action.

**Forgive.** Help the player do what they meant. Celeste's designer says nearly everything is nudged
slightly in the player's favour:

| Help | What it does | Start at* |
|---|---|---|
| Late jump ("coyote time") | Jump still works just after leaving a ledge | 0.08-0.12 s |
| Early jump (buffer) | A press just before landing counts on landing | 0.10-0.15 s |
| Softer top of the jump | Less gravity near the peak, for steering | Half gravity |
| Corner help | Slide around a corner clipped by the head or feet | A few pixels |
| Near-wall jump | Wall jump works slightly away from the wall | A few pixels |
| Kind hitboxes | Hazards smaller than drawn, pickups larger | 10-20% |
| Aim and step assist | Small pulls towards the likely target | Below notice |

It should feel like skill, not like help. Use the same kindness for attack chains, dodges and menus.

**Make it land.** Layer sound, a short pause on impact, knockback, particles and a small camera kick.
Add them one at a time, scale them with the event's importance, and stop before they hide the action.
Offer options to reduce shake and flashing. Effects can't rescue a dull action; test with them off.
For poses, hit stop, squash and impact frames in depth, use the `game-style` skill's animation guide if it is installed.

**Commit.** Interesting moves cost something: time, position or a resource. Shovel Knight's downward
stab is powerful because you give up some control to use it.

## Risk and reward
Put the good thing next to the danger, and let the player decide. Masahiro Sakurai calls this push and
pull the heart of games.
- **Checkpoints you can smash** (Shovel Knight): break one for treasure, and lose the safety. Earlier
  versions were invisible, which gave no feedback, and then paid for, which hurt weaker players. The
  final one is safe by default, and only those who want risk take it.
- Treasure over the pit, slower but stronger attacks, healing that leaves you open.
- The safe way must work. The risky way must pay enough to tempt.
- Show the stakes before the choice, never after it.

## Enemies
**One enemy, one question.** Give each a sentence: "Can you act while moving?" If two ask the same
thing, cut one.

**Every attack has three parts:**
1. **Warning:** a clear pose, sound or flash that differs for each attack. 0.4-0.8 s* for early enemies,
   shorter later.
2. **Danger:** looks exactly as large and long as it is.
3. **Opening:** time to answer. This is the player's turn.

**Variety from mixing, not from numbers.** A shield carrier in front of an archer is a new problem. Twice
the health is the same problem for longer. Build a table of enemies against enemies and against terrain,
and use the pairs that make the player change their plan.

**Support the player's power.** If the player gets faster, change the rhythm, not just the damage. When
*DOOM Eternal* players outran everything, the team adjusted warnings, attack speeds and arena size.

**Off-screen attacks, ambushes and respawns** need a warning or a reason. Surprise is fine; a hit that
could not be avoided is not.

## Bosses
- An exam on lessons already taught; see conveyance.md.
- 3-4* distinct attacks is plenty. Shovel Knight's Mole Knight was cut to about that. Order and speed
  make the difference.
- Let the arena matter. Phases change the space or the rules, rather than only adding health.
- The last phase needn't be the hardest. The makers of *Cuphead* kept one boss's final phase
  from being the longest or hardest on purpose.
- Show progress: damage on the body, changed music, broken armour.
- Retry starts at the door. No long walks and no unskippable scenes.

## Difficulty
**Think in two parts:** the chance of failing, times the cost of failing. *Super Meat Boy*'s designer made
very hard levels acceptable by making them short and restarts almost instant. If failure is costly, make it
rare. If it is frequent, make it cheap.

**Shape:** rise within a room, rise across rooms, dip when a new idea arrives, rise again. Each level ends a
little higher than the last. Going back to the first level late in the game should feel easy; that is how
players notice they have improved.

**Turn one knob at a time.** List the knobs for a challenge, such as gap size, platform size, speed,
number of enemies, warning time, room to recover and time limit. Make a harder version by moving one or
two. Moving all of them is a wall, not a step.

**Your sense is broken.** You have played it a hundred times, so it is harder than you think. Yacht Club
builds rooms too hard, then eases them while polishing. Its newcomers still found things too difficult.

**Let players set their own level:**
- inside the game: optional treasures, hard routes, stronger tools, a place to prepare
- in the options: game speed, damage, extra health, invincibility, skip. *Celeste*'s Assist Mode dropped
  its first name, "Cheat Mode", because it judged people. Offer help plainly, without shame or lost
  rewards
- after many failures: offer help, don't force it

Hidden automatic difficulty can smooth bad luck. It goes wrong when players notice it, or learn to fail on
purpose. Prefer adjusting help, such as drops and spawn timing, over making enemies weaker mid-fight.

## Failure and recovery
- **Cause** is visible, **restart** is fast (under 2 s* for short challenges), **distance** is short.
- Put checkpoints after hard parts and before new ones, never between a speech and a boss.
- Keep what was learned and most of what was earned. If something is lost, a chance to win it back turns
  grief into a mission.
- Place health as a tension control: near checkpoints for relief, scarce before a peak. Check that dying on
  purpose is never the smart move.

## Pacing
Plot intensity from 0 to 10 for each beat. Intensity is tension, not only difficulty: a quiet hallway can
be an 8.

- **Alternate.** After a peak, rest. *Left 4 Dead*'s director builds pressure until players hit a peak,
  holds it for 3-5 seconds, then keeps things calm for 30-45 seconds. It changes how often trouble comes,
  not how hard it is.
- **Vary the kind of activity** too: fight, climb, solve, talk, look, collect. Two of the same in a row is
  fine; four is a slog.
- **Start with a hook, then breathe.** An early taste of the fun, then the gentle teaching.
- **Let things happen when the player moves,** not on a timer. Half-Life was planned by distance: going
  forward always brings something.
- **Give one easy win after a hard test.** Let the player feel strong with what they just learned.
- **Never show the same trick twice** without a change.
- **Halo's "30 seconds of fun"** is often quoted as repeating one loop. Its designer's point was the
  opposite: a strong short loop, always in new places with new enemies, weapons and vehicles.

## When it feels wrong
| Players say | Usually | Try |
|---|---|---|
| "Unfair" | Warning too short, hidden or unclear | Clearer warning, kinder hitbox, show the cause |
| "Too hard" | Too many new things, or long retries | Split the lesson, move the checkpoint |
| "Boring" | Same question again, or no risk | Twist it, cut rooms, add a tempting risk |
| "Floaty" | Slow falls, weak landing | Faster fall, landing sound and dust |
| "Sluggish" | Delay before the action | Respond at once, let moves cancel into others |
| "Random" | Cause isn't visible | Show the state; reduce luck |
| "Grindy" | Numbers grew, choices didn't | Fewer, more varied encounters |
| "I just spam one move" | It always works best | Give other moves jobs; change enemies before weakening it |

### Rescuing a mechanic people dislike
Before cutting it, find which part hurts. Parrying, for example, improves when the timing window is wider,
missing costs less, the reward is larger (*Furi* heals you, *Nine Sols* charges a big attack), and attacks
that can't be parried are clearly marked. Grappling improves when it takes less aiming, or works anywhere.
Complex systems improve when they start from something familiar, or are cut to their core. In short:
**easier to do, cheaper to miss, better to land, clearer when it applies.**

## Checks
- [ ] Is moving around fun with nothing to do?
- [ ] After each death, can a tester say why, unprompted?
- [ ] Does each enemy make the player do something different?
- [ ] Is there a rest after each peak?
- [ ] Is the smart way to play also the fun way?
- [ ] Can someone with slower reactions finish it, with options?
