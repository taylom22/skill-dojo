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
- Small elements (icons, toggles, press states): 100–200 ms.
- Medium (menus, popovers, cards): 200–300 ms.
- Large / full-screen: 300–400 ms; only rare, celebratory moments go longer.
- Exits ~20–30% shorter than entrances. Stagger lists by 20–40 ms per item,
  capped after ~6–8 items.

### Slow in, slow out
**Why:** Nothing physical starts or stops instantly; linear motion looks
mechanical.
- Enter: ease-out, e.g. `cubic-bezier(0.16, 1, 0.3, 1)` (fast start, gentle stop).
- Exit: ease-in, e.g. `cubic-bezier(0.7, 0, 0.84, 0)`.
- Moving on screen (A → B): ease-in-out.
- Gestures and drags: springs that carry the release velocity
  (e.g. stiffness ~300–400, damping ~30; SwiftUI `.snappy`/`.smooth`).
- Linear only for continuous things: progress bars, spinners, marquees.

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
flips. Use elevation changes as feedback (a card lifts when dragged).

### Staging
Same idea as *Stage the focus*: one thing moves or speaks at a time. Don't
animate several unrelated things at once; sequence them.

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

### Group by proximity
Space inside a group < space between groups; a common rule is 1:2 or more.
Use a spacing scale (4/8 px base) consistently. Reach for borders and cards
only when whitespace isn't enough.

---

## 4. Speed & responsiveness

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

## 5. Layout & ergonomics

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

### Hick's law
Decision time grows with the number of choices. Cut items you can, group the
rest (chunk into ~5–7), show the most common first, set smart defaults, and
move advanced options behind "More" / progressive disclosure. Search beats
long menus.

### Miller's law
Working memory holds about 7 ± 2 items (newer research says closer to 4
chunks), so don't make people remember things across screens and do chunk:
- Format long numbers: `4242 4242 4242 4242`, `(555) 123-4567`, codes as `ABC-123`.
- Group long menus and settings into labelled sections of a few items.
- Break long forms into steps; show the relevant info where it's needed
  instead of making users recall it from a previous screen (recognition over
  recall).
It is not a rule that menus must have ≤ 7 items; it's about what people must
hold in their heads at once.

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

## 6. Forms & errors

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

## 7. Navigation & state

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

## 8. Safety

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

## 9. Readability & accessibility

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
