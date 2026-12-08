---
name: game-style
description: Designs and builds games and game assets in a specific era or art style, using style packs that hold the principles, budgets, shaders and workflow for each look. Ships with a Nintendo 64 pack (low-poly models, tiny filtered textures, vertex-colour lighting, fog, soft low-res output, animation, camera and level design, and building a soundfont, music and sound effects), a template for adding more, and an animation guide for any style (anticipation, overshoot, squash and stretch, follow-through, smears, hit stop, impact frames, springs). Use when the user wants a game, level, character, prop, texture, shader, UI, soundfont, music or sound effect in an N64, PS1, retro 3D or other era style, wants to animate or add juice to a game, asks why a move feels stiff, floaty or weak, asks how to get that look or sound in Godot, Unity, Unreal, three.js or Blender, asks why something doesn't look or sound authentic, or wants to add a new style pack.
---

# Game Style

Makes a game look, move and sound like a chosen style on purpose. The workflow here
is the same for every style. Everything specific lives in a **style pack**:
`styles/<name>/`.

| Pack | Look |
|---|---|
| [n64](styles/n64/STYLE.md) | Nintendo 64, 1996-2001: smooth, soft, colourful low-poly 3D |

If the user wants a style with no pack, say so, then offer to build one with
[adding-a-style.md](adding-a-style.md). Don't stretch another pack to fit: N64 and
PS1, for example, are opposites in several ways.

## Workflow

1. **Load the pack.** Read its `STYLE.md`. Open its other files only when the task
   reaches them.
2. **Choose how strict to be.** Ask if it isn't clear; the default is *faithful*.
   - **Strict:** every asset could plausibly run on the original hardware.
   - **Faithful:** looks right in motion, with modern comforts (widescreen, steady
     frame rate, good camera).
   - **Inspired:** keeps a few traits and drops the rest. List which ones.
3. **Write a style sheet** in the project (`docs/style.md` or similar), one page: the
   strictness level, what is kept, what is modernised, internal resolution, texture
   and triangle budgets, texel density, palette, light and fog colours, and three or
   four reference games with *what to learn from each*.
4. **Set up rendering first**, with a grey test scene. Art made without the final
   filter, resolution and fog gets redone.
5. **Make one finished corner** before making more: a small piece of level, the player
   character, one prop, one enemy, the HUD and a sound. Compare it with the pack's
   checks and fix the style sheet, not just the asset.
6. **Produce in batches** against the style sheet. Run the asset check on each batch.
7. **Review in motion**, at the final resolution, from the gameplay camera. Use the
   pack's "What gives it away" list. Report *what's wrong → why → fix*, worst first.

For level design, teaching mechanics, difficulty or anything else about how the game plays,
also use the `game-design` skill if it is installed. The pack's budgets and look still apply.

For a single asset or a quick question, do steps 1, 2 and 7 and skip the rest.

## Animation

How things move matters as much as how they look. For any character, object or effect that moves:
- [animation.md](animation.md): anticipation, timing, overshoot, squash and stretch, follow-through, arcs, smears,
  hit stop, impact frames, springs, and what a style has to decide.
- [animation-workflow.md](animation-workflow.md): planning poses, movement sets, blending, sprites, scripting
  animation, and checking it from frame sheets.
- the pack's own `animation.md`, if it has one, for how far to push each idea.

## Principles for any style

- **Limits made the look.** Learn what the hardware couldn't do and what artists did
  about it. Copy their solutions, not only the flaws.
- **Aim for how it is remembered.** Keep what carries the feeling. Fix what was only
  ever a nuisance, unless the user wants it.
- **Consistency beats accuracy.** One asset that breaks the budget spoils a scene more
  than a budget that is slightly wrong everywhere.
- **A filter is not a style.** Post-processing over modern assets looks like modern
  assets with a filter. Models, textures and lighting carry most of it.
- **Style covers more than pictures.** Movement, camera, level size, menus and sound
  need the same choices.
- **Readable first.** If the style makes the game hard to read or play, the game wins.
- **Reference, don't copy.** Study real games, then make original characters, worlds,
  textures and music. Never use ripped assets, logos or trademarked characters in the
  user's game.

## Scripts

Run from this skill's folder, or use full paths. Each reads limits from the pack's
`profile.json`. If the project's style sheet sets other budgets, copy the profile into
the project, edit it and pass that path.

- **Check assets** (Python 3, nothing to install): triangles, texture sizes and vertex
  colours for `.png`, `.glb` and `.gltf`.
  `python3 scripts/check_assets.py --profile styles/n64/profile.json <folder>`
- **Prepare a texture** (needs [uv](https://docs.astral.sh/uv/)): crops, shrinks and
  reduces colours. Add `--preview tiled.png` to check the seams.
  `uv run scripts/prep_texture.py in.png out.png --profile styles/n64/profile.json --size 32x32`
- **Bake light into vertex colours** (needs Blender): sun, sky, bounce, shadows and
  ambient occlusion.
  `blender -b --python-exit-code 1 -P scripts/bake_vertex_light.py -- in.glb out.glb`
- **See an animation as a sheet of frames** (needs Blender), with notes on timing, loops and overlap. It also tiles
  frames captured from a running game.
  `blender -b --python-exit-code 1 -P scripts/anim_sheet.py -- in.glb sheet.png --action Run`
- **Squash, springs and hit stop for Godot 4:** copy [motion_feel.gd](godot/motion_feel.gd) into the project.
- **Prepare a sound** (needs uv): mono, lower rate, trimmed and compressed. `--loop` finds
  loop points.
  `uv run scripts/sound.py prep in.wav out.wav --profile styles/n64/profile.json`
- **Build a soundfont** (needs uv) from prepared WAVs and a JSON key map, described in
  [the N64 audio guide](styles/n64/audio.md).
  `uv run scripts/sound.py bank bank.json out.sf2 --profile styles/n64/profile.json`
