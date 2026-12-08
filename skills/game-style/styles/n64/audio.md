# N64 audio: soundfont, music and effects

Facts are sourced in [sources.md](sources.md). Numbers marked * are this pack's starting
points, not hardware limits.

## What made the sound
There is no single "N64 soundfont". The console had no built-in instruments. Each game
carried its own small bank of recordings, often taken from the studio synths and sample
CDs of the time, and played them from a score.

| Limit | What composers did | Do this now |
|---|---|---|
| Cartridge space | Short samples, looped sustains, one recording stretched over many notes | Same, with a size budget |
| 4-bit compression and lower sample rates | Accepted a duller top and slight grain | `sound.py prep` |
| Each voice cost processing time | Thin, deliberate arrangements; effects shared the voices | Cap voices at about 24* |
| Music was a score, not a recording | Muted, swapped and faded parts as the player moved | Layers per area |

So the target is **good 1990s studio sounds, made small**. It is not chiptune: no raw
square waves unless the game calls for them. It is not a modern orchestra with a filter
on top either.

## Build a soundfont for this game

### 1. Give it an identity
Write one sentence for the world's sound, such as "a wooden toy box by the sea". Choose
two or three **signature** instruments that fit it and would be missed if removed. Give
them the most space. The rest supports them.

### 2. Pick 12-20 instruments*
| Role | Choose | Examples |
|---|---|---|
| Lead | 2-4 | Flute, ocarina-like whistle, clarinet, muted trumpet, accordion |
| Plucked or struck | 3-4 | Marimba, harp, nylon guitar, banjo, music box, pizzicato |
| Sustained | 2-3 | String section, choir "ah", warm synth pad |
| Bass | 1-2 | Fingered, upright, tuba or synth |
| Accent | 1-2 | Brass stab, orchestra hit, timpani |
| Drum kit | 1 | Kick, snare, 2 hi-hats, crash, shaker, 2-3 hand drums |
| Odd one | 1-2 | Something recorded for this world: bottles, a gate, a voice |

Use the same bank for the whole game. Make areas differ by which instruments play. If one
world needs its own colour, add two or three instruments for it, not a second bank.

### 3. Get samples you may ship
- **Record them.** A phone in a quiet, soft room is enough at these rates. Kitchenware,
  toys, voices and cheap instruments all work.
- **Synthesise them.** Render single notes from a synth you own. Read its license: some
  allow finished music but forbid sharing single notes or making sample banks.
- **Use clearly licensed recordings**, such as CC0. Keep the link, author and license of
  each in a `SAMPLES.md` next to the bank.
- **Don't use "N64 soundfonts" from download sites.** They are ripped from games, and an
  uploader's license label doesn't change that. The old sample CDs and synth ROMs behind
  those games are also owned by someone. Listen to learn; build your own.

A general MIDI soundfont is fine as a sketching stand-in. Replace it before release: an
unedited one makes a game sound like a generic MIDI file.

### 4. Record or render well
- Play **one note, dry, steady**, at medium-strong volume. Leave room echo out, because
  the game adds its own.
- Hold sustained notes for 2-3 seconds. Let plucked notes ring, then trim.
- Keep a little character: breath, pick noise, a slow ensemble shimmer. Ensembles and
  choirs sound bigger than they cost, because one voice plays a whole section.
- Keep the clean originals. Only the bank gets the small versions.

### 5. Make them small
| Sound | Rate* | Length* | Recordings* |
|---|---|---|---|
| Signature lead | 22,050 Hz | 1-2 s, looped | 2-3 |
| Strings, choir, pad | 16,000-22,050 Hz | 1.5-2 s, looped | 2 |
| Plucked, struck | 22,050 Hz | 0.5-1.5 s | 2 |
| Bass | 11,025-16,000 Hz | 0.5-1 s, looped | 1 |
| Kick, toms | 11,025-16,000 Hz | 0.2-0.4 s | 1 |
| Snare, hats, shaker | 22,050 Hz | 0.1-0.3 s | 1 |
| Crash | 22,050 Hz | 1-1.5 s, faded | 1 |

```
uv run scripts/sound.py prep flute_a4.wav bank/flute_a4.wav --profile styles/n64/profile.json --loop
uv run scripts/sound.py prep kick.wav bank/kick.wav --profile styles/n64/profile.json --rate 16000
```
This makes the sample mono, resamples, trims, levels and compresses it, then writes a
normal WAV. With `--loop` it prints loop points to paste into the next step. A match under
0.9 means the loop will probably bump. Use a steadier note.

