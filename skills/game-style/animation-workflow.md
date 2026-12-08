# Animation: making, blending and checking

Read [animation.md](animation.md) first for the principles. Numbers marked * are starting points.

## Workflow
1. **Purpose.** What does it answer or tell? Who sees it, from which camera, how large and how often? Something seen
   a thousand times must be short and quiet.
2. **Timing plan.** Fill in the pose sheet below before opening any tool. Get the numbers that the game needs: when the hit counts,
   when control returns, how far it moves.
3. **Key poses only,** with no movement between them. Check the silhouettes from the gameplay camera.
4. **Play it in the game as it is.** Fix timing now. Most problems are timing.
5. **Travel between poses:** spacing, arcs, then overlap and overshoot.
6. **Extras:** drag, secondary action, face. Springs where possible.
7. **Impact and effects,** then sound.
8. **Check** with a frame sheet, then in the game, then with the user.

### Pose sheet
```
Action / character (three words) / camera / seen how often
Feel in one sentence:
| # | Time | Pose in words (line of action, hips, hands, head) | Hold? | Notes |
| 1 | 0.00 | Wound up: hips back, spine a C, sword behind head  | 0.05  | shown on the first frame |
| 2 | 0.08 | Contact: hips forward, spine reversed, arm long    | stop  | hit counts here; sound; effect |
| 3 | 0.12 | Past target: blade low, shoulder under chin        | 0.08  | overshoot |
| 4 | 0.35 | Back to ready                                      |       | can be cancelled from 0.20 |
Arrives late: head +2 frames, free arm +3, scarf by spring
```

## Movement set
Start with the top row, and make the character feel good with only that.

| Need | Include |
|---|---|
| **First** | idle, run, jump, fall, land |
| **Then** | walk, start, stop or skid, turn around, heavy landing, hurt, defeated |
| **Character** | second idle, look at things, push against walls, teeter on edges, tired, wet, proud |

- **Idle:** breathing from the chest, weight on one leg, 2-4 s* long. Nothing large, since it plays all the time. Add a rare
  longer one after 8-15 s*. It must be possible to leave it instantly.
- **Walk, per step:** *contact* (legs apart, heel down) → *down* (weight lands, lowest) → *passing* (one leg under the body) →
  *up* (highest, pushing off) → contact. Two steps take about 1 s* at a relaxed pace. Hips and shoulders turn opposite ways, and arms swing
  opposite to legs.
- **Run:** the same, but both feet leave the ground. Lean forward. Two steps take 0.5-0.65 s*. Short legs need quicker steps.
- **Feet must match the ground.** Distance covered in one cycle = speed × cycle time. Set playback speed to
  `actual speed / speed it was made for`. Past about 15-20% off, change to another cycle or adjust stride length. A little sliding is better
  than silly legs.
- **Jump:** launch (stretch, at once) → rise → hang (small, slow, looks around) → fall (arms up, cloth up) → land (squash on contact).
  Drive rise, hang and fall by vertical speed, not by time, so that every jump height works.
- **Land:** scale with falling speed. Light ones must not stop the player. Show them as squash and dust on top of running.
- **Turn:** head and eyes first, then chest, hips, feet. At speed, plant a foot, skid, throw dust, then go. The *control* changes at once, whatever the body shows.
- **Start and stop:** lean into the first step. Let the body rock forward past the feet when stopping.

## Control and blending
- **Give each action three marks:** when the hit counts, when the next action may start, and when movement may start. Put them in the animation
  as events, so that code and picture can't disagree.
- **Remember early presses** for about 0.1-0.15 s* and use them when the next action is allowed.
- **Cancel the end, never the meaning.** Cut the settle freely. Cut the anticipation and the hit only where the design says so.
- **Blend time:** 0 into attacks, jumps and hurt. 0.05-0.1 s* into running. 0.15-0.3 s* into idle. Long blends feel like mud, and they also erase
  strong first poses.
- **Blend, then settle:** snapping to the new pose and letting the *difference* fade with a spring keeps snap and hides the join.
- **Layers:** run with the legs while the arms throw. Add lean, aim, breathing and flinches on top.
- **Look at things.** Turning the head to something interesting adds more life than any idle. Limit the angle, move eyes first, and ease out.
- **Who moves the character?** Code for anything the player steers. The animation itself for set moves such as climbing a ledge. Don't mix them in one
  action without care, or the two will fight.
- **Feet on slopes:** put each foot on the ground and drop the hips to the lower one. Turn it off in the air.

## By medium
**3D with bones.** Few keys, strong poses, then offsets. Scaling a bone often scales its children too, so check heads and hands when squashing.

