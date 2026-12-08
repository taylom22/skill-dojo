# Animation: the principles

For characters, creatures, objects and effects in any style. The style pack says how far to push each
idea. [animation-workflow.md](animation-workflow.md) covers making, blending and checking. Times are in
seconds, with frames at 60 per second in brackets. Numbers marked * are starting points to tune by feel.
Sources are at the end.

## Games change the rules
Film animation is watched. Game animation is *held*. It has three jobs, in this order:

1. **Answer.** Something visible happens on the first frame after the press. Beauty never delays control.
2. **Tell.** At real size, in motion, anyone can see what is happening, what is about to happen, and who is
   in danger.
3. **Feel.** Weight, character and force. This comes mostly from timing, not from more frames.

When they clash, the earlier one wins for the player's character. For enemies, telling comes first.

## The shape of an action
Nearly every good action has these parts. Most weak ones are missing the first, the third or the last.

| Part | What it does | Player, quick* | Player, heavy* | Enemy* |
|---|---|---|---|---|
| **Anticipation** | Gathers force; says "this is coming" | 0.02-0.07 (1-4) | 0.15-0.35 (9-21) | 0.4-0.8 (24-48) |
| **Action** | The fast part. Few frames, large gaps | 0.03-0.07 (2-4) | 0.05-0.10 (3-6) | 0.05-0.12 (3-7) |
| **Impact** | Contact. Time stops, shapes change | 0.03-0.05 (2-3) | 0.10-0.20 (6-12) | as the player's |
| **Overshoot and follow-through** | Goes past, carried by its own weight | 0.07-0.12 (4-7) | 0.15-0.30 (9-18) | 0.2-0.5 (12-30) |
| **Settle** | Comes to rest in pieces | 0.1-0.3, can be interrupted | 0.2-0.5, partly | the player's opening |

The contrast *is* the power. Slow, then very fast, then held. If every part takes the same time, nothing
feels strong.

## The principles

### Anticipation
A move the opposite way before the main one: a crouch before a jump, a fist drawn back, eyes before the head.
- **It tells the eye where to look** and makes the next part seem faster.
- **Bigger action, bigger wind-up.** This also makes the risk fair: strong attacks leave you open.
- **For the player, hide it.** Designers want none and animators want lots. Ways to have both:
  - snap to the wound-up pose on frame 1, with no easing into it, then hold it
  - even one frame helps. Skullgirls animator Mariel Cartwright built punches in about six frames that way
  - let the button *hold* be the anticipation, as in a charged attack
  - put it at the end of the last move, so that the second hit starts already wound up
  - for jumps, leave the ground at once, and show the push as a stretch, dust and a kicked-back leg
- **For enemies, be generous.** Give each attack its own wound-up silhouette. Hold the last pose a moment, then
  strike fast. A slow strike after a slow wind-up is unreadable, because nothing marks the start.
- **Break it on purpose** for surprise: a ghost that moves with no wind-up is unsettling.

### Timing and spacing
**Timing** is how long. **Spacing** is how the distance is shared among the frames. Same length, different spacing,
completely different feel.
- Close together reads as slow or heavy. Far apart reads as fast.
- **Even spacing is the main sign of unfinished work.** It looks floaty or mechanical.
- Ease out of rest and into rest. Exceptions: start the player's moves at full speed, and stop hard at a wall.
- Heavy things take time to start *and* to stop. Light things do neither.
- Falling speeds up, rising slows down. Hang at the top a little longer than is real.
- When unsure, cut frames from the action and give them to the hold after it.

### Key poses and holds
Build from a few strong poses, then decide how to travel between them.
- Each key pose should tell the story as a still picture.
- **Hold** the important ones. The eye needs about 0.1 s* to take in a pose.
- **Moving hold:** don't freeze completely. Drift a little further in the same direction, or breathe. A dead stop
  looks like a bug, except in hit stop and in stepped styles.
- Don't average the keys. A pose halfway between two strong ones is usually weak. Favour one or the other.

### Silhouette and staging
- Fill the character with black. Is the action still clear? If not, move the limbs away from the body.
- Pose for the **gameplay camera**: from behind and above in a 3D adventure, from the side in a platformer. A punch
  straight away from the camera is invisible, so swing it wide.
