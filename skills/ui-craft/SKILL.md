---
name: ui-craft
description: Applies a checklist of UI/UX principles (motion and feedback, the 12 principles of animation adapted for UI, focus and hierarchy, speed, UX laws like Fitts, Hick, Miller, Postel, Jakob and Doherty, forms and errors, navigation and state, safety, readability, accessibility) when building, reviewing or polishing an interface. Use when the user asks to design, build, critique, audit or improve a UI, screen, component, form, flow, animation, transition or micro-interaction, or asks why something "feels off", janky, stiff, confusing or slow. Works for web, iOS, Android and desktop.
---

# UI Craft

A working checklist for interfaces that feel fast, clear and physical. Each rule
is one line here; [reference.md](reference.md) has the why, concrete numbers and
implementation notes under a heading with the same name. Read that section
before you implement a rule you are unsure about.

## How to use

- **Building:** before writing UI code, scan the groups that apply to the
  screen (a form → Forms; a list → Navigation & state; any motion → Motion
  and Animation craft). Bake the rules in; don't bolt them on later.
- **Reviewing:** go group by group. Report each finding as
  *rule → what's wrong → concrete fix*, worst first. Skip rules that pass.
- **Judgment over dogma:** rules can conflict (exaggerated feedback vs.
  frequency of use). Resolve it with the tie-breakers at the bottom.

## 1. Motion & feedback — what to animate
- **Confirm with motion.** A save, add or send gets a visible reaction (pulse,
  check, count bump), not just a silent state change. Make the user feel it.
- **Morph, don't swap.** Grow, shrink or move the same element between states
  so the eye never loses it (shared-element / layout transitions).
- **Crossfade icons with blur.** A hard icon swap reads as a glitch; a short
  blur + scale + opacity crossfade reads as a morph.
- **Rubber-band past edges.** Scroll, drag and swipe resist at the limit and
  spring back; a hard stop feels broken, resistance feels real.
- **Enter with masks.** Use a clip/mask wipe for meaningful entrances; keep
  plain fades for minor ones.
- **Animate less the more it's used.** Rare moments can delight; actions done
  100×/day should be instant or near-instant.
- **Respect reduced motion.** Under `prefers-reduced-motion`, replace movement
  with opacity or nothing. Never encode meaning only in motion.

## 2. Animation craft — how it moves (12 principles, adapted for UI)
- **Snappy timing.** Duration sets the feel. Keep UI motion under 300 ms
  (100–200 ms for small elements); only rare, large moments go longer.
- **Slow in, slow out.** Always ease; never linear. Ease-out to enter, ease-in
  to exit, springs for anything gesture-driven.
- **Pose to pose.** Define the key states (start, end, maybe one in between)
  and let easing or springs fill the rest. Animations must be interruptible.
- **Moving in arcs.** Things that travel far move along a gentle curve, not a
  straight line.
- **Anticipation.** A tiny wind-up (scale down, pull back) before a big move
  tells the eye where to look.
- **Squash and stretch.** A slight squish on press or impact gives weight;
  keep volume constant and the effect subtle (≈ 2–8%).
- **Follow through & overlap.** Parts settle after the main body stops: a
  small overshoot, children lagging a few ms behind their parent.
- **Secondary action.** A small flourish backs up the main one (confetti on
  a check, an icon wiggle on a pulse) without competing with it.
- **Exaggerated feedback.** Push it slightly past real so the moment lands;
  scale the exaggeration to how rare and important the moment is.
- **Solid depth.** Give flat things volume with consistent light, shadows and
  layering; elevation should mean something (closer = more important/active).
- **Staging.** Direct the eye to one thing at a time (see *Stage the focus*).
- **Overall appeal.** The sum of every detail, done with care. Check motion at
  full speed *and* slowed down 10×.

## 3. Focus & hierarchy — make it obvious
- **Stage the focus.** If everything is loud, nothing is. Dim or blur the rest
  when one thing matters (modals, onboarding, active edit).
