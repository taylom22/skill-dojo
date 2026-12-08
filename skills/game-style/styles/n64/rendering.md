# N64 rendering

## The pipeline, in order
1. **World:** texture x vertex colour, no lights.
2. **Characters:** per-vertex Lambert light, one key plus ambient, no specular.
3. **Texture filter:** three-point, in the material. It can't be added afterwards as a
   screen effect.
4. **Fog:** linear from a start to an end distance, in the horizon's colour.
5. **Draw at about 320x240** with 4x MSAA, standing in for the console's edge smoothing.
6. **Cut to 5 bits per channel with a light ordered dither**, at the low resolution.
7. **Scale up smoothly** with a slight horizontal blur.
8. **UI** on top: low-resolution for strict, full-resolution for readability.

Steps 1-5 matter most. Keep 6 and 7 subtle: the console filtered much of its dither out.

### Three-point filter
Ordinary bilinear blends four texels. The N64 cut each square of four along its diagonal
and blended the three corners of the half that held the sample. This gives faint diagonal,
star-like shapes in magnified textures.

```
p = uv * size - 0.5;  i = floor(p);  f = fract(p)
if f.x + f.y < 1:  T(i) + f.x*(T(i+x) - T(i)) + f.y*(T(i+y) - T(i))
else:  T(i+x+y) + (1-f.x)*(T(i+y) - T(i+x+y)) + (1-f.y)*(T(i+x) - T(i+x+y))
```

Read exact texels (nearest sampling or texel fetch), or the result is filtered twice. Plain
bilinear is a fair fallback; nearest is not.

### Colour space
The console multiplied stored colour values directly, with no conversion to linear light.
Modern engines convert first, which changes the mood of vertex-coloured scenes. To match,
multiply texture and vertex colour as display (sRGB) values, then convert the result. Use
linear tone mapping and turn off auto exposure.

### Mipmaps
Many surfaces went without. Use them if distant ground shimmers, and stop after 2-3 levels
so it doesn't turn to mush.

## Godot 4 (files included)
Rendered and compared in Godot 4.7 with Forward+, Mobile and Compatibility.

Copy [godot/](godot/) into the project, keeping the files together in one folder.

| File | Use |
|---|---|
| `n64_baked.gdshader` | World: texture x vertex colour, scrolling, cutouts |
| `n64_terrain.gdshader` | Two textures blended by vertex alpha |
| `n64_lit.gdshader` | Characters and movable props; `chrome` for fake reflections |
| `n64_screen.gdshader`, `n64_screen.gd` | Low-resolution output with dither and soft scaling |
| `n64_common.gdshaderinc` | Shared code for the surface shaders |

1. Scene: a `SubViewport` holding the 3D world, and a full-screen `TextureRect` with
   `n64_screen.gd` and a ShaderMaterial using `n64_screen.gdshader`. Set its `viewport`.
   For widescreen, set `internal_size` to 426x240.
2. UI goes in a `CanvasLayer` above it. If 3D objects need mouse or touch picking, forward
   input events to the `SubViewport`.
3. Texture import: Lossless, mipmaps off unless you raise `max_mip`. Set
   "Detect 3D > Compress To" to Disabled, or Godot may re-import textures with compression.
4. `WorldEnvironment`: background or sky at the horizon colour; fog on, mode **Depth**, the
   same colour, density 1, begin and end to taste (try 40% and 100% of view distance),
   curve 1; tone mapping Linear; glow, SSAO, SSR and SDFGI off.
5. One `DirectionalLight3D` with shadows off, plus a cool ambient colour. They only affect
   `n64_lit`. Match them to the colours used for the vertex bake.
6. Wrap, mirror and clamp are set in the material.

Godot's depth fog is per pixel and the console's was per vertex. The difference only shows
on large polygons.

To use another engine, port the `.gdshader` files; they are short. The notes below are
guidance and **have not been run**, so test them.

## Unity (URP)
- Draw the camera to a 320x240 render texture with MSAA, then blit with a port of
  `n64_screen`. The simple route is URP's Render Scale with linear upscaling.
- Import textures as Point, uncompressed. Do the filter in the shader with `Load` or point
  samples. In Shader Graph, use a Custom Function that takes a `Texture2D`.
- URP materials don't show vertex colour by default. Write a small unlit shader that does.
- Import textures with **sRGB off** for the display-space multiply, then convert the
  result to linear yourself.
- Fog: Linear, in the Lighting window. Turn off shadows, post-processing and reflection
  probes.
- Retro Shaders Pro (paid) lists three-texel filtering and vertex lighting.

## Unreal
- Use an Unlit material: texture x Vertex Color into Emissive. Put the filter in a Custom
  node with point-sampled textures.
- Turn off Lumen, Nanite, virtual shadow maps, auto exposure, bloom, motion blur, ambient
  occlusion and temporal anti-aliasing. Use forward shading with MSAA.
- Lower the screen percentage. The default tone mapper shifts colours, so replace it or
  turn it off.
- Characters: work out simple directional light in the material (vertex normal · light),
  and interpolate it from the vertex shader.

## three.js and the web
- Render to a low-resolution `WebGLRenderTarget` with `samples: 4`, then draw a full-screen
  quad with a port of `n64_screen`.
- Use `ShaderMaterial` with GLSL 3 (`texelFetch`), or `MeshBasicMaterial` with
  `vertexColors: true` and linear filtering as a quick start. `Fog` is already linear.
- Set `NoToneMapping`.

## Real hardware
For a game that runs on an N64, use libdragon or a decompilation-based toolkit, with Fast64
in Blender. Then the budgets are hard limits, and this pack's shaders don't apply.