- Small on screen means bigger poses. Finger detail is lost.
- One main idea at a time. Stop the cape while the sword matters.

### Line of action
One curve through the whole body, from foot to hand. Reverse it between anticipation (a C) and action (the opposite
C). That flip gives more power than any detail.

### Overshoot
Go past the target, then come back. It shows energy that could not be stopped in time.
- One frame* past the target is enough in a quick move. Make it big, since it is seen so briefly.
- About 5-10% for firm things, 15-25% for lively ones, 30% or more for rubber and jelly*.
- Each swing back is smaller. One or two swings is plenty. More looks like jelly.
- Heavy, confident or precise characters overshoot less. Tired, light or excited ones more.
- Never overshoot into the floor or a wall, or past a spot the player aimed at exactly.

### Squash and stretch
Shape changes with force. It gives softness, speed and weight.
- **Keep the volume.** Shorter means wider. In 3D, height `s` goes with width and depth `1/√s`. In 2D, width `1/s`.
- **Stretch along the movement,** squash against what stopped it.
- **Put the change on the contact frame,** not after it. Then spring back.
- Scale from the point that touches: the feet when landing, the hand when hanging.
- Scale it to the force. *Celeste* squashes a landing by how fast you fell. At the most the sprite is 1.6 times as wide
  and 0.4 times as tall. Every jump starts at 0.6 wide and 1.4 tall, and both return to normal in about a quarter to a third
  of a second. That sounds extreme, and it feels right, because it is brief.
- Rigid things don't deform. A metal robot shows force with bending joints, rattling plates and sparks. One wobbly part,
  such as an antenna, does the job.
- No bone scaling? Stretch with the pose: long reaching limbs, then a deep crouch.

### Follow-through and drag
Loose parts arrive late and carry on after the body stops: hair, ears, cloth, tails, bags, a heavy head.
- Each link in the chain lags the one before by 0.03-0.07 s (2-4 frames)*.
- When the body reverses, the tail is still going the old way.
- It fills the space after a short action without keeping control from the player.
- Do it with springs, so it reacts to any movement and never needs to be keyed twice.

### Overlap
Parts don't start or stop together. In a punch the hips lead, then chest, shoulder, arm, fist. The head may already be
looking.
- **All parts arriving on one frame** is the most common beginner mistake. Slide the keys of arms, head and extras by
  1-3 frames*.
- Save perfectly joined arrivals for a pose that should slam shut.

### Arcs
Living things move in curves, because joints turn. Trace the hand, the nose and the sword tip.
- Straight lines are for machines, thrusts and hits that stop dead.
- A single odd frame off the curve looks like a glitch.
- Turning the head? Dip the chin through the middle.

### Weight and balance
- The hips carry the weight. Move them first, and put them over the standing foot.
- Before a foot lifts, the body shifts onto the other one.
- Lifting something heavy: body goes to the object, strains, then the object moves, late.
- Big characters: long contact, small bounces, few steps, effects on the floor. Small ones: quick steps, high bounces.
- Landing: feet touch, knees bend, hips drop, chest and head follow, arms last.

### Exaggeration
Take what is true about the move and push it. Then push once more and look. At game size and speed, "too much" is often
just enough. Stay consistent: one rubbery enemy among stiff ones looks like a mistake.

### Breaking the body
For a single fast frame, limbs can be too long, joints can bend wrongly and the spine can leave its hips. Nobody sees the
break. They feel the reach. Check it at full speed, then in slow motion only for glitches.

### Smears
A frame that shows the journey instead of a position. They fill the gap when something moves further than its own length
in one frame.
- **Stretched:** the object drawn along its path.
- **Multiples:** several fists, or feet in a blur.
- **Trail:** a tapering shape behind the blade, brightest at the leading edge and gone in 0.1-0.2 s*.
- Show where it came from, the curve, and where it ends. One or two frames only.
- In 3D: scale a bone along its path, swap in a smear mesh for one frame, or draw a ribbon.

### Secondary action
A smaller movement that adds meaning: a hand wiping the brow, an angry tail, a glance at treasure. If it pulls the eye
from the main action, weaken it or move it earlier or later.