- **One primary action per view.** One filled button; the rest are secondary
  or tertiary in weight.
- **Make selected states obvious.** Check mark + border/weight change, not
  color alone.
- **Group by proximity.** Related things sit closer together than unrelated
  things; spacing does the work before borders and boxes do.

## 4. Speed & responsiveness — never feel broken
- **Doherty threshold.** Acknowledge input in < 100 ms; finish or show progress
  within 300 ms (400 ms is the hard limit). Over ~1 s, show a progress indicator.
- **Optimistic UI.** Show the result right away when success is likely;
  roll back clearly on failure.
- **Skeletons over spinners** for content loads, shaped like the real content.
- **No layout shift.** Reserve space for images, async content and error text.

## 5. Layout & ergonomics — easy to hit, easy to choose
- **Fitts's law.** Bigger, closer targets are faster to hit. Put frequent
  actions near where the pointer or thumb already is.
- **Bigger hit areas.** The clickable zone can be bigger than it looks:
  ≥ 44×44 pt (iOS) / 48×48 dp (Android) / 24×24 px minimum on web, with space
  between targets.
- **Hick's law.** More choices = slower decisions. Cut options; hide advanced
  ones behind progressive disclosure; pick good defaults.
- **Miller's law.** People hold about 7 (±2) things in working memory. Chunk
  long lists, numbers and steps into small groups.
- **Keep the main button in the same spot** across steps and screens so
  muscle memory works.
- **Jakob's law.** People expect your app to work like the others they use;
  don't reinvent back, close, search or settings.

## 6. Forms & errors — help people finish
- **Labels above inputs.** Placeholders vanish when typing starts; use them for
  examples only.
- **Errors explain the fix.** "Enter an email like name@example.com" beats
  "Invalid email". Put the message next to the field.
- **Validate at the right time.** On blur or submit, not on every keystroke;
  clear the error as soon as it is fixed. Never wipe what the user typed.
- **Postel's law.** Accept messy input, give back clean output: trim spaces,
  allow any phone/card formatting, let paste work everywhere, then format it.
- **Show progress in multi-step flows.** "Step 2 of 4" or a stepper reduces
  drop-off; let people go back without losing data.

## 7. Navigation & state — respect where people were
- **Preserve scroll position and state.** Back returns people exactly where
  they were: scroll, filters, tabs, expanded rows, half-typed input.
- **Empty states teach.** Say why it's empty and what to do next, with the
  action right there. "No results" alone is a dead end.
- **Explain disabled controls.** Say what's missing ("Add a title to
  publish") instead of a silent greyed-out button, or keep it enabled and
  validate on press.
- **Make system status visible.** Saving, synced, offline, failed: always
  show it, near where it matters.

## 8. Safety — protect against mistakes
- **Separate destructive actions.** Keep delete away from save/continue, style
  it differently, never as the default.
- **Prefer undo to confirm.** A toast with Undo beats an "Are you sure?" for
  reversible actions; save confirmation dialogs for the truly irreversible,
  and name the consequence ("Delete 12 photos").

## 9. Readability & accessibility
- **Readable line length.** 45–75 characters (`max-width: ~65ch`) for body text.
- **Contrast.** ≥ 4.5:1 for body text, ≥ 3:1 for large text and UI elements.
- **Visible focus + full keyboard support.** Every action reachable and
  visible by keyboard; never remove focus rings without a replacement.
- **Never rely on color alone** for status, errors, selection or charts.
- **Write for scanning.** Front-load the key words; buttons say what they do
  ("Save changes", not "OK").

## Tie-breakers
- Clarity beats delight. Speed beats polish on high-frequency paths: the
  animation-craft rules are for rare and medium-frequency moments.
- Accessibility beats aesthetics: reduced-motion, contrast and focus rules win.
- Platform conventions beat cleverness unless you have a strong reason.
- When unsure, ask: *does the user always know what happened, where they are,
  and what to do next?*
