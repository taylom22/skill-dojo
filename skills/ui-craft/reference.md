# UI Craft: reference

Details for each rule in [SKILL.md](SKILL.md): why it matters, numbers to use,
and how to implement it. Headings match the rule names in SKILL.md.

---

## 1. Motion & feedback

### Confirm with motion
**Why:** A silent state change makes people wonder if anything happened, so they
click again or leave. A small physical reaction closes the loop.
**How:**
- Scale pulse on the triggering element: `1 → 1.06 → 1` over ~200 ms, or a
  check mark that draws in.
- Bump counters (cart badge, likes) with a quick scale or slide of the digit.
- Pair with haptics on mobile (light impact on success, notification-error on
  failure).
- Keep it proportional: a toggle gets a twitch, a completed purchase gets a moment.

### Morph, don't swap
**Why:** When an element is replaced, the eye has to search for the new one.
When the same element grows or moves, the eye follows it and the user keeps
context (object constancy).
**How:**
- Card → detail view: expand the card into the page (shared-element transition).
- Button → loading → done: the same button changes width and content.
- Web: View Transitions API (`view-transition-name`), FLIP technique, or
  Framer Motion `layout` / `layoutId`. SwiftUI: `matchedGeometryEffect`.
  Compose: `SharedTransitionLayout`.
- Animate `transform` and `opacity`, not `width/height/top`, for smoothness;
  use FLIP to fake size changes with transforms.

### Crossfade icons with blur
**Why:** A one-frame swap (play → pause, copy → check) looks like a rendering
glitch. Blurring during the crossfade hides the mismatch so the eye reads one
shape becoming another.
**How:** Stack both icons. Outgoing: `opacity 1→0`, `filter: blur(0→4px)`,
`scale 1→0.8`. Incoming: the reverse. ~150–200 ms, ease-out. In SwiftUI,
`.contentTransition(.symbolEffect(.replace))` does this for SF Symbols.

### Grow popovers from their button
**Why:** Growing from the trigger shows where the popover came from and what it
belongs to. Growing from its own center makes it look unrelated.
**How:**
- Set `transform-origin` to the corner or edge nearest the trigger, then animate
  `scale(0.95) → 1` with opacity over 150–200 ms. Don't start at `scale(0)`.
- The origin must follow the placement when the popover flips. Radix exposes it
  as `var(--radix-popover-content-transform-origin)` (each component has its own).
- Close back toward the same point. Centered dialogs with no visual anchor can
  keep a center origin.

### Roll numbers, don't swap
**Why:** A swapped number is easy to miss. Rolling shows that it changed, and
the direction shows whether it went up or down.
**How:**
- Put each digit in an `overflow: hidden` box and move a 0–9 column with
  `translateY`. Roll only the digits that changed.
- Use `font-variant-numeric: tabular-nums` so the width doesn't jitter.
- SwiftUI: `.contentTransition(.numericText(value:))`. Web: the NumberFlow library.
- Good for totals, prices, counters and steppers. Skip it for values that update
  several times a second. Give screen readers the plain final value, not the
  digit columns.

### Rubber-band past edges
**Why:** Real objects resist and bounce; a dead stop at a boundary feels like
the app froze. Resistance tells the user "this is the end" without a message.
**How:**
- Apply diminishing displacement past the limit, e.g.
  `offset = limit + (overshoot * 0.55) / (1 + overshoot / dimension)`,
  then spring back on release.
- Applies to scroll ends, carousels, bottom sheets, sliders and drag handles.
- Native scroll already does this on iOS; don't disable it with
  `overscroll-behavior: none` unless you're replacing it.

### Enter with masks
**Why:** A fade says "this was always here, now visible". A wipe or clip says
"this just arrived" and gives the entrance a direction.
**How:** Animate `clip-path: inset(0 100% 0 0) → inset(0 0 0 0)`, or a
`mask-image` gradient position. Text reveals line by line from behind an
`overflow: hidden` line box. Use for hero content, headlines, panels, and
images loading in; keep tooltips and menus to quick fades/scales.

