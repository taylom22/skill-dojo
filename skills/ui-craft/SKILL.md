---
name: ui-craft
description: Applies a checklist of UI/UX principles (motion and feedback, the 12 principles of animation adapted for UI, focus and hierarchy, visual system rules for spacing, corner radius, shadows, dark-mode surfaces and color balance, speed, UX laws like Fitts, Hick, Miller, Tesler, Postel, Jakob and Doherty, Gestalt grouping, cognitive load, defaults, motivation, forms and errors, navigation and state, safety, readability, accessibility) when building, reviewing or polishing an interface, and suggests component, chart and animation libraries and DESIGN.md style references. Use when the user asks to design, build, critique, audit or improve a UI, screen, component, form, flow, onboarding, animation, transition or micro-interaction, asks which UI or animation library to use, or asks why something "feels off", janky, stiff, confusing or slow. Works for web, iOS, Android and desktop.
---

# UI Craft

A working checklist for interfaces that feel fast, clear and physical. Each rule
is one line here; [reference.md](reference.md) has the why, concrete numbers and
implementation notes under a heading with the same name. When you are
unsure about a rule, search that file for its `###` heading and read only that
section; the file is long.

## How to use

- **Building:** before writing UI code, scan the groups that apply to the
  screen (a form → Forms; a list → Navigation & state; any styling → Visual
  system; onboarding, settings or pricing → Choices and Motivation; any motion → Motion and Animation craft). Bake the rules in; don't bolt them on later.
- **Choosing a library:** when the work needs components, charts or animation
  code, read [tools.md](tools.md) for vetted options, licenses and how to pick.
- **Choosing a look:** when there is no design system yet or the user wants
  inspiration, see *Design references* in [tools.md](tools.md). Learn from
  them; don't copy them.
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
- **Grow popovers from their button.** Menus and popovers scale out of the
  control that opened them, not from their own center.
- **Roll numbers, don't swap.** Changing values roll digit by digit like an
  odometer, so people see that they changed and in which direction.
- **Rubber-band past edges.** Scroll, drag and swipe resist at the limit and
  spring back; a hard stop feels broken, resistance feels real.
- **Enter with masks.** Use a clip/mask wipe for meaningful entrances; keep
  plain fades for minor ones.
- **Hover the parent, move the child.** Listen for hover on a still wrapper and
  animate what's inside; a target that moves off the pointer flickers.
- **Turn hover off on touchscreens.** Taps leave hover styles stuck. Gate them
  behind `@media (hover: hover) and (pointer: fine)`.
- **Animate less the more it's used.** Rare moments can delight; actions done
  100×/day should be instant or near-instant.
- **Respect reduced motion.** Under `prefers-reduced-motion`, replace movement
  with opacity or nothing. Never encode meaning only in motion.

## 2. Animation craft — how it moves (the 12 principles for UI, plus a few)
- **Snappy timing.** Duration sets the feel. Keep UI motion under 300 ms
  (100–200 ms for small elements); only rare, large moments go longer.
- **Slow in, slow out.** Ease-out to enter and exit, ease-in-out for UI moving
  from A to B on screen, springs for gestures. Linear only for constant motion
  such as spinners.
- **Stagger in order.** Chain related items with a short delay between them to
  lead the eye through them in reading order.
- **Pose to pose.** Define the key states (start, end, maybe one in between)
  and let easing or springs fill the rest. Animations must be interruptible.
- **Moving in arcs.** Things that travel far move along a gentle curve, not a
  straight line.
- **Lift mid-air.** Something traveling over the page scales up slightly and
  gains a larger, softer shadow, then loses both as it lands.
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
- **Stay on the GPU.** Fix shaky motion by animating only `transform` and
  `opacity`, with `will-change: transform` so the element doesn't switch
  between CPU and GPU rendering partway.
- **Overall appeal.** The sum of every detail, done with care. Check motion at
  full speed *and* slowed down 10×.

## 3. Focus & hierarchy — make it obvious
- **Stage the focus.** If everything is loud, nothing is. Dim or blur the rest
  when one thing matters (modals, onboarding, active edit).
- **One primary action per view.** One filled button; the rest are secondary
  or tertiary in weight.
- **Make selected states obvious.** Check mark + border/weight change, not
  color alone.
- **Von Restorff effect.** The odd one out gets noticed and remembered. Make
  only the thing that matters different: one highlighted plan, one badge.
- **Serial position effect.** People remember the first and last items best. Put
  key items at the ends of navs and lists, the least important in the middle.
- **Law of Prägnanz.** Simple shapes are quicker to read. Prefer plain icons,
  clean alignment and clear silhouettes.
- **Group by proximity.** Things close together look like a group; let spacing
  do the work before borders and boxes do.
- **Law of common region.** Things in the same box look like a group. Use a card
  or background when spacing alone isn't clear.
- **Uniform connectedness.** Things joined by a line look related: steppers,
  timelines, tree lines, a tab joined to its panel.
