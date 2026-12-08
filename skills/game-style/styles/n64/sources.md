# Sources for the N64 pack

Read in December 2026.

## Documented (manuals, hardware references, emulator source)
- Texture limits by format: [N64 Programming Manual, Texture Memory](https://ultra64.ca/files/documentation/online-manuals/man/pro-man/pro13/13-08.html), matched by the [Pyrite64 manual](https://hailtododongo.github.io/pyrite64/docs/manual/assets/images.html).
- Normals replace colours in a vertex; up to 7 directional lights and 1 ambient: [Vertex Lighting State](https://ultra64.ca/files/documentation/online-manuals/man/pro-man/pro11/11-07.html).
- Fog range, matching the horizon colour: [Vertex Fog State](https://ultra64.ca/files/documentation/online-manuals/man/pro-man/pro11/11-08.html). Fog carried per vertex in alpha: [Blender chapter](https://ultra64.ca/files/documentation/online-manuals/man/pro-man/pro15/15-05.html). That this conflicts with an alpha blend mask is our inference.
- Mirroring to save memory: [Simple Texture Effects](https://ultra64.ca/files/documentation/online-manuals/man/pro-man/pro14/14-02.html).
- Video output filters, dither removal: [N64brew, Video Interface](https://n64brew.dev/wiki/Video_Interface). Perspective correction and pipeline: [N64brew, RDP pipeline](https://n64brew.dev/wiki/Reality_Display_Processor/Pipeline).
- Resolution, Z-buffer, mipmaps halving memory, blurrier output, Link at 704 triangles: [Copetti, Nintendo 64 Architecture](https://www.copetti.org/writings/consoles/nintendo-64).
- Three-point triangle test and the dither matrix: [angrylion-rdp-plus](https://github.com/ata4/angrylion-rdp-plus) source. The filter maths also appears in [this EmuTalk thread](https://www.emutalk.net/threads/emulating-nintendo-64-3-sample-bilinear-filtering-using-shaders.54215/).
- Output sample rates: [Nintendo's audio guide](https://ultra64.ca/files/documentation/online-manuals/man-v5-1/kantan/step2/3/3_4.htm). Sample compression (9 bytes per 16 samples): [Skelly64, VADPCM](https://depp.github.io/skelly64/vadpcm).
- Separate players for effects and MIDI music, samples with key maps and envelopes, banks made per game: [Audio library overview](https://ultra64.ca/files/documentation/online-manuals/man-v5-1/pro-man/pro20/20-01.htm). Voice cost (roughly 1% of the signal processor each at 44.1 kHz), separate banks for effects and music: [Audio guidelines](https://ultra64.ca/files/documentation/online-manuals/man-v5-1/pro-man/pro20/20-02.htm).

- Fist and foot growth, double blink, crushed shape: [Super Mario 64 decompilation](https://github.com/n64decomp/sm64), `src/game/mario_misc.c` and `mario.c`. Swapped eyes and hands: `actors/mario/geo.inc.c`. Rotation-only joints: [Fast64 notes](https://fast64.readthedocs.io/en/latest/sm64/animations/engine.html).
- Link's 21 limbs, and face state stored per frame: [CloudModding](https://wiki.cloudmodding.com/oot/Animation_Format). Plain blending between animations: [Ocarina of Time decompilation](https://github.com/zeldaret/oot/blob/main/src/code/z_skelanime.c).

## Developers
- Motion capture tried and dropped, 193 patterns out of nearly 250: [the Super Mario 64 interviews](https://shmuplations.com/mario64/). Limited capture and mixed body halves in *Ocarina of Time*: [1998 interview](https://glitterberri.com/ocarina-of-time/1101-interviews/animation/) (fan translation).
- Movement room, forgiving jumps, sculpted levels, enemy counts, hand animation: [1996 Super Mario 64 interviews](https://shmuplations.com/mario64/) (fan translation).
- Vertex colour over real-time light, small dense worlds, warps, small scope: [Cavern of Dreams](https://mcvuk.com/?p=226674).
- Retro without strict emulation, the line to the ground: [Celeste 64](https://www.gamedeveloper.com/design/celeste-64-interview).
- Cut-up samples and random syllables: [Grant Kirkhope interview](https://gameinformer.com/b/features/archive/2017/04/11/from-goldeneye-to-yooka-laylee--composer-grant-kirkhope-reflects-on-his-storied-career).

## Measured or observed by fans (approximate)
- Hit stop in the first Smash Bros.: [SmashWiki](https://ssbwiki.com/Hitlag). We worked out 6 and 10 frames from its formula for 3% and 15% damage, outside Japan.
- Frame rates of 30 or lower are widely reported. No developer source was found. How Rare's games bent their models, and how impact effects were drawn, wasn't confirmed either, so the effect advice is ours.
- Commercial sample CDs and synths behind one game's instruments: [Ocarina of Time instruments](https://sonicatlas.co/zelda-ocarina-of-time-instruments/). It warns that those libraries may not be cleared for commercial use.
- Banjo-Kazooie's tracks per area: [Nicholas Singer](https://www.nicholassinger.com/blog/banjo-kazooie-and-the-era-of-n64-midi) and [Wikipedia](https://en.wikipedia.org/wiki/Banjo-Kazooie_(video_game)). Seen in search summaries only, not read in full.
- Triangle counts: [polygon chart from model rips](https://www.oocities.org/zeldaadungeon2000/polygonchart.html). Other counts differ, partly from what is included.
- Level triangle advice: [SM64 modding guide](https://sites.google.com/view/sm64romhacking-guide/home/sm64-reference/geometry-textures).
- Banjo-Kazooie's vertex colour and alpha blends, texture sizes, Blender and Godot export notes: [Alfred Baudisch](https://alfredbaudisch.com/experiment-logs/banjo-kazooie-n64-environments-and-levels-texture-blending-and-vertex-color-usage/).
- Split vertices for hard colour edges: [MoepX](https://moepx.itch.io/banjo-kazooie-rare-style-texture-asset-pack).
- Rigid character parts with closed ends: [Blender Artists thread](https://blenderartists.org/t/how-to-make-an-n64-model/542354). Posters disagree on how many games deformed meshes.
- PS1 comparison: [a visual analysis](https://vwroegdma.blogspot.com/2020/07/a-visual-analysis-of-90s-gaming.html).

## This pack's own judgement
Prop and NPC ranges, the "What gives it away" list, fog distances, dither and blur
strengths, every number marked * in `audio.md` (and the `audio` limits in `profile.json`),
the effect recipes, and the UI and camera defaults. Change
them when the project needs it.

## Related work
[godot-n64-shader-demo](https://github.com/menacingmecha/godot-n64-shader-demo) (MIT) is
another Godot implementation worth a look. The shaders here were written separately.