### Hover the parent, move the child
**Why:** If the hovered element moves itself, its edge can slide out from under
the pointer. Hover ends, it moves back, hover starts again, and it flickers.
**How:** Keep the hit area still and move an inner element:
```css
@media (hover: hover) and (pointer: fine) {
  .card:hover .card-inner { transform: translateY(-4px); }
}
.card-inner { transition: transform 200ms ease-out; }
```
Tailwind: `group` on the parent, `group-hover:` on the child.

### Turn hover off on touchscreens
**Why:** Touch browsers emulate hover on tap, so the style sticks until the next
tap somewhere else and looks like a selected state.
**How:**
- Put hover styles inside `@media (hover: hover) and (pointer: fine)`.
- Give touch its own feedback with `:active` press states.
- Never hide an action or information behind hover alone. Show it on touch, and
  reveal it on `:focus-visible` for keyboards.

### Animate less the more it's used
**Why:** Delight wears off after a few uses; latency doesn't. Animation on a
high-frequency action becomes a tax.
**How:**
| Frequency | Example | Motion |
|---|---|---|
| Once / rare | Onboarding, first success, upgrade | Rich, 400–800 ms is fine |
| Occasional | Opening a modal, switching views | 200–300 ms |
| Constant | Command palette, typing, keyboard shortcuts, list navigation | 0–120 ms or none |
Keyboard-triggered actions should usually skip animation entirely.

### Respect reduced motion
- CSS: `@media (prefers-reduced-motion: reduce)`; SwiftUI:
  `accessibilityReduceMotion`; Android: animator duration scale.
- Replace movement, scale and parallax with opacity or instant changes. Keep
  essential feedback (state still changes visibly).
- Avoid large-area motion, parallax and autoplay loops by default; no flashing
  more than 3 times per second.

---

## 2. Animation craft

