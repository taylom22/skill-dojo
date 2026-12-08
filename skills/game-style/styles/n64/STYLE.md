# Nintendo 64 (1996-2001)

Smooth, soft, colourful 3D. Simple rounded shapes, tiny blurred textures, painted light
and a horizon that fades into coloured haze. It feels like a toy world seen on a warm TV.

## The look in one list
1. **Vertex colour does the heavy lifting.** It carries light, shadow, colour variety and
   texture blends. Textures only add grain.
2. **Textures are tiny and filtered**, never pixelated: usually 32x32 to 64x64, stretched
   over large surfaces and repeated or mirrored.
3. **Smooth shading** over few triangles, with strong silhouettes.
4. **Stable geometry.** No wobbling vertices and no warping textures.
5. **Coloured fog** that matches the sky and hides the draw distance.
6. **Soft output:** about 320x240, smoothed edges, slight horizontal blur, faint dither.
7. **Cheap tricks in plain sight:** billboards, blob shadows, fake chrome, scrolling
   textures, swapped face textures, sparkles.
8. **Bold, saturated colour** with warm light and cool shadow.

Games vary. Super Mario 64 leans on flat coloured polygons, Banjo-Kazooie on painted
terrain, and Ocarina of Time on mood and muted colour. Pick a direction inside the style.

## Not PS1
Most "retro 3D" tutorials describe the PlayStation. Mixing them is the top mistake.

| | N64 | PS1 |
|---|---|---|
| Textures | Very small, blurred | Larger, sharp pixels |
| Texture mapping | Perspective-correct | Warps on big polygons |
| Vertices | Steady | Snap to pixels and jitter |
| Depth | Z-buffer, clean overlaps | Sorted polygons, popping |
| Edges | Anti-aliased | Jagged |
| Upscaling | Smooth | Nearest-neighbour |

## Why it looked like that
| Limit | What artists did | Do this now |
|---|---|---|
| 4 KB of texture memory, for everything a triangle uses | Small tiles, 16-colour palettes, greyscale textures tinted by vertex colour, mirrored halves | Same; `prep_texture.py` enforces it |
| A vertex stores a colour **or** a normal, not both | Painted light on the world, real-time light on characters | Unlit world shader, per-vertex lit characters |
| At most 7 directional lights and 1 ambient, per vertex | One warm key and one cool ambient | Same |
| Limited drawing speed | Short views, fog, hills and corners that hide the next area | Design views as small framed scenes |
| No real-time shadows to spare | A dark blob under each character, painted shadow elsewhere | Keep the blob: it shows where a jump lands |
| Small cartridges | Few, short, reused samples and sequenced music | Build a small soundfont; see audio.md |

## Budgets
Starting points for *faithful*. Game figures were measured by fans, so treat them as
approximate.

| Asset | Triangles | Measured examples |
|---|---|---|
| Player character | 500-800 | Mario 752, Banjo 783, Link about 700-760 |
| NPC | 300-500 | Majora's Mask carpenter 406 |
| Common enemy | 100-300 | Goomba 144, GoldenEye guard 281 |
| Boss | 700-1,000 | Bowser 1,002 |
| Character in a crowded scene | 200-350 | Smash Bros. fighters 256-338 |
| Prop | 10-100 | |
| Level section in view | 2,000-4,000 | Modders suggest about 3,000 per section on hardware |

Texture limits, from Nintendo's manual. These are texel counts, so shapes can vary.

| Format | Most texels | Typical size | Use for |
|---|---|---|---|
| CI4 (16 colours) | 4,096 | 64x64 | Default for colour |
| RGBA16 | 2,048 | 32x64 | Many colours, hard-edged cutouts |
| CI8 (256 colours) | 2,048 | 32x64 | Painted faces, signs |
| RGBA32 | 1,024 | 32x32 | Rare; smooth alpha in colour |
| I4 (16 greys) | 8,192 | 64x128 | Grass, rock or noise tinted by vertex colour |
| IA8 (grey + soft alpha) | 4,096 | 64x64 | Smoke, shadows, glows |

Mipmaps roughly halve the room. Two textures on one surface share the 4 KB.

Resolution: 320x240, or 426x240 for widescreen.

## Keep, modernise, skip
- **Keep:** vertex colour, small filtered textures, fog, blob shadows, compact dense
  levels, expressive movement, chunky UI.
- **Modernise** (unless strict): steady 60 fps, widescreen, a free camera on the right
  stick, remapping, readable text drawn at full resolution, frequent saves.
- **Skip:** vertex jitter, texture warping and hard pixels (PS1); scanlines and heavy CRT
  effects; normal maps, PBR, screen-space effects, bloom and real-time shadow maps.

## What gives it away
| Looks wrong | Fix |
|---|---|
| Crisp square pixels on textures | Use the three-point filter, or plain bilinear |
| Flat, even lighting on the world | Bake or paint vertex colours; add warm and cool |
| Grey shadows | Shift shadow colour towards blue, purple or the fog colour |
| Faceted "low poly art" look | Smooth normals; split edges only where a hard edge matters |
| One high-detail texture among small ones | Match texel density across the scene |
| Photo textures with baked-in highlights | Simplify, cut contrast, reduce to 16 colours |
| Obvious texture tiling | Break it up with vertex colour before adding textures |
| Fog that doesn't match the sky | Use the same colour at the horizon |
| Sharp, nearest-neighbour upscaling | Scale smoothly |
| Film-like tone mapping | Linear tone mapping; pick colours directly |
| Everything moves stiffly | Strong poses, squash, overshoot; see animation.md |

## Checks
- [ ] Textures off: does the scene still look lit and appealing? (Vertex colour works.)
- [ ] Vertex colour off: does it look much worse? (It should.)
- [ ] Shrink a screenshot to a thumbnail: can you tell player, path, goal and danger?
- [ ] Rotate the camera: no wobble, warping or shimmer that distracts.
- [ ] Jump around: can you always tell where you will land?
- [ ] `check_assets.py` passes, or each exception is in the style sheet.
- [ ] Nothing could be mistaken for a real Nintendo or Rare character or place.

## More
- [art.md](art.md): modelling, vertex colour, textures, characters, effects.
- [rendering.md](rendering.md): the image pipeline, and setup for each engine.
- [design.md](design.md): movement, camera, levels and UI.
- [animation.md](animation.md): how N64 characters moved, squashed, hit and blinked.
- [audio.md](audio.md): building a soundfont, writing music, sound effects and voices.
- [sources.md](sources.md): where the facts come from, and how sure they are.
