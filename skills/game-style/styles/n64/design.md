# N64 design: movement, levels, animation, UI

The look sets an expectation about play. These come from developer interviews where noted
in [sources.md](sources.md); the rest is this pack's advice.

## Movement first
- **Make moving fun in an empty room.** Super Mario 64 began as a block room for tuning the
  analog stick. Do the same before building levels.
- **Use the full stick range:** tiptoe, walk and run from one input.
- **Tune for feel, not physics.** Adjust gravity, friction and air control by hand.
- **Give a few moves that combine**, such as jump + crouch or run + turn.
- **Forgive jumps.** Miyamoto's team changed levels so that "close enough" succeeds. Add
  coyote time, jump buffering and ledge grabs.
- **Show where the player will land:** a blob shadow straight down, always, even over gaps
  if it can be shown on the surface below. Celeste 64 added a vertical line to the ground.

## Camera
- Design it with the levels. Wide spaces, few low ceilings, and walls the camera can see
  past.
- Follow from behind and above with soft lag. Pull in near walls; don't jump through them.
- Modern default: full control on the right stick or mouse, with sensitivity and invert
  options, plus a button that re-centres behind the player.
- Use fixed or guided angles for special moments and tight rooms.

## Levels
- **Small, dense and memorable.** One clear theme and one landmark visible from most places.
- **Sculpt, then change.** Nintendo worked from short notes and rough sketches and reshaped
  maps while playing.
- **Reuse the space:** new goals, routes or times of day in a place the player knows.
- **Frame the view.** Use hills, gates and bends to hide the next area. It limits what is
  drawn and makes reveals.
- **Guide without arrows:** lines of collectibles, paths in vertex colour, light and
  landmarks.
- **Leave quiet space.** Super Mario 64 used about half as many enemies as earlier Mario
  games, and many ignore you.
- **Use a hub** to link worlds and teach controls safely. Warps keep each level separate
  and focused.

## Animation
- Strong key poses, quick changes, clear wind-up. Exaggerate: at 240 lines, subtle acting
  disappears.
- Cheat for the camera. If a pose reads well but is physically wrong, keep it.
- Add a short animation for everything: landing, skidding, idling, looking at things.
- Use smooth playback. Choppy stepped animation is a different style.
- Squash and stretch whole rigid parts by scaling them.

## UI
- Chunky, colourful, few elements: icon + number beats a bar with labels.
- Spinning 3D collectibles and bouncing letters suit the era.
- Text boxes: short lines, letter-by-letter with a skip, a speaker's face or voice blips.
- Draw text at full resolution unless strict. Offer larger text, and don't rely on colour
  alone.
- Design your own button icons. Don't copy Nintendo's.

## Audio
Sound is half of the memory. Build a small soundfont for this game, write strong tunes that
change with the place, and treat effects the same way: see [audio.md](audio.md).

## Scope
The style is cheap per asset, and that is its best feature. Spend the savings on movement,
ideas and testing. Developers of modern N64-style games stress small scope and early
playtests: finish one excellent world before starting a second.
