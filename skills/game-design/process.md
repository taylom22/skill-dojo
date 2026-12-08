# Process: from idea to a game that works

Numbers marked * are starting points. Sources are in [sources.md](sources.md).

## Order of work
1. **One page.** Feeling, verbs, loop, pillars (systems.md).
2. **Answer the biggest unknown first.** Usually "is the main action fun?". Build the ugliest thing that can
   answer it, in days. Expect to throw it away.
3. **Test room.** Tune movement and the main verb until people play with it for no reason.
4. **Measure.** Write down jump height and distance, speeds, attack times and camera size. Levels use these. If they
   change later, recheck every level.
5. **Pile of rooms.** Make 20-30* small, separate challenges or puzzles. Keep the best third. This shows which ideas
   have depth.
6. **One finished piece.** A short stretch at final quality, from start to end, including menus, sound, failure and
   saving. It proves the look, the feel and the cost.
7. **Whole game, rough.** Beginning to end in plain blocks, with the lesson table filled in. Cut now, while it is
   cheap.
8. **Make the first level near the end,** or remake it. By then you know what it must teach.
9. **Finish.** The last tenth takes far longer than planned: options, controllers, saving, bugs, text. Save new big
   ideas for the next game.

**If it isn't fun, stop adding.** Valve dropped much of its first Half-Life after it failed to come together, built
one level with everything that worked, and made that the standard.

**Scope:** sort features into *needed*, *good* and *wish*. Plan to ship only the first. A small game that is excellent
beats a large one that is fine. Cut whole features rather than thinning all of them.

## Measuring reach
Read the values from the code, then confirm by running it.
- constant gravity: jump height = `v² / (2g)`, time in the air = `2v / g`, distance = `run speed × time in the air`
- a level air dash that pauses gravity adds `dash speed × dash time` to the distance
- a late-jump allowance adds about `run speed × allowance` to the distance
- example: 12 m/s up, 30 m/s² gravity and 6 m/s run give 2.4 m up and 4.8 m across at the very most. A first gap is
  then about 2.2 m and a first step about 1.1 m
- anything else (variable jump, softer peak, air control, dashes): step the real movement code or log positions in the
  game. Don't trust the formula

Where the project allows it, add a check to the build: every gap on the main route within the comfortable range,
every lock with a reachable key, no mechanic required before its Try room.

## Playtesting
The most useful thing in this skill. Test early, test ugly, test often.

**Who:** people who haven't seen it. Each person can be new only once, so don't spend them all at the start. Three to
five* per round will show the big problems. Fix, then use new people. Include someone who rarely plays games.

**How:**
1. Say: "Please play as you would at home, and think aloud if you can. I'm testing the game, not you. I can't
   answer questions until the end."
2. **Then be silent.** No hints, no sighs, no explaining. You won't be in the box with the game.
3. Write what they *do*, with the time. Note where they look, stop, laugh, sigh or try something that doesn't work.
4. Only step in when they would have quit. Write that down as a failure of the game.

**Ask afterwards:**
- What was that about? What were you trying to do?
- What can your character do? How did you find out?
- When were you stuck? What did you think was going on?
- Why did you go left at the fork?
- What did you want to do that you couldn't?
- Would you keep playing? What for?

**Read the results:**
- What they did counts more than what they say. What they felt is true; how they'd fix it is a clue.
- One person confused: note it. Two or three in the same spot: fix it.
- If they learned the wrong thing, ask what taught them that.
- Change one thing, then test again with someone new.

**Record in the game** if you can: position over time, deaths with cause, time per room, health, first use of each
ability, and where people quit. A map of paths and deaths shows what nobody will tell you. Long stretches at full
health are probably dull; long stretches near death are probably exhausting. Data shows where, people show why. Ask
before collecting anything outside your own test sessions.

### Test sheet
```
Build / date / tester (new to this game? plays often?)
Question this test answers:
| Time | Place | Did | Expected | Note |
Learned without help:
Never learned:
Wrong lessons:
Top three problems (where → what they thought → what we change):
Keep:
```

## What Claude can and can't check
| Can do now | Needs people |
|---|---|
| Measure jumps, gaps, speeds and warning times | Whether it feels good |
| Trace which skill each obstacle needs, and where it was taught | Whether the lesson landed |
| Screenshot each entrance and judge what stands out | Where eyes really go |
| Check that looks and rules match across objects | Whether the meaning is understood |
| Simulate economies, odds and fights | Whether choices are interesting |
| Find rooms with no purpose, long retries and missing options | Whether it is fun |

Never claim that a level is clear or fun because it follows the rules here. Say what was checked, and what to watch
for with the first tester.

## Level card
One per level, kept beside the level files.
```
Name / place in the game / length in minutes
The one idea:
New things (aim for one main, few small):
Uses from before:
Feeling, and where it peaks:
Landmark, and first time it is seen:
Beats: | # | What happens | Type | Intensity 0-10 | Teaches / tests |
Optional: secrets, and the clue for each
Checkpoints, and the longest replay after failing:
What testers got wrong:
```

## Accessibility is design
Plan these from the start; they are costly later.
- change every control; avoid required holding, mashing or many buttons at once, or offer a switch
- readable text size and contrast; captions with speaker and direction
- never colour alone or sound alone
- separate volume for music, effects and voices; options for shake, flashes and camera motion
- game speed, difficulty parts and skips, offered without judgement
- settings before the first scene, and saved

Clear teaching helps here too: strong cues, two senses at once, and no time limit while learning.

## Arguments, settled
- Pillars first, then a test. Not the loudest voice.
- "Players will get it" is a guess. Test it.
- "It's realistic" isn't a reason. "It's how the great ones did it" isn't either. Ask what it does here.
- When two good ideas fight, keep the one that makes the other features better.