- **Law of similarity.** Things that look alike seem to work alike. Same role,
  same style; never style plain text like a link or button.

## 4. Visual system — make it look consistent
- **Concentric border radius.** Nested rounded corners share a center:
  inner radius = outer radius − padding (20 px card, 8 px padding → 12 px).
- **4-point spacing.** Every margin, padding and gap is a multiple of 4
  (4, 8, 12, 16, 24, 32…), never a random value, for a steady visual rhythm.
- **Three-layer depth.** Raised elements combine a soft ambient shadow, a
  tighter contact shadow and a subtle edge highlight.
- **Surface elevation.** In dark interfaces, closer surfaces get progressively
  lighter; let that carry hierarchy instead of heavy shadows.
- **60:30:10 rule.** About 60% dominant color, 30% secondary, 10% accent. Save
  the accent for what should draw the eye.

## 5. Speed & responsiveness — never feel broken
- **Doherty threshold.** Acknowledge input in < 100 ms; finish or show progress
  within 300 ms (400 ms is the hard limit). Over ~1 s, show a progress indicator.
- **Optimistic UI.** Show the result right away when success is likely;
  roll back clearly on failure.
- **Skeletons over spinners** for content loads, shaped like the real content.
- **No layout shift.** Reserve space for images, async content and error text.

## 6. Layout & ergonomics — easy to hit, easy to find
- **Fitts's law.** Bigger, closer targets are faster to hit. Put frequent
  actions near where the pointer or thumb already is.
- **Bigger hit areas.** The clickable zone can be bigger than it looks:
  ≥ 44×44 pt (iOS) / 48×48 dp (Android) / 24×24 px minimum on web, with space
  between targets.
- **Keep the main button in the same spot** across steps and screens so
  muscle memory works.
- **Jakob's law.** People expect your app to work like the others they use;
  don't reinvent back, close, search or settings.

## 7. Choices & mental effort — make it easy to think
- **Cognitive load.** The brain can only juggle so much at once. Remove anything
  that doesn't help the current task: extra text, decoration, decisions.
- **Hick's law.** More choices = slower decisions. Cut options, group the rest
  and recommend one.
- **Miller's law.** People hold about 7 (±2) things in working memory. Chunk
  long lists, numbers and steps into small groups.
- **Progressive disclosure.** Show the basics first and the rest when asked,
  behind a clearly labeled control.
- **Recognition over recall.** Picking is easier than remembering. Show recent
  items, suggestions and earlier answers where they are needed.
- **Pareto principle.** About 20% of features get 80% of the use. Find that 20%
  and make it the fastest, most visible path.
- **Occam's razor.** If both designs work, pick the one with fewer parts.
- **Tesler's law.** Some work can't be removed, so let the app do it: detect,
  prefill, calculate and convert for the user.
- **Default effect.** Most people keep what's already selected. Preselect what
  serves most users best, and never preselect consent or extra cost.
- **Paradox of the active user.** People skip instructions and dive in. Teach
  inside the task with hints, examples and safe undo, not an upfront tour.

## 8. Forms & errors — help people finish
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

## 9. Navigation & state — respect where people were
- **Preserve scroll position and state.** Back returns people exactly where
  they were: scroll, filters, tabs, expanded rows, half-typed input.
- **Empty states teach.** Say why it's empty and what to do next, with the
  action right there. "No results" alone is a dead end.
- **Explain disabled controls.** Say what's missing ("Add a title to
  publish") instead of a silent greyed-out button, or keep it enabled and
  validate on press.
- **Make system status visible.** Saving, synced, offline, failed: always
  show it, near where it matters.

## 10. Safety — protect against mistakes
- **Separate destructive actions.** Keep delete away from save/continue, style
  it differently, never as the default.
- **Prefer undo to confirm.** A toast with Undo beats an "Are you sure?" for
  reversible actions; save confirmation dialogs for the truly irreversible,
  and name the consequence ("Delete 12 photos").

## 11. Motivation & memory — make it worth finishing
- **Goal-gradient effect.** The closer the goal, the harder people push. Show
  what's left and count steps already done.
- **Zeigarnik effect.** Unfinished tasks stay on the mind. Save drafts and offer
  "Continue where you left off", without nagging.
- **Parkinson's law.** Work fills the time you give it. Keep tasks short, state
  how long they take and use autofill to beat that estimate.
- **Peak-end rule.** The big moment and the end decide how it felt. Fix the worst
  moment first, then make success and goodbye screens good.
- **Aesthetic-usability effect.** Pretty designs feel easier to use. Polish earns
  patience, but it can hide real problems, so test what people do.

## 12. Readability & accessibility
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
- Honesty beats persuasion: no fake progress, false urgency or defaults that
  work against the user.
- Platform conventions beat cleverness unless you have a strong reason.
- When unsure, ask: *does the user always know what happened, where they are,
  and what to do next?*
