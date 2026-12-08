# N64 art

## Order of work for a level
1. **Block out** with simple shapes at game scale. Test movement before any art.
2. **Place vertices for colour, not only shape.** Colour blends between vertices, so add
   an edge loop where a path, shadow or cliff edge needs to be. Use large polygons
   elsewhere.
3. **Paint base colour** on vertices: grass, sand, rock, path.
4. **Assign small textures**, mostly near-grey, so the vertex colour shows through.
5. **Bake light**, then paint over it by hand: darken inside corners, under ledges and at
   the foot of walls; warm up edges that face the sun; tint towards the fog colour far
   away.
6. **Add props, billboards and effects.**

In Blender, use one Face Corner colour attribute. Face Corner lets two faces share a
position but not a colour, which gives a crisp edge between a grassy top and a cliff side.

`scripts/bake_vertex_light.py` does step 5's first pass. It multiplies light into the
paint and keeps alpha. Keep the painted file as the source and write the bake to a new
one. It only sees geometry in the same file. Flat ground with few vertices can't hold a
shadow, so add vertices there or use a decal.

## Vertex colour recipes
- **Light:** warm key from above and to one side, cool fill from the sky, darker bounce
  from below.
- **Colour variety:** shift hue by a few degrees in large soft patches. It hides tiling.
- **Grey texture, coloured vertices:** one greyscale noise tile becomes grass, dirt, sand
  and snow.
- **Blend two textures:** store the mix in vertex alpha (1 = main, 0 = second). Use for
  paths, shores and cliffs. In Blender, paint with the Add Alpha and Erase Alpha brush
  modes.
- **Fade out geometry:** use vertex alpha for light shafts, waterfalls and ground edges.
- **Strict only:** hardware fog also used the vertex's alpha, so a surface couldn't freely
  use it for both fog and a blend mask.

Export glTF with the active vertex colour included. Godot's direct `.blend` import has
dropped vertex colours for some users, so check after importing. glTF colours are linear,
and the bundled shaders expect that (`vertex_color_is_linear`).

## Textures
1. Start from your own painting, a photo you may use, or a procedural pattern.
2. Remove lighting and strong highlights. Simplify to two or three readable shapes.
3. Make it tile, or design half of it and mirror it.
4. Shrink with `prep_texture.py`, then **repaint by hand at the final size**. Automatic
   shrinking turns features to mush; move important lines onto whole texels.
5. Judge it in the engine with the real filter, never zoomed in a paint program.

Tips:
- Design for blur. Contrast one texel wide vanishes, so make key marks 2-3 texels thick.
- **Mirror** symmetrical things: faces, doors, trees, rugs, emblems. Half the memory goes
  twice as far. Keep text and off-centre marks off mirrored parts.
- Use non-square tiles: 32x64 for walls and trunks, 64x32 for fences and trim.
- For one large image (a painting, a sign), split it over several quads, as Super
  Mario 64 did.
- Keep texel density similar across a scene, higher on faces and signs.
- Many surfaces need **no texture**: plain vertex colour is authentic.
- Cutouts (leaves, fences, grates) have hard alpha edges. Give transparent texels the
  colour of their neighbours, or a dark fringe appears.

## Characters
- **Silhouette and proportions first:** big head, hands and feet. They read at 240 lines
  and make poses clear.
- **Rigid parts:** many characters were separate pieces (upper arm, lower arm, hand) that
  each follow one bone. Close the ends and overlap them inside the joint so no gap opens
  when it bends. It also makes animation quick. Some games did deform their meshes, so a
  simple skin with one bone per vertex fits too.
- **Colour blocks over texture.** Use flat material colours for clothes and limbs, and
  spend textures on the eyes, mouth and emblem.
- **Faces:** swap small eye and mouth textures for blinking and expressions.
- **Smooth normals**, with a few hard edges at cuffs, soles and hat brims.
- Light characters with one warm directional light plus cool ambient. Don't bake light
  into them, because they move.
- Spend triangles on the outline (head, shoulders, hands), not flat areas.
- Make a cut-down version for distance or crowds.

## Scenery and effects
- **Billboards:** trees, grass, coins, torches, smoke. Turn around the vertical axis only
  for trees, fully for particles.
- **Blob shadow:** a soft dark disc (IA8) projected on the ground below each character.
- **Water:** one or two scrolling textures with vertex alpha, and gentle vertex waves.
- **Chrome:** a small blurry picture mapped by the surface normal, not a real reflection.
- **Glow:** additive billboards. No bloom.
- **Particles:** few, large, simple and bouncy: stars, puffs, sparkles.
- **Sky:** a gradient or a low-resolution panorama, with its horizon matching the fog.
- **Far scenery:** a flat painted ring of hills or castles behind the fog.