### Asymmetry
Two arms doing the same thing at the same time look like a puppet. Offset them in time, height or angle. Symmetry is fine
for a roar, a cheer or a machine.

### Contrast and rhythm
Mix fast and slow, big and small, still and busy. A combo should go light, light, *pause*, heavy. If every move has the
same snap, the snap disappears.

### Appeal and character
The same action shows who is doing it. Give each character three words, such as "proud, stiff, short-tempered", and test
every move against them. Decide which part leads: nose, chest, belly or feet. Idle and walk matter most, because they are
seen most.

## Impact
The moment of contact, built in layers. Add them in this order, and stop when it is strong enough.

1. **Contact pose.** The weapon is clearly touching, or a little inside. Don't show the frame before it. Jump there.
2. **Hit stop.** Both bodies hold for a moment. It makes force feel as if it met something.
3. **Reaction.** The target snaps into its hurt pose on the *same* frame and bends away from the hit. Use two or three
   directions.
4. **Shake the target** during the hold, more than the attacker. Sideways on the ground, so that the feet don't sink, and
   up and down in the air. Let it fade.
5. **Impact frame.** See below.
6. **Effect at the contact point:** a quick flash shape, then pieces flying *along* the hit, then dust.
7. **Knockback.** A fast start that slows. The distance says how strong it was.
8. **Sound,** on the contact frame. A late sound ruins everything above.
9. **Camera:** a small push in the direction of the hit, then back. Shaking in all directions is for explosions.

| Hit | Hit stop* | Impact frame | Camera | Reaction |
|---|---|---|---|---|
| Light | 0.03-0.05 (2-3) | none | none | flinch, small effect |
| Medium | 0.06-0.10 (4-6) | white flash on the target | small push | stagger |
| Heavy | 0.12-0.20 (7-12) | one, on both bodies | push and slight zoom | launched |
| Finisher | 0.25-0.50, sometimes slow motion after | one or two, full screen | strong | long, dramatic |

- **Keep the ladder.** If light hits get heavy treatment, heavy ones have nowhere to go.
- **Scale with power but cap it.** The *Smash Bros.* games lengthen the stop with damage, up to a limit. Fast repeating
  hits need very little, or play crawls.
- **Freeze the two fighters, not the world.** Stopping all time hurts multiplayer, music and other fights. A whole-game
  stop is fine for a solo game's rare big moment.
- **Keep reading input during the stop,** so the next move comes out on time.
- **Hitboxes don't shake.** Only the picture does.
- **Let something drift,** such as a spark or a slow lean, so a long stop doesn't look like a crash.
- Non-combat impacts use the same layers more softly: landings, closing a chest, placing a block, pressing a button.

### Impact frames
A special picture shown for an instant at contact, borrowed from anime and comics. Hit stop holds the normal pose. An
impact frame *replaces* the picture.
- **Looks:** flat black on white or the reverse, two or three strong colours, rough lines shooting from the contact point,
  a drawn star, heavy ink shadows.
- **Length:** 0.03-0.08 s (2-5 frames)*. If there are two, make them clearly different.
- **Order:** contact pose → impact frame → back to the contact pose for the rest of the hit stop → fly.
- **Build:** swap the fighters to a flat unlit colour, hide or darken the background, draw a line burst at the contact
  point, then swap back. A full-screen shader can do it by reducing the picture to two tones.
- **Aim the lines** along the hit, with the empty space where the target will go.
- **Match the style.** Ink lines suit comic looks. A soft star burst suits a cute 3D game. A realistic game may only use a
  brighter light and a blur.
- **Rare.** Once per fight is a thrill. Once per second is noise, and a health risk.

### Flashing can hurt people
Fast flashes can trigger seizures. Web and Xbox guidance: **no more than three flashes in any one second** over a large part
of the screen, with extra care for strong red. Switching between black and white is a flash. Limit how often they can repeat,
even when many hits land together. Prefer small areas and lower contrast. Include "reduce flashing" and "reduce shake" options,
and make the game still readable with both on.

## Effects obey the same principles
- **Shape over time:** tiny bright start (1-2 frames), fast growth, slow spread, then break up. Almost all the growth happens
  in the first quarter*.
