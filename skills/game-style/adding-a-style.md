# Adding a style pack

A pack is a folder, `styles/<kebab-name>/`. Start by copying `styles/_template/`.

1. **Define the target.** One platform or movement and a date range. "Retro" is too
   wide; "PlayStation, 1995-2000" works.
2. **Research in this order:** hardware manuals and emulator source for what the machine
   did; developer interviews for why choices were made; measurements of real games for
   budgets; modern developers for what works today. Forum claims come last.
3. **Separate fact from taste.** Keep a `sources.md`. Mark each number as documented,
   measured by fans, or this pack's own starting point. Where sources disagree, say so.
4. **Explain each trait as cause → what artists did → how to do it now.** The middle
   part is what most recreations miss.
5. **Write `STYLE.md`** (under about 150 lines) with the template's headings. Move long
   material to sibling files, such as `art.md`, `rendering.md`, `design.md`, `animation.md` and `audio.md`.
6. **Write `profile.json`** if the style has measurable limits. The scripts read:
   - `texture`: `power_of_two`, `max_side`, `mipmap_factor`, `channel_bits`,
     `default_format`, and `formats` with `bits`, `max_texels`, `alpha`
     (`none`, `cutout` or `full`) and optionally `colors`, `gray`, `alpha_levels` or
     `channel_bits`.
   - `models`: any kinds you like, each with `max_triangles` and optionally
     `needs_vertex_color`.
   - `audio`: `sample_rate`, `max_sample_seconds` and `bank_kb` (the soundfont's size once
     4-bit compressed). `sound.py prep` always applies 4-bit ADPCM unless given `--clean`,
     so use `--clean` for styles that didn't use it. `output_rate` and `max_voices` are
     notes for people; no script reads them.
7. **Add shaders** only if you can run them. Render a test scene and look at it, in
   every renderer you claim to support. Label untested code as untested.
8. **Say how it differs** from its nearest neighbour. Update that pack too.
9. **Register it:** add a row to the table in [SKILL.md](SKILL.md), and name the style
   in its `description` so the skill is found.

Use original code and text, or check that the license allows reuse and credit it. Don't
include assets from commercial games.
