# N64 animation

Read [the general principles](../../animation.md) first. This page says how far to push them for this style, and how the
games did it. Numbers marked * are starting points. Sources are in [sources.md](sources.md).

## The feel
A cheerful puppet with real weight: solid parts, strong poses, big reactions, quick changes. Few joints, no fine detail, and a
lot of personality. At 240 lines, subtle acting disappears.

| Choice | N64 answer |
|---|---|
| Pose rate | Smooth. Not stepped |
| Between poses | Eased, with short plain blends |
| Deformation | Rigid parts that scale whole; few or no bending skins |
| Exaggeration | High in cartoon games, moderate in adventures |
| Smears | No stretched meshes. Use oversized fists, a simple trail or spin lines |
| Impact | Soft: star or ring sprites, short stop, big knockback. No ink frames |
| Effects | Camera-facing sprites with few frames, bright and simple |

## How the games did it, and what to do now
| Then | Do this now |
|---|---|
| One rigid mesh per limb. Link has 21 limbs | 15-25* parts. Overlap them at the joints, or share a ring of vertices |
| Each joint only rotates. Only the root moves | Key rotations and the hips. Scale only a few chosen parts |
| Eyes, mouths and hands were **swapped**, not bent. Mario's hands are open or a fist; his eyes are open, half or closed | Two hand meshes and 3-6* face textures, switched with no blending |
| Mario blinks twice in a row, through half-closed eyes | Half, closed, half, open, then again, every 2-4 s*. Two frames of 30 each |
| **Mario's fist grows at contact:** 2.4 times its size on the first punch and up to 3 times on the next, back to normal a few frames later | Scale the striking hand or foot to 2-3 times for 1-2 frames, then shrink over 3 more |
| A crushed Mario is 1.4 times as wide and 0.4 times as tall, then springs back with a wobble over about half a second | `stretch(-0.6)` with damping 0.3* |
| Zelda mixed an upper-body and a lower-body animation, and blended plainly from one to the next | Separate layers for legs and arms. Blends of 0.1-0.15 s* |
| Mostly posed by hand. The Mario team tried motion capture and dropped it. *Ocarina of Time* used a little | Pose by hand. Captured movement looks too detailed on simple models |
| Nearly 250 movement patterns were made for Mario, and 193 were used | Put effort in movement variety, not model detail |
| Games ran at 30 frames a second or fewer | Design poses to read at 30. Play at full rate, unless strict |

## Do
- **Pose from the hips.** With few joints, the angle of the body tells the story.
- **Lean.** Into runs, turns and stops. Tilt the chest with the stick, and the head a little more.
- **Big hands, feet and heads** are the readable parts. Let them lead and let them arrive late.
- **Rotate parts past what is natural** for a moment. Rigid pieces hide it well.
- **Make a small move for everything:** skids, edges, pushing, shivering, dozing off.
- **Spin.** Collectibles, stars, jumps and doors all spin. It shows off 3D.
- **Squash whole characters** on landings and bounces, and enemies flat when stomped, with a puff and a coin.
- **Shake, bounce and wobble objects** with code and springs.
- **Scroll textures** for water, lava and magic. Cheap movement everywhere makes the world alive.

## Impact, N64 style
Contact pose → fist grows → 0.05-0.1 s* stop → star burst sprite at the contact point → target spins away, flashing at a safe rate → puff where it lands.

The first *Smash Bros.* held both fighters for about 6 frames on a weak hit and 10 on a strong one, at 60 a second. That is a good range for a brawler.
Platformers need less, so that running never stutters.

**Effect sprites:** 4-8 frames* at 32x32. Burst: small bright star, large star, ring, gone. Dust: round puff that grows, lightens and splits. Use one colour ramp and soft alpha, and spin or
flip copies for variety.

## Avoid
- Stepped, choppy playback on smooth 3D. It reads as a different style.
- Motion capture as it comes. If you use it, keep the key poses and throw away the rest.
- Cloth and hair simulation. One or two rigid pieces on springs are enough.
- Fine finger and lip movement, black-and-white impact frames, motion blur.
- Long blends. They blur the strong poses the style depends on.

## Checks
- [ ] Shown at 320x240, can you name each action?
- [ ] Do the joints stay closed in the most extreme pose?
- [ ] Do face and hands change at the right moment, not a frame late?
- [ ] Would the character still be charming in plain grey?