**3D with rigid parts.** Overlap the parts at the joints. Scale and swap whole parts: open hand, fist, blink. Snappy posing matters more, because nothing bends.

**Sprites.** Frames are precious: idle 2-6, run 6-8, attack 4-8*. Spend them on the anticipation hold and the follow-through, and one or none on the swing.
Give frames different lengths. Draw the trail into the swing frame. For movement under a pixel, shift the shading rather than the outline. Keep the feet line and the
volume steady. *Dead Cells* made 3D animation, rendered it as small sprites, and worked in the same order: keys first with as few frames as possible, then extra
frames before and after them, but not between, with effects carrying the motion.

**Code only.** Good for pickups, doors, platforms, interface and simple creatures. Combine a spring, a curve and a delay. Two poses and a good spring can look better than
twenty keys.
- *Pickup:* slow bob and spin; on collect, quick stretch up, spin fast, shrink into the player, sparkle, rising note.
- *Chest:* lid strains and shakes, pops past open, settles; light and treasure come 0.1 s* later.
- *Door:* handle first, slow start, a bump at the end with dust.
- *Falling platform:* shakes for 0.5 s*, drops a little, then goes.
- *Button:* sinks at once on touch, small bounce on release.
- *Grass, signs, ropes:* sway from a shared wind, and a spring kick when someone passes.

For menus and other interface motion, also use the `ui-craft` skill if it is installed.

## Making it with scripts
When Claude writes animation through Blender's Python or engine code:
- **Write poses as a table** of time, part and angles, then loop over it. Timing is then easy to change.
- **Check each bone's axes first.** Turn one bone by 30°, make a frame sheet, and look. Don't guess which way is up.
- **Rotations take the shortest way.** If two keys are more than 180° apart, the limb goes round the wrong side. Add a key in the middle. The same middle key lets you shape the arc.
- **Parents add up.** Chest +26°, arm +75° and sword +50° point the sword 151° round. Check the final direction, not each number.
- **Set easing on purpose.** Automatic curves soften contact. Arrive at contact at full speed, and use straight or stepped keys where it should snap.
- **Loops:** make the last key equal the first, and the speed match too, or there is a hitch. Don't show the same pose twice at the join.
- **Offsets:** after the main keys work, slide the head, hands and extras later by 1-3 frames.
- **Crouching with stiff legs** pushes them through the floor. Spread the legs into a lunge and lower the hips by `leg length × (1 - cos angle)`. When the hips tilt,
  turn the legs back by the same angle.
- **Export** at 30 or 60 samples a second, and name each animation. Check that fast hits survive: a 0.03 s action can fall between samples.

A Blender recipe for a rigged `.glb` (made for Blender 5; run with `blender -b --python-exit-code 1 -P make.py`):
```python
import bpy, math
from mathutils import Euler

FPS = 60
bpy.ops.wm.read_factory_settings(use_empty=True)
bpy.context.scene.render.fps = FPS
bpy.ops.import_scene.gltf(filepath="hero.glb")
helpers = bpy.data.collections.get("glTF_not_exported")  # bone shapes added by the importer
for o in list(helpers.objects) if helpers else []:
    bpy.data.objects.remove(o)
rig = next(o for o in bpy.data.objects if o.type == "ARMATURE")


def probe():
    """Print where each bone's tip goes for +30 degrees on each axis. Forward in glTF (+Z) is -Y in Blender."""
    for p in rig.pose.bones:
        p.rotation_mode = "QUATERNION"
        for i, axis in enumerate("xyz"):
            p.rotation_quaternion = (1, 0, 0, 0)
            bpy.context.view_layer.update()
            before = p.tail.copy()
            p.rotation_quaternion = Euler([math.radians(30) * (i == j) for j in range(3)]).to_quaternion()
            bpy.context.view_layer.update()
            d = p.tail - before
            print(f"{p.name} +{axis}: forward {-d.y:+.2f}  left {d.x:+.2f}  up {d.z:+.2f}")
        p.rotation_quaternion = (1, 0, 0, 0)


def animate(name, poses, strike=()):
    """poses: [(seconds, {bone: (x, y, z) degrees})]. Moves that start at a time in `strike` speed up until they land."""
    rig.animation_data_create()
    action = rig.animation_data.action = bpy.data.actions.new(name)
    last = {}
    for t, bones in poses:
        for bone, angles in bones.items():
            p = rig.pose.bones[bone]
            p.rotation_mode = "QUATERNION"
            q = Euler([math.radians(a) for a in angles]).to_quaternion()
            if bone in last:
                q.make_compatible(last[bone])  # stops sudden flips
            p.rotation_quaternion = last[bone] = q
            p.keyframe_insert("rotation_quaternion", frame=t * FPS)
    for curve in action.layers[0].strips[0].channelbags[0].fcurves:
        for k in curve.keyframe_points:
            if any(abs(k.co.x - t * FPS) < 0.01 for t in strike):
                k.interpolation, k.easing = "CUBIC", "EASE_IN"
    track = rig.animation_data.nla_tracks.new()
    track.name = name
    track.strips.new(name, 0, action)
    rig.animation_data.action = None


probe()  # read this, then write the poses
animate("Nod", [(0, {"head": (0, 0, 0)}), (0.2, {"head": (-10, 0, 0)}), (0.3, {"head": (25, 0, 0)}), (0.6, {"head": (0, 0, 0)})],
        strike=[0.2])
bpy.ops.export_scene.gltf(filepath="hero_animated.glb", export_animation_mode="NLA_TRACKS")
```
Hips also need `location` keys, in the same way.