Disney's 12 principles of animation, translated for interfaces. In UI they
should be felt, not noticed: most of these are a few percent and a few
milliseconds. Use them fully on rare moments, lightly on common ones, and not
at all on constant ones (see *Animate less the more it's used*).

### Snappy timing
**Why:** Duration sets the feel more than any curve. Slow UI animation reads as
lag; too fast reads as a glitch.
- Small elements (icons, toggles, press states, popovers): 100–200 ms.
- Medium (large menus, cards, panels): 200–300 ms.
- Large / full-screen: 300–400 ms; only rare, celebratory moments go longer.
- Exits ~20–30% shorter than entrances.

### Slow in, slow out
**Why:** Nothing physical starts or stops instantly; linear motion looks
mechanical.
- Enter and exit: ease-out, e.g. `cubic-bezier(0.16, 1, 0.3, 1)`. The fast start
  responds to the user at once. Ease-in starts slowly, so even a dismissal
  feels delayed.
- Moving or resizing on screen (A → B): ease-in-out, e.g.
  `cubic-bezier(0.65, 0, 0.35, 1)`. It speeds up and slows down like a real object.
- Gestures and drags: springs that carry the release velocity
  (e.g. stiffness ~300–400, damping ~30; SwiftUI `.snappy`/`.smooth`).
- Linear only for continuous things: progress bars, spinners, marquees.

### Stagger in order
**Why:** Items arriving together give the eye no starting point. A short chain
leads it through them in order.
**How:**
- Delay each item by 20–40 ms. Stop adding delay after ~6–8 items so the last
  ones don't feel late.
- Follow reading order or importance: heading, then text, then button. From a
  trigger, start with the item nearest to it.
- Never block input while the chain plays. Exits usually go together, without
  a stagger.

### Pose to pose
**Why:** Define the key states and let interpolation do the in-betweens; it
keeps motion consistent and easy to change.
**How:** Design the start and end state (and at most one middle key, e.g. an
overshoot), then animate between them with a transition, keyframes or a
spring. State-driven animation (CSS transitions on class change, Framer Motion
`animate`, SwiftUI `withAnimation`) is pose to pose by nature. Make it
interruptible: a second input re-targets from the current position instead of
waiting or jumping.

### Moving in arcs
**Why:** Living things move in curves; straight-line diagonal travel looks robotic.
**How:** For elements that travel a long way (a card flying to a cart, a FAB
expanding into a sheet), animate x and y with different easing or use
`offset-path` / a motion path. Skip it for short, simple moves.

### Lift mid-air
**Why:** An element sliding flat across others looks like it cuts through them.
Scale and shadow show that it passes above.
**How:**
- At the peak: `scale(1.03–1.08)` and a larger, softer, more offset shadow.
  Return both to rest on landing.
- For drags, lift on pickup, hold while dragging and settle on drop.
- Animating `box-shadow` repaints every frame. Put the raised shadow on a
  pseudo-element and fade its `opacity` instead.
- Raise the `z-index` for the whole trip.

### Anticipation
**Why:** A small wind-up prepares the eye for a big action and makes it read
as intentional.
**How:** Scale to ~0.95 on press before an element launches or expands; pull
back a few pixels before a swipe-away; a slight dip before a modal rises.
Keep it 50–100 ms. The press state itself is anticipation: show it on
pointer-down.

### Squash and stretch
**Why:** Deformation shows weight and material; rigid objects look weightless.
**How:** On press, squish slightly (`scaleX 1.04, scaleY 0.96`); on landing or
a bounce, stretch in the direction of travel then settle. Keep volume roughly
constant and the effect subtle (≈ 2–8%). Avoid on text-heavy elements: it blurs
legibility.

### Follow through & overlapping action
**Why:** When the main body stops, loose parts keep moving; it makes motion
feel continuous and physical.
**How:** A small overshoot and settle on arrival (springs do this for free);
children of a panel arrive 20–60 ms after the container; a sheet's handle or
contents settle just after the sheet stops; a toggle knob overshoots slightly.

### Secondary action
**Why:** A small supporting motion reinforces the main one and adds life.
**How:** A check mark draws in as the button pulses; a heart pops particles as
it fills; an arrow icon nudges as a row expands. It must support, not compete:
smaller, shorter, and starting with or just after the main action.

### Exaggerated feedback
**Why:** Literal, physically accurate motion is often too subtle on a screen.
Pushing it a bit past real makes the moment register.
**How:** Overshoot a scale to 1.1 instead of 1.02 for a success; shake an
invalid field a little harder than "realistic" (≈ 3–4 cycles, 6–10 px, 300 ms).
Scale exaggeration to rarity: big for "payment sent", none for "next item".

### Solid depth
**Why:** Flat elements with consistent depth cues are easier to parse: what's
on top, what's interactive, what moved.
**How:** One consistent light source for shadows; an elevation scale where
higher = more transient or more important (menus > cards > page); layered
motion (foreground moves more than background); subtle perspective on 3D
flips. Use elevation changes as feedback (a card lifts when dragged). For the
static styling, see *Three-layer depth* and *Surface elevation*.

### Staging
Same idea as *Stage the focus*: one thing moves or speaks at a time. Don't
animate several unrelated things at once; sequence them.

### Stay on the GPU
**Why:** A browser may move an element to its own GPU layer when an animation
starts and back when it ends. The two render text and edges slightly
differently, which shows as a shake or a 1 px jump.
**How:**
- Animate `transform` and `opacity`. `top`, `left`, `width` and `margin` trigger
  layout on every frame.
- Add `will-change: transform` to the element that shakes, so it stays on its
  layer before, during and after the motion.
- Use it only where needed. Each layer costs memory, and it can make text
  softer, so never apply it to everything.
- In Framer Motion, the `x`, `y` and `scale` shorthands may run on the main
  thread. Animate the full `transform` string if they stutter under load.
- If it still shakes, look for layout changes or JavaScript work during the
  animation in the devtools performance panel.

### Overall appeal
**Why:** Users can't name what's wrong with a stiff interface, but they feel
it. Appeal is the sum of all the above done consistently.
**How:** Use a small shared set of durations, easings and springs (motion
tokens) across the product. Review motion at full speed and slowed down 10×
(browser devtools animation panel, iOS "Slow Animations"); look for jumps,
flicker, misaligned starts and things that move for no reason.

---

## 3. Focus & hierarchy

### Stage the focus
**Why:** Attention is limited. When one thing matters, competing elements
compete with it.
**How:** Scrim behind modals (black at ~30–50% opacity, optional backdrop blur);
dim sibling rows while one is edited; spotlight cutouts in onboarding; lower
contrast on secondary chrome. Restore everything on exit.

### One primary action per view
Make the main action the only filled/high-contrast button. Secondary actions
are outlined or ghost; tertiary are text links. If two actions look equally
primary, users stall (Hick's law again).

### Make selected states obvious
At least two cues: check mark or radio dot **plus** a border, weight or
background change. Color-only selection fails for color-blind users (≈8% of
men) and on bad screens. Also expose state to assistive tech
(`aria-selected`, `aria-pressed`, `aria-checked`).

### Von Restorff effect
**Why:** In a set of similar items, the different one is noticed and remembered.
**How:**
- Give one item per view the contrast: the recommended plan, the primary
  button, the unread row. Two or three highlights cancel each other out.
- Use size, weight, shape or position as well as color.
- Don't make it look like an ad; people skip things that do.
- Review check: what stands out first? If it isn't what matters most, fix that.

### Serial position effect
**Why:** People remember the start and end of a list better than the middle.
**How:**
- Tab bars and navs: the most used destinations go first and last.
- Onboarding and feature lists: strongest point first, second strongest last.
- Long pages: repeat the key action at the end.
- Keep an expected order (alphabetical, by date, by size) when people scan for
  a known item.

### Law of Prägnanz
**Why:** The eye reduces what it sees to the simplest form it can. Complex shapes
take longer to decode.
**How:** Icons should read at their smallest size as a silhouette. Align edges to
few shared lines, so a layout reads as a few blocks and not many pieces. Prefer
simple chart types. Remove an outline, divider or detail and see if anything
is lost.

### Group by proximity
Space inside a group < space between groups; a common rule is 1:2 or more.
Take the values from the spacing scale (see *4-point spacing*). Reach for borders and cards
only when whitespace isn't enough.

### Law of common region
**Why:** A shared boundary groups things even more strongly than closeness.
**How:**
- Put an item's image, text and actions in one card. Keep a control inside the
  region it affects, such as table filters in the table's header.
- A light background tint is often enough; a border and a shadow too is usually
  one signal too many.
- Avoid boxes inside boxes inside boxes. Past two levels, go back to spacing.

### Uniform connectedness
**Why:** A visible link makes things look related even when they are far apart.
**How:** Connect steps in a stepper, events in a timeline, replies in a thread,
and parents with children in a tree. Join the active tab to its panel, and a
popover to its trigger with an arrow. Don't draw lines between things that
aren't related.

### Law of similarity
**Why:** People learn one element and expect its lookalikes to behave the same.
**How:**
- One style per role: every link looks like a link, every destructive button
  like the others. Use shared components rather than copies.
- Things that act differently must look different. Non-clickable cards and tags
  shouldn't share the style of clickable ones.
- Keep the accent color for interactive things if that is what it means elsewhere.

---

## 4. Visual system

### Concentric border radius
**Why:** With the same radius on both, the gap between the two curves gets
thicker at the corners and the inner element looks misfitted.
**How:** `inner radius = outer radius − padding`. Include the border width in
the padding if the outer element has one.
```css
.card { --r: 20px; --p: 8px; border-radius: var(--r); padding: var(--p); }
.card > .media { border-radius: max(0px, calc(var(--r) - var(--p))); }
```
- Going the other way, `outer = inner + padding`.
- If the padding is close to or larger than the outer radius, the result is
  near zero. The corners are then too far apart to relate visually, so use a
  small radius from your scale instead.
- SwiftUI: use `style: .continuous` on both shapes.

### 4-point spacing
**Why:** Random values (13, 18, 22) look like mistakes even when nobody can
name them. A shared step gives rhythm and ends debates over 1 px.
**How:**
- Scale: 4, 8, 12, 16, 24, 32, 48, 64. Define it as tokens; Tailwind's default
  whole-number steps already follow it (`p-1` = 4 px, `p-4` = 16 px).
- Typical use: 4–8 inside a control, 12–16 inside a card, 24–32 between groups,
  48+ between page sections.
- Apply it to margins, padding, gaps, and where practical control heights and
  line heights (16 px text on a 24 px line).
- Exceptions: 1 px borders and small optical corrections, such as nudging a
  play icon to look centered.

### Three-layer depth
**Why:** One shadow looks like a blurry smudge. Real objects cast a wide soft
shadow, a dark tight one where they touch the surface, and catch light on
their top edge.
**How:** Starting point for a light theme:
```css
box-shadow:
  0 8px 24px rgb(0 0 0 / 0.08),          /* ambient: wide and soft */
  0 1px 3px rgb(0 0 0 / 0.12),           /* contact: tight, darker */
  inset 0 1px 0 rgb(255 255 255 / 0.6);  /* edge highlight */
```
- Light comes from above everywhere: shadows fall down, highlights sit on top.
- To raise an element, grow the ambient blur and offset and soften the contact
  shadow. Define 2–4 levels as tokens, not one-off shadows.
- The highlight only shows on a tinted or dark fill; on pure white it
  disappears. In dark themes drop it to ~5–10% white.
- Reserve it for things that are raised. If every box floats, none does.

### Surface elevation
**Why:** Shadows barely show on dark backgrounds. Lighter surfaces read as
closer to the viewer, as if catching more light.
**How:**
| Level | Use | Example |
|---|---|---|
| 0 | Page background | `#121212` |
| 1 | Cards, sidebar | `#1c1c1c` |
| 2 | Menus, popovers | `#262626` |
| 3 | Dialogs, dragged items | `#303030` |
- Keep steps small and even, and keep the same hue throughout (tint the greys
  if the brand does).
- Start from a dark grey rather than pure black if you need room for layers.
- Recheck text contrast on the lightest surface, where light text is weakest.
- Add a 1 px border of ~8% white if neighbouring levels are hard to tell apart.

### 60:30:10 rule
**Why:** Equal amounts of every color leave nothing dominant, so the eye has
nowhere to land. Uneven proportions feel balanced and keep the accent special.
**How:**
- 60% dominant: page background and large surfaces, usually a neutral.
- 30% secondary: cards, sidebars, headers, supporting blocks.
- 10% accent: primary button, links, active states, key highlights.
- The numbers are a guide to visual weight, not something to measure. Many good
  product UIs use far less than 10% accent.
- Semantic colors (error, warning, success) sit outside the split; use them
  only for their meaning.
- Quick check: squint or blur a screenshot. The accent should mark the main action.

---

## 5. Speed & responsiveness

### Doherty threshold
| Time | Perception | What to do |
|---|---|---|
| < 100 ms | Instant | Direct feedback: pressed state, ripple, caret |
| ≤ 300 ms | Keeps flow (target) | Complete the action, or show it's working |
| 400 ms | Doherty's original limit | Past this, people feel the system is slow |
| ~1 s | Noticeable wait | Show a spinner or inline progress |
| > 10 s | Attention leaves | Determinate progress, estimate, let them do other things |
Press states should appear on pointer-down, not on release.

### Optimistic UI
Apply the change locally (like, reorder, rename, send message) and sync in the
background. On failure, revert visibly and say why with a retry. Don't use it
for payments or irreversible operations.

### Skeletons over spinners
Skeletons matching the final layout make waits feel shorter and prevent shift.
Show nothing for the first ~200–300 ms (to avoid flashes on fast loads), then the
skeleton. Use a subtle shimmer or none at all (reduced motion).

### No layout shift
Set `width`/`height` or `aspect-ratio` on media; reserve space for async
content, banners and inline error messages; avoid inserting content above
what the user is reading. Target CLS < 0.1 on the web.

---

## 6. Layout & ergonomics

### Fitts's law
Time to hit a target grows with distance and shrinks with size. So: make
primary targets large, put actions next to the thing they act on, use screen
edges and corners (infinitely deep on desktop), and place mobile primary
actions in the thumb zone (bottom half). Make the whole row/card clickable,
not just the text.

### Bigger hit areas
The clickable zone can be bigger than it looks. Targets: 44×44 pt iOS,
48×48 dp Android, WCAG 2.2 minimum 24×24 CSS px (44 recommended). Keep the
visual small if you like and extend the hit area: padding, a negative-inset
`::before` pseudo-element, `contentShape` in SwiftUI, `minimumInteractiveComponentSize`
in Compose. Leave ≥ 8 px between adjacent targets so the enlarged areas don't
overlap.

### Keep the main button in the same spot
Same position across wizard steps, dialogs and screens (e.g. always
bottom-right, or always a full-width bottom bar on mobile). Don't let it jump
when content length changes: pin it in a footer. Keep button order consistent
with the platform (macOS/iOS: primary on the right; Windows varies).

### Jakob's law
Users expect your product to work like the ones they already use. Use standard
patterns for navigation, search, back, close (×) top-right, settings, pull to
refresh, swipe actions. Innovate where it creates real value, not on the basics.

---

## 7. Choices & mental effort

### Cognitive load
**Why:** Attention spent working out the interface is not spent on the task.
**How:**
- For each element, ask what breaks if it goes. If nothing does, remove it.
- One main question or decision per step in demanding flows.
- Use plain words and familiar patterns; every new term or gesture has a cost.
- Keep related information together, so nobody compares across tabs from memory.
- Less load doesn't mean less information. Experts often need dense screens;
  make those well ordered rather than sparse.

### Hick's law
Decision time grows with the number of choices. Cut items you can, group the
rest (chunk into ~5–7), show the most common first, set smart defaults, and
move advanced options out of the way (see *Progressive disclosure*). Search beats
long menus.

### Miller's law
Working memory holds about 7 ± 2 items (newer research says closer to 4
chunks), so don't make people remember things across screens and do chunk:
- Format long numbers: `4242 4242 4242 4242`, `(555) 123-4567`, codes as `ABC-123`.
- Group long menus and settings into labelled sections of a few items.
- Break long forms into steps; show the relevant info where it's needed
  instead of making users recall it from a previous screen (see
  *Recognition over recall*).
It is not a rule that menus must have ≤ 7 items; it's about what people must
hold in their heads at once.

### Progressive disclosure
**Why:** Beginners see something manageable, and experts still reach everything.
**How:**
- Decide what is basic from real usage, not from what was built first.
- Label the control by its content ("Shipping options"), not just "More".
- Stay at one extra level where you can; people get lost in deeper ones.
- Never hide what people need to decide: price, errors, consequences.
- Keep a section open if it holds a changed value or an error.

### Recognition over recall
**Why:** Spotting the right answer takes less effort than producing it from memory.
**How:**
- Offer recent items, autocomplete, pickers with previews and saved addresses.
- Label icons; only a few, such as search and close, are widely known.
- Carry context forward: show the order summary at payment and the active
  filters above the results.
- Show keyboard shortcuts next to their menu items, so people learn them.
- For long lists, add search with suggestions instead of a huge dropdown.

### Pareto principle
**Why:** Use is concentrated. Treating all features equally slows the common ones.
**How:** Find the top tasks in analytics or support requests; without data, state
your assumption. Give those tasks the best position, fewest steps and most
polish. Move the rest to menus or settings. The 80/20 split is a rough pattern,
not a target, and rarely used is not the same as unimportant: export, account
deletion and accessibility options must stay easy to find.

### Occam's razor
**Why:** Every part must be learned, built, tested and maintained.
**How:** Compare options that solve the same problem and take the one with fewer
screens, controls and states. Try removing before adding: a better default can
replace a setting, and a clearer label can replace a tooltip. It applies only
when both work; don't cut something people need.

### Tesler's law
**Why:** Every task has complexity that can't be removed, only moved. Solving it
once in the app saves every user from solving it each time.
**How:**
- Detect time zone, currency and card type. Fill in city from the postal code.
- Calculate totals, tax and end dates. Accept any reasonable import format.
- Don't ask for what you already know or can work out.
- Show what the app decided and let people correct it.

### Default effect
**Why:** Changing a setting takes effort, and people read a default as advice.
**How:**
- Choose what most users would pick if they thought about it, or their last choice.
- Make defaults safe: private over public, and reversible over permanent.
- Leave it blank when a wrong guess is costly or personal.
- Never preselect marketing consent, paid add-ons or data sharing. That is a dark
  pattern, and in some places illegal.

### Paradox of the active user
**Why:** People want to get their task done now, even if reading first would save
time later.
**How:**
- Make the first screen usable without a tour. Let people try before setup or
  sign-up where possible.
- Put each hint where and when it is needed, one at a time, and dismissible.
- Use sample data, templates and teaching empty states.
- Assume wrong turns: make exploring safe with undo and easy ways back.
- Never rely on an intro for something critical; build it into the step itself.

---

## 8. Forms & errors

### Labels above inputs
Placeholders disappear on typing, have low contrast, and are often skipped by
screen readers. Use a persistent label above (fastest to scan in one vertical
line); placeholders only for format examples. Mark optional fields rather than
required ones when most are required. Use the correct `type`, `inputmode` and
`autocomplete` attributes.

### Errors explain the fix
Good error = what happened + how to fix it, in plain words, next to the field:
- ✗ "Invalid email" → ✓ "Enter an email like name@example.com"
- ✗ "Error 422" → ✓ "That username is taken. Try mason-t or mason22."
- ✗ "Password invalid" → ✓ "Use at least 8 characters, including a number."
Show requirements **before** the user fails them. Icon + text + color, not
color alone. On submit, focus the first invalid field and summarize at the top
for long forms. Link errors with `aria-describedby`.

### Validate at the right time
Validate on blur (or after the user pauses), not on each keystroke; don't show
"invalid" while they're still typing. Once a field is in error, re-validate on
input so the error clears as soon as it's fixed. Never clear fields on error.

### Postel's law
"Be liberal in what you accept, conservative in what you send": accept messy
input, give back clean output. Accept spaces/dashes in phone and card numbers,
trim whitespace, be case-insensitive for emails and codes, parse dates typed as
"3/4", "Mar 4" or "tomorrow", allow paste into every field including OTP and
passwords. Then normalize and display it cleanly (format the number, show the
parsed date) so the user can see what you understood. Format for the user
rather than rejecting.

### Show progress in multi-step flows
Show "Step 2 of 4" with step names, or a stepper. Keep steps short; ask easy
questions first. Allow going back without losing data; autosave long flows.
Show the total commitment up front ("takes about 2 minutes").

---

## 9. Navigation & state

### Preserve scroll position and state
Back should restore scroll, filters, sort, tab, expanded items and input.
Web: keep state in the URL (filters, tabs, pagination), rely on browser scroll
restoration, and avoid re-fetching lists that reset position. Mobile: keep
navigation stacks alive rather than rebuilding screens. Infinite scroll needs
special care: cache loaded pages.

### Empty states teach
An empty state has three parts: what this place is for, why it's empty now,
and the next action (a button that does it). Distinguish first-use ("No projects
yet — Create your first project"), no-results ("No matches for 'foo' — Clear
filters / check spelling"), and error ("Couldn't load — Retry").

### Explain disabled controls
A greyed-out button with no reason makes people hunt. Either show the reason
next to it ("Add at least one item to check out"), use a tooltip (not touch-
friendly — prefer inline text), or keep the button enabled and show what's
missing on press. Disabled buttons also often fail contrast and are skipped by
keyboard focus.

### Make system status visible
Show saving / saved / offline / sync-failed near the thing affected. Prefer
inline status over global toasts for local changes. Toasts: short, dismissible,
not for critical errors (those need to persist).

---

## 10. Safety

### Separate destructive actions
Physical distance from save/continue, different style (red text or outlined, not
the primary filled button), never the default or Enter-key action. In menus,
put destructive items last with a divider. Require typing the name only for
large, irreversible destruction (deleting a repo or account).

### Prefer undo to confirm
Confirmation dialogs get clicked through by habit. For reversible actions
(archive, delete to trash, remove from list), act immediately and show an Undo
toast for ~5–10 s. Use a dialog only when the action can't be undone, and make
its button name the consequence ("Delete 12 photos", not "OK").

---

## 11. Motivation & memory

### Goal-gradient effect
**Why:** Effort rises as the finish gets closer.
**How:**
- Show progress toward a clear end, and near it switch to what's left: "1 step to go".
- Count real work already done: signing up can be step 1 of a setup checklist.
- Split a long goal into milestones, so a finish is always near.
- Progress must be true. Don't add steps near the end or stall a bar at 99%.

### Zeigarnik effect
**Why:** An open task tends to pull people back to it. Evidence for better memory
is mixed; the urge to resume is better supported.
**How:**
- Autosave, and show unfinished work where people return: drafts, "Continue
  watching", a setup checklist with open items.
- Resume at the exact step with the data intact.
- Let people dismiss or finish the list. Permanent badges and invented tasks
  create stress, not motivation.
- Close the loop clearly when it is done, so people can let go.

### Parkinson's law
**Why:** Open-ended tasks expand. A clear, small scope helps people finish.
**How:**
- State the expected time ("About 2 minutes") and keep to it.
- Shorten the task itself with autofill, saved details and fewer fields.
- Suggest limits where they help: a 25-minute default meeting, a character count.
- Don't use fake countdowns. Where a real time limit exists, warn people and let
  them extend it, because some need longer.

### Peak-end rule
**Why:** People judge an experience mostly by its most intense moment and its end,
not by the average.
**How:**
- Map the flow and find the worst moment (a payment error, a long wait). Fix it
  first; a bad peak counts too.
- Pick one positive peak, such as the first result, and spend the polish there.
- End well: confirm what happened, say what comes next and offer a useful action.
- Include the unhappy endings. Cancelling and signing out should be easy and polite.

### Aesthetic-usability effect
**Why:** People see attractive interfaces as easier to use and forgive small
problems in them.
**How:**
- Polish the first screen people see; it sets their expectations.
- Consistency in spacing, type and alignment does more than decoration.
- In testing, trust what people do over what they say. "It looks great" can come
  from someone who just failed the task.
- Fix usability problems first; looks only cover for small ones.

---

## 12. Readability & accessibility

### Readable line length
45–75 characters per line (≈65 ideal) for body text: `max-width: 65ch`. Long
lines make eyes lose their place on return and encourage skimming. Pair with a
line-height of ~1.4–1.6 and a body size of ≥ 16 px on the web.

### Contrast
WCAG AA: 4.5:1 for normal text, 3:1 for large text (≥ 24 px, or ≥ 18.66 px
bold) and for UI components and focus indicators. Check both light and dark
themes, and placeholder and disabled text.

### Visible focus + full keyboard support
Every interactive element reachable with Tab in a logical order, operable with
Enter/Space, and Escape closes overlays. Use `:focus-visible` for a clear ring
(≥ 2 px, ≥ 3:1 contrast). Trap focus in modals and return it to the trigger on
close. Use semantic elements (`button`, `a`, `label`) before ARIA.

### Never rely on color alone
Errors get an icon and text; links get underlines or weight; charts get labels,
patterns or direct annotation; status dots get a text label.

### Write for scanning
People scan in F/Z patterns and read the first few words. Front-load key
information, use sentence case, keep headings descriptive, and make button
labels verbs that say the outcome ("Send invoice"). Keep the same word for the
same thing everywhere.

---

## Review output template

When auditing a UI, report findings like this, most severe first:

```
[Errors explain the fix] Signup form, email field
Problem: shows "Invalid input" in red only, after each keystroke.
Fix: validate on blur; message "Enter an email like name@example.com" with an
icon, linked via aria-describedby.
```