The compression is close to the console's but not identical. Add `--clean` if a sound
turns harsh, and try a cleaner recording first.

### 6. Map the keys
- **Stretch each recording over about an octave***, with its own pitch near the middle.
  Wide stretching is part of the sound: high notes get small and quick, low ones slow and
  dark. Stop where it becomes silly, unless silly suits the game.
- Put the joins between recordings where melodies rarely cross.
- **Shape with the envelope**, not longer samples: a slow attack turns strings into a pad,
  and a quick decay turns them into stabs. Two presets can share one recording.
- For drums, place each on its usual MIDI note (36 kick, 38 snare, 42 closed hat, 46 open
  hat, 49 crash). Give `lo`, `hi` and `root` that same note. Put both hats in one `group`
  so the closed one cuts off the open one. Set `release` to the sample's length so short
  MIDI notes don't chop it.

### 7. Build it
Write `bank.json` beside the samples:
```json
{
  "name": "Harbour",
  "copyright": "2026 Your Name",
  "presets": [
    {"name": "Flute", "program": 73, "zones": [
      {"wav": "flute_a4.wav", "root": 69, "lo": 55, "hi": 74, "loop": [13230, 44100],
       "attack": 0.03, "release": 0.2},
      {"wav": "flute_e5.wav", "root": 76, "lo": 75, "hi": 96, "loop": [11800, 39200],
       "attack": 0.03, "release": 0.2}
    ]},
    {"name": "Kit", "program": 0, "bank": 128, "zones": [
      {"wav": "kick.wav", "root": 36, "lo": 36, "hi": 36, "release": 0.3},
      {"wav": "hat_closed.wav", "root": 42, "lo": 42, "hi": 42, "release": 0.1, "group": 1},
      {"wav": "hat_open.wav", "root": 46, "lo": 46, "hi": 46, "release": 0.4, "group": 1}
    ]}
  ]
}
```
`uv run scripts/sound.py bank bank/bank.json harbour.sf2 --profile styles/n64/profile.json`

| Zone key | Meaning | Default |
|---|---|---|
| `wav`, `root` | File (relative to `bank.json`), and the MIDI note it was played at (60 is middle C) | required |
| `lo`, `hi` | Lowest and highest key | 0, 127 |
| `loop` | Start and end, in samples of the prepared file | none |
| `attack`, `decay`, `release` | Seconds | 0.001, 0.001, 0.1 |
| `sustain_db` | How far the held level drops after the decay, as a positive number | 0 |
| `volume_db`, `pan` | 0 or lower; -1 left to 1 right | 0, 0 |
| `tune_cents` | Whole-number correction for a recording that is out of tune | 0 |
| `group` | Sounds that cut each other off | none |

`program` is 0-127. Using General MIDI numbers lets existing MIDI files play sensibly. Many
programs show them as 1-128, so the flute at 73 here may appear as 74. `bank` 128 is for
drum kits.

The size shown is the bank as 4-bit samples. Aim for 512 KB* or less. If it is over, lower
the rates of bass and drums first, then shorten pads, then drop a recording. Protect the
signature instruments.

### 8. Test it
- Play each instrument up and down its whole range. Listen for bumps at joins, clicks in
  loops and notes out of tune.
- Hold each looped note for ten seconds.
- Play one short tune with every lead in turn, so they match in loudness.
- Play the same tune with the finished reverb, on laptop speakers and headphones.

Claude can check sizes, pitch and loop points, but can't judge by ear. Ask the user to
listen before calling a bank finished.

## Write the music
- **Melody first.** It should survive being hummed. Short phrases, clear repeats and one
  surprise.
- **Few parts:** lead, counter-line, chords, bass and drums, usually 8-14 notes at once*.
  Leave voices free for effects.
- **Fake richness:** arpeggios in place of thick chords, an echo made by a second quieter
  track a few steps late, octave doubling, small pitch bends and vibrato on leads.
- **Keep it played, not programmed.** Vary note volume, and let some notes sit early or
  late. Dead-even notes are what makes people think "cheap MIDI".
- **Loop for a long stay:** 60-120 seconds*, with no big ending, and a join that lands on
  a beat. Check the tail of the last notes carries over the loop.
- **One shared reverb**, modest and a little dark. Send leads and pads to it; keep bass and
  kick nearly dry.
- **Reuse themes.** The same tune in another key, speed or instrument ties a world together
  and costs almost nothing.

### Music that follows the player
Banjo-Kazooie's composer took the list of areas in a world and gave MIDI tracks to each,
then faded tracks by where the player was. To do the same:

1. List the states: field, underwater, cave, high up, danger, indoors.
2. Write one piece with a fixed tempo, length and chord pattern for all states.
3. Give each state its own instruments for the same tune, for example marimba in the field,
   harp and choir underwater, pizzicato and low clarinet in the cave.
4. Start every layer together, keep them running and change only volume, over 0.5-2 s*.
   Never restart the song at a border.
5. Add a small delay before switching back, so walking along a border doesn't flicker.

## Sound effects
Effects share the music's treatment: mono, short, prepared with the same command. Keep them
out of the music bank. Aim for 0.1-0.8 s* each. Give each a clear pitch or a clear texture,
not both.

| Effect | Start from |
|---|---|
| Jump | Short rising tone or cloth whoosh, plus a voice syllable |
| Landing | Low thud; a layer per ground type |
| Footsteps | 2 recordings per surface, pitch varied by 5%* |
| Collectible | Two bright notes from a bank instrument; go up the scale for each one in a run |
| Big prize | A 2-4 s* fanfare played by the music bank, with the music lowered |
| Hit | Slap or wood knock with a quick pitch drop |
| Enemy defeated | Pop, then a falling tone and a puff of noise |
| Menu move, accept, back | One instrument: same note, up a fourth, down a fourth |
| Water, wind, fire | 1-2 s* loops, with slow volume changes to hide the repeat |

- **Tune effects to the music.** Pick notes from the area's key, so collecting feels like
  playing along.
- **Reuse by pitch.** One creak, played slower, is a bigger door.
- **Exaggerate.** Cartoon accuracy beats realism.
- **Limit copies:** at most 2-3* of the same effect at once. Drop the oldest.
- **Pan and fade by distance**, and add reverb in caves. That is enough space for the style.

### Character voices
Record 5-10 short syllables or grunts per character. During text, play one at random every
two or three letters, with slightly random pitch, and stop when the text stops. Give each
character its own recordings or pitch range. Use original voices, not imitations of known
characters. Offer a separate volume control, since some players find the babble tiring.

## Play it in the engine
| Way | Good for | Cost |
|---|---|---|
| **Render each layer to a file** | Default. Any engine, sounds the same everywhere | Bigger files; fixed tempo |
| **Play MIDI with the soundfont live** | Tempo, key or note changes during play; strict projects | Needs a synth plugin; test on every target |

**Rendering:** load the `.sf2` in a music program that plays soundfonts, or use FluidSynth:
`fluidsynth -ni -r 32000 -F field.wav harbour.sf2 field.mid`.
Export each layer at 32 kHz, all the same length to the sample. Most render tools add a
tail for reverb. To loop cleanly, render the piece twice in a row and keep the second pass.
Use OGG or WAV; MP3 adds gaps at loop points.

Then, per engine:
- **Godot:** `AudioStreamSynchronized` keeps layers in step; set each layer's volume. For
  live MIDI, see Godot MIDI Player (MIT).
- **Unity:** schedule every `AudioSource` with `PlayScheduled` at the same time, and fade
  volumes. MeltySynth (MIT, C#) can read soundfonts but needs wiring up.
- **Unreal:** put the layers in one MetaSound or use Quartz to start them together.
- **Web:** start all `AudioBufferSourceNode`s at the same `currentTime` and fade with gain
  nodes. SpessaSynth (Apache-2.0) plays soundfonts live.

These are pointers, not tested setups. Check the plugin's current license and version.
Give music, effects and voices separate buses and volume sliders.

## What gives it away
| Sounds wrong | Fix |
|---|---|
| Like a generic MIDI file | Replace stock instruments, vary note volume, add bends and shared reverb |
| Like an 8-bit game | Use recorded instruments, not plain waves |
| Like a film score | Fewer parts, shorter samples, a clear tune |
| Modern music behind a low-pass filter | Rebuild from small samples; the stretching and loops matter |
| Harsh and crunchy all over | Too much compression noise; use cleaner sources or higher rates |
| Every area sounds unrelated | One bank, shared themes |
| Crisp modern effects over soft music | Put effects through `prep` too |
| Wide stereo on every instrument | Mono samples, gently panned |

## Checks
- [ ] Can someone hum the main theme after two listens?
- [ ] Can you name the game from three seconds of its instruments?
- [ ] Is the bank within budget, with each sample's source and license written down?
- [ ] Do jump, hit and collect stay clear at the busiest moment?
- [ ] Do area changes fade without a restart or a clash?
- [ ] Is it still pleasant after ten minutes in one place?
- [ ] Nothing taken from a real game: no samples, tunes or recognisable jingles.