## Checking motion without watching it
A model can't see movement, but it can read a row of frames and some numbers.

**From a file** (needs Blender):
```
blender -b --python-exit-code 1 -P scripts/anim_sheet.py -- hero.glb --list
blender -b --python-exit-code 1 -P scripts/anim_sheet.py -- hero.glb sheet.png --action Attack
```
Use the view nearest to the gameplay camera: `--view side`, `front`, `back`, `corner` (front and side) or `behind` (back and side). Add `--silhouette` for readability.
A strike may last only two frames at the usual 30 a second, so look closely with `--fps 60 --start 0.3 --end 0.7`. Characters that face forward in glTF (+Z) look
to the right in the side view. It prints a strip of how much moves on each frame. A strong action looks like `| .::::..  @@.      |`: gather, hold, burst, rest. An even row of marks means
floaty. It also reports loops that don't join, parts that all stop together, and anything that sinks below the floor.

**From the running game,** which also shows effects, squash, blending and camera. In Godot:
```
godot --path . --write-movie /full/path/frames/f.png --fixed-fps 60 --quit-after 90 res://test.tscn
blender -b --python-exit-code 1 -P scripts/anim_sheet.py -- /full/path/frames sheet.png --fps 60 --start 0.5 --end 0.9
```
Create the folder first. A game window opens while it records. Have the test scene trigger the action by itself. Other engines can save numbered screenshots at a fixed time step.

Then read the sheet:
1. Which frame is the contact? Is the pose clear, and is it held?
2. Cover everything after the first two frames. Could you guess what is coming?
3. Follow one hand or blade. Is it a smooth curve? Does it pass through the body?
4. Are the gaps uneven, with the largest just before contact?
5. After contact, does something go past and return? Does something arrive late?
6. Do the feet stay put while on the ground?

Say what was measured, and that a person needs to feel it at full speed with the controls in hand. Give them one or two numbers to try, such as hit stop or damping.

## What gives it away
| Looks wrong | Usually | Fix |
|---|---|---|
| Floaty | Even spacing, long hang, soft landing | Faster fall, fewer frames in the action, squash on contact |
| Stiff, robotic | Everything starts and stops together | Offset parts, add drag, break symmetry |
| Weak hits | No hold at contact, late reaction | Hit stop, same-frame reaction, bigger wind-up |
| Laggy | Wind-up before any change | First pose on frame 1, shorter blend |
| Mushy | Blends too long, keys averaged | Shorter blends, hold the strong poses |
| Weightless | Hips don't move | Lead with the hips, bend on landing |
| Jelly | Too many swings | More damping; one overshoot |
| Skating | Speed and stride don't match | Match playback to speed |
| Twitchy | Every move at top speed | Slow some down; add rests |
| Busy, unclear | Too many extras | Remove secondary motion during the main action |
| Lifeless when still | Frozen idle | Breathing, blinks, looking around |
| Cheap slow motion | Too much hit stop | Shorter, capped, only on bigger hits |

## Checks
- [ ] Does something change on the first frame after the press?
- [ ] Can each enemy attack be told apart from its wind-up silhouette alone?
- [ ] Is there a clear fastest moment and a clear hold?
- [ ] Do light, medium and heavy actions feel different with the sound off?
- [ ] Do hit timing, sound and effect fall on the same frame as the contact pose?
- [ ] Can the player leave the settle early?
- [ ] Do flashes stay under three a second at the busiest moment, and do the reduce options work?
- [ ] Do all characters share the same choices for pose rate, stretch and impact?