- **Fade by shrinking or breaking apart,** not only by becoming transparent.
- Bright and simple in the middle, more detail at the edge.
- Direction tells the story. Dust goes opposite to the push.
- Anticipation here too: light gathers inward before a blast goes outward.
- Remove them quickly. Old smoke hides the next attack.

## Springs
A spring gives anticipation's friends for free: drag, overshoot and settle. Use them for anything that should react to play:
tails, hats, landing squash, leaning, aim, camera, doors, menus.

Two numbers matter:
- **Frequency** (swings per second) is how tight it is. 2-3 loose cloth and camera*, 4-6 body parts and squash*, 8-12 hard
  parts and buttons*.
- **Damping** sets the overshoot:

| Damping | 0.2 | 0.3 | 0.4 | 0.5 | 0.6 | 0.7 | 1.0 |
|---|---|---|---|---|---|---|---|
| Overshoot | 53% | 37% | 25% | 16% | 9% | 5% | none |
| Feels | jelly | toy | bouncy | lively | firm | crisp | calm |

It is nearly still after about `0.64 / (damping × frequency)` seconds.

- **Change the target, not the value,** for things that follow. **Kick the value or speed** for hits and landings.
- Chain them for tails: each link follows the one before.
- Use the exact formula, not "move 10% closer each frame", which changes with frame rate and can't overshoot.
- For Godot 4, [motion_feel.gd](godot/motion_feel.gd) has the spring, volume-keeping squash, hit stop with shake and stepped
  playback, for 2D and 3D. Other engines can copy the `spring` function; it is plain maths.

## What a style decides
Write these in the project's style sheet. They matter as much as the textures.

| Choice | Range | Examples |
|---|---|---|
| Pose rate | every frame ... 8-12 a second | smooth 3D; drawn or sprite look |
| Between poses | eased ... none, straight jumps | 1990s 3D; anime-style fighters |
| Deformation | rigid parts ... rubber | robots, early 3D; cartoons |
| Exaggeration | natural ... extreme | drama; comedy |
| Smears | none, trail, stretched mesh, drawn | |
| Impact | none ... ink frames | walking story; arena fighter |
| Effects | sprites, meshes, particles, drawn | |

With stepped poses, keep the character's *position*, the camera and the controls at full rate. Only the pose steps. Guilty Gear
Xrd's team posed 3D characters frame by frame, like drawings, changing the mesh as they went. Simply lowering the frame rate of
smooth animation doesn't give that look: every pose shown has to be a good one.

## Sources
**Animators and developers:** [Jonathan Cooper, the 12 principles in games](https://www.gamedeveloper.com/production/the-12-principles-of-animation-in-video-games)
(anticipation against response, overlap in a punch, control returning during follow-through). Mariel Cartwright on Skullgirls,
[reported by 80.lv](https://80.lv/articles/tips-on-making-fluid-and-powerful-animations) (one frame of anticipation or overshoot, smears,
broken limbs, six-frame punches). Masahiro Sakurai on hit stop, [summary](https://nintendowire.com/news/2022/12/12/this-week-in-sakurai-12-5-12-11-fine-tuning-hit-stop-and-cheating-the-system/)
and [magazine column](https://sourcegaming.info/2015/11/11/thoughts-on-hitstop-sakurai-famitsu-column-vol-490-1/). [Celeste's published player code](https://github.com/NoelFB/Celeste/blob/master/Source/Player/Player.cs)
(squash values; a 0.05 s freeze when a dash starts). Junya Motomura on Guilty Gear Xrd, [talk summary](https://videohighlight.com/v/yhGjCzxJV3E); the slides could not be opened.
[Daniel Holden on springs](https://www.theorangeduck.com/page/spring-roll-call).

**Standards:** [WCAG, three flashes](https://www.w3.org/WAI/WCAG21/Understanding/three-flashes-or-below-threshold.html), [Xbox guideline 118](https://learn.microsoft.com/en-us/gaming/accessibility/xbox-accessibility-guidelines/118).
**Measured by fans:** [hit stop in Smash Bros.](https://ssbwiki.com/Hitlag).
**Common craft:** the principles themselves come from Disney's animators and are taught everywhere. Impact frames are
[described here](https://80.lv/articles/learn-how-to-add-accents-to-your-animations-with-impact-frames), but no source gave a length, so the times are ours.
