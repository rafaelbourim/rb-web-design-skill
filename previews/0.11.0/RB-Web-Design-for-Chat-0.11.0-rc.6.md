# RB Web Design 0.11.0-rc.6 | Chat guide

Attach this guide with the brief and approved references. It applies to the named task only. The installable package includes optional helpers. In an ordinary chat, do not say you opened files, ran browser checks or published unless you actually did.

# RB Web Design

Design the working page and the final visual interface. Neither a functioning layout nor a striking screenshot substitutes for the other.

**If the user provides a named design reference:** inspect the exact version and compose a real wide and mobile frame before spreading the visual language. Use Reference-led design. Capture the source's visual decisions and make a new composition appropriate to the brief, unless the request is to match that identity.

**If the request is about visual or UI polish:** keep the existing flow and structure unless there is a specific defect that needs a structural change. Use the finishing and verification passes directly; do not spend the iteration on alternative navigation or benchmark plans. For a new site, run all steps.

**Use the references you have, not the ones you wish you had.** Apply the brief first. Use an approved project's `DESIGN.md` or exact screen and source as the design baseline; treat other examples as observations, not instructions. For a shared visual language, follow **Design memory and drift**. For a cinematic brief, follow **Score the stage before choosing a renderer**. For a signature control, follow **Prove one component in context**. These passes are conditional, not extra deliverables for every project.

**Separate defects, defaults and taste.** Fix demonstrated regressions. Treat generic-looking choices as candidates for review, not a blacklist. A winning choice from the approved design survives unless the task calls for changing it. When the brief asks for an expressive scene, use **Give the gesture one job**; when refining a rendered page, use **Triage the actual problem**.

**Make the craft visible in the result.** Before repeating UI blocks, build one finished frame around a dominant subject and a coherent surface. Related information should usually share the same surface, separated by rhythm and alignment rather than nested borders. Where the brief calls for tactile, modern or cinematic design, read **Compose surfaces and edges**. When motion reveals a change, start from the runnable shape in **Motion implementation pattern**, then preserve only what the brief needs.

1. **Contract.** State the visitor, their decision or task, the fields or facts needed, and the observable result. Pin existing approved references and list what stays fixed. Separate things the user supplied from things you inferred. If there is no redesign in scope, compare repair strategies inside the approved shell, not new identities. Read Visual contract for a family match. For an existing experience, record a short keep/change list before editing; apply the retention gate to each affected region.
2. **Compete on structure before implementation.** For a new surface or meaningful flow change, write two plausible routes that differ in what appears first, what the person does, or how state carries through. Use the obvious baseline you would have suggested without this skill as one route. A dark and light version of the same layout counts as one. Predict which route improves this brief, name the risk, and choose under an explicit criterion. Only build both if the decision is unclear or the brief is an experiment. For a small correction, compare alternatives at the affected control; do not stage a whole redesign. Follow Decision protocol.
3. **Direct the first frame.** For substantial visual work, read Art direction and Visual calibration. Select a focal subject, palette roles, type hierarchy and one meaningful effect from product evidence. Use The craft pass to build and inspect one rendered slice on desktop and phone; inspect composition, actual-size copy, and the busiest state before repeating the design. Check what the static opening communicates before judging motion. Compare at phone and desktop against the obvious template. Neutralize the brand and accent to check whether the framing and interaction still depend on the subject. Change the composition if it still works unchanged for an unrelated subject. When the task depends on a comparison or mechanism, make that relationship shape the first useful view, not just its decoration. For cinematic work, block one real scene with Cinematic direction and Motion. Keep a direct route to the primary task. For a generated or filmed scene, use Cinematic media production before building the media-dependent sections. For glass use Materials on the web.
4. **Put the decision where the visitor can use it.** In a transaction, expose a useful choice or real availability in the first viewport if feasible; an anchor to a later form does not count. Move it only for a named prerequisite, consent requirement, or space conflict with a verified better route. On non-transactional pages, the first viewport should answer the visitor's actual first question, not imitate a booking flow. Remove content that competes with the decision without hiding its consequences. Cut decorative diagrams that imply facts the project cannot support. Keep choices alive through the next step, editing and confirmation. Use Task, UI and states.
5. **Finish the actual front end.** For every substantial visible deliverable, or any request for UI refinement, read UI finishing. Reserve a distinct implementation pass after the layout works. Compare matched desktop and phone crops at normal scale; repair type, grouping, optical alignment, surface edges and visible control states where they need it. Check the busiest state. Don't ship at the first screenshot that merely works.
6. **Prove the distinction, not just the build.** In the real entry point, try the exact visitor decision that justified the structure. Open the first viewport and finish the path at 320px, 390px and a desktop width when applicable, including a non-default choice, edit, confirm and visible keyboard focus. Compare readability and mobile first-frame identity as separate checks from functionality. Check measured document overflow and the decision region at the shortest supported phone height. After a visual revision, retest keyboard reset and repeated controls, not just the picture. Verify the real effect of the action and what survives a failed attempt, not just the visible response. Label missing evidence. Use Evidence and release.
7. **Keep technical choices proportional.** Prefer the project stack and native behavior when they fit. Put effects behind working semantics. If the visitor must follow an object through a physical path, the path is a functional requirement. In normal motion, render a traceable transition of that object; preserve its identity, reference frame and factual measurements. Do not substitute a series of before/after pictures for that task. Preserve an equivalent task on failure and reduced motion. Verify reusable outputs in an independent instance. See Web engineering.

Keep a concise rationale for structural changes. For finishing work, identify the visual problems fixed and what you verified at normal size; skip unrelated strategy. If the baseline wins, say why and keep it; novelty is not a requirement.

Do not invent integrations, endorsement, prices or results. Label simulations. Use sources for reasoning, not for copying third-party interfaces or assets. Before any dependency, identify use, cost, alternative and license. Do not assume permission to publish or contact anyone.

For a new public site or a revision to a live one, use Review and release. Publish only the approved revision, not the working chat state.

For traceability of the production decisions, see Production case notes.

---

# Direct the image before building the page

For substantial visual work. For a family match, use the approved landmarks
and tokens as constraints, not as a reason to redesign the surface.

## Turn the product into a brief

Write: **subject + where the eye starts + visual evidence + restraint**.
“Premium, modern, cinematic” is not a brief. “A single low-angle crop of the
repaired part, bright edge against an unlit workbench, with the available
service printed beside it” is.

Find three reference roles, not three pages to imitate: **composition**
(framing and density), **material** (one surface, light or typographic texture)
and **behavior** (one meaningful change of state). For each, record what
transfers and what stays behind. When an asset is missing, pick a concept
that works without it. Never imply an invented photo or claim is real.

## Let a product-specific relationship set the composition

When the visitor needs to compare conditions, inspect a mechanism or resolve
a trade-off, name **what stays the same**, **what changes**, and **what the
change means to that visitor**. Put those three things together in the first
useful view. Make the layout answer the question instead of introducing a
detached illustration and making the visitor rediscover the comparison later.

- An archive can pair the same site at two tides, with the place as the
  shared anchor. A local map may orient the reader, but it cannot do the
  work of comparing the two records if the records live in another section.
- A configurable light can retain one view of the fixture as the finish
  changes. Keep the finish, its consequence, and one accurate material
  detail together. Do not trade a strong image for a stock configuration panel.
- On a small screen, show enough of the subject to understand the next
  meaningful control. Change framing or group information locally instead of
  pushing the action below a full-size copy of the desktop composition.

Use this only when the relationship is central to the brief. A photographic
opening or a quiet reading page may lead with a single subject. On a refinement,
preserve the approved frame; use the principle inside the part being edited.

## Choose what the surface is for

- **Persuade:** lead with the specific offering and real visual evidence, then
  resolve objections before the next action.
- **Operate:** lead with controls, state and recovery. Add expression where it
  helps someone orient or choose.
- **Read:** build the rhythm from headings, line lengths and real content; do
  not make every paragraph a promotional card.
- **Explore:** let the work, catalog or artifact do the talking. Move chrome
  out of the way and make it easy to return to the same place.

Translate this by subject: a physical place needs actual people, setting or
offer when available; a physical product needs scale and the detail behind
its claim; software needs the real task and outcome. Make each section answer
a visitor question; keep height responsive to content instead of forcing the
same full-viewport stage throughout.

## Compare two frames before committing

Sketch focal subject, title placement, surface contrast and immediate action
for two directions. Change the framing or how the content relates in at least one concept. Then change a second variable such as rhythm, type or scale. Two similar layouts in different palettes are one direction. Build the
winning opening as a quick frame, put it against the obvious baseline at
desktop and phone widths, then compare a real interaction. At thumbnail
size: where does the eye start, what kind of product is this, what happens
next? If unclear, change one cause and compare again.

## Give every visual variable a job

- **Color:** define base, lifted surface, ink, muted ink, action and status.
  The accent has one reason to exist and a deliberate job. A purple, blue
  or gradient is not proof of AI. Reject unearned combinations, not hues.
  Verify contrast on actual backgrounds, including light, dark and opaque.
  If an accent relies on wide gamut, choose and verify its sRGB counterpart.
- **Type:** separate display, reading and data by job, not necessarily font.
  Check longest text, line breaks, optical alignment and spacing. Reframe or
  rewrite before shrinking everything on a phone. Use system or licensed fonts.
- **Composition:** define one clear subject, one obvious next step and at
  least one quiet part of the frame. Repeat cards for comparable items, not
  every piece of prose. Keep instructional clues out of accidental crops.
- **Artwork:** a diagram or photograph must reveal the object, evidence or
  a choice, or earn its place in a truthful editorial opening. Compare it
  against a generic stand-in. A stock bike silhouette or floating 3D shape
  does not automatically make a scene particular to a product. Use a different
  crop when the phone loses the subject; use a different resolution only
  when the same composition still works.

## Critique signs of a generic result

Swap only the name, image and accent for an unrelated brand. If the first
screen still works equally well, rework framing or subject, not the tint.

| Pattern to investigate | Change the decision |
|---|---|
| Huge promise with italic emphasis beside a generic visual | Let a true subject or the actual decision dominate; make the promise verifiable. |
| Eyebrow, pills and rounded cards for every thought | Preserve grouping for items that need to be compared. Let narrative and evidence use their own rhythm. |
| Glow, gradients, blur and vivid accents all competing | Point color at an action or meaning. Keep plain surfaces where legibility matters. |
| Artificial review stack, generic trust badges or invented metrics | Use attributable evidence or omit it. Sample data belongs in clearly labeled demos. |
| Same animation on every section | Give one transition a continuity job. Leave unrelated regions quiet. |

These are composition warnings, not a detector of AI authorship. A human
designer can use these patterns well when the subject and brief earn them.

---

# Direct a cinematic scene before polishing the site

Use this pass when the brief calls for a cinematic presentation or an
immersive product scene. A conventional app, form, or reading page does
not need a film. Preserve approved identity, function, and scene order
unless the brief asks you to change them.

## Block one shot

For one scene, plan two materially different static openings. Change the
camera or composition, not merely the accent. Use the real subject,
specific content and authorized artwork. For example, compare an object
fill that lets a material read against a side view that reveals how the
object works. Pick the one that answers the visitor's first question.
At both phone and desktop widths, test whether there is still an
intentional frame with motion disabled. Make the other effects wait
until this frame works.

Write down the visual contract before implementation: **subject,
focal plane, camera/anchor, light or material, negative space for copy,
safe bounds, first useful action**. Name one quality to protect during
refinement. A round hero mask, glass sheet or bloom treatment belongs
only where it supports the composition; remove nested borders and effects
that compete with the subject. If the video or artwork has a black edge,
match the stage backdrop and verify the seam. If a wide shot crowds the
phone, reframe for phone instead of reducing the whole scene to a thumbnail.

## Score a short sequence

Give each beat a job. For a scroll-driven product demonstration, mark
opening, first meaningful reveal, proof frame, and release to the next
section. For each beat record **position or interval → subject and what
changes → meaning → action or fallback**. For example:

| Beat | Change and purpose |
|---|---|
| Opening | Show the complete product and expose the route to its practical action. |
| Reveal | Keep the subject and anchor recognizable while the section, mechanism or texture becomes visible. |
| Proof | Hold a legible view long enough to read the consequence or operate a control. |
| Release | Return to ordinary document flow at a visible heading or contextual action. |

Set the gesture deliberately. Map scroll to a change users can describe,
such as layer separation, depth, or a chapter. Use real forward and
backward progress, not an uninterruptible animation triggered whenever a
scroll event fires. Keep the passive atmosphere independent of that mapping.
When narrative and controls can coexist, keep the actionable choice close to
the object; when a pinned scene would delay it, provide a direct route or
make the scene optional. Never lock scroll for the sake of a reveal.

## Score the stage before choosing a renderer

After choosing the static opening, write a shot row for opening, defining change, proof and release: **subject anchor and visual axis | what physically changes | what's held still | copy/control safe area | mobile treatment | fallback**. Define a visual through-line a viewer can point to: the same silhouette, hinge, handoff or landmark. A brighter tint or changed caption is not a spatial transition. Pick one hero-level moment before adding local motion elsewhere.

- **Keep the interface separate from the image plane.** Lock type, actions and focus to the document; leave a clear area of the picture for the subject. Design that space independently for wide and narrow frames. For key media, compare subject bounds against the actual mask at the largest pose and test text on the brightest and darkest frames. Reserve space before loading; keep the poster visible until a replacement can actually paint.
- **Choose the least renderer that preserves the intended change.** CSS or SVG for a controllable transform; approved footage or a frame sequence for a fixed camera path; real geometry only when the person needs free inspection, depth, occlusion or another result a fixed camera cannot represent. A reference clip can guide a live scene without being shipped. If using a real model, check silhouettes from the intended angles, materials, light and tone response on the web; do not prescribe texture size or exposure without measuring the scene.
- **Scrub a section, not the entire document.** If scroll drives the shot, derive bounded progress from that section and its actual travel range. Support forward, reverse, fast jump, mid-gesture interruption, resize, and a clean release into regular content. Define the maximum acceptable lag before smoothing, or keep it direct. Use native scrolling. No fixed screen count, empty spacer, autoplay substitute or animated entrance on every block.
- **Treat buffering as an implementation choice.** For authored footage, verify direct seek first at the required sizes and on the actual browser when available. Only retain a decoded-frame cache if it addresses a measured problem. Cap decoded memory using frame dimensions and count, schedule noncritical work off the first paint, and release unused frames. Compare the poster, first decoded frame, and any canvas handoff for the same crop and background. Slow, failed or unavailable media keeps the reading order and primary action available. No generator, paid service or extra runtime is required by this guide.

## Reject footage or motion that cannot be integrated cleanly

Make the proof scene before repeating it elsewhere. Compare the live
entry point at rest, an informative midpoint, full extent, reverse,
and interrupted input. Recheck the shortest phone at the most expanded
stage. Look for subject clipping, edge seams, fast flicker, repeated
initialization, and the point where sticky behavior releases. Check the
first useful control and its visible value before and after the effect.
With reduced motion or a missing media asset, visitors must still understand
and complete the same task. Use a clear still, sequence of labeled frames,
or ordinary flow rather than a blank stage.

Study reference projects to isolate decisions about crop, staging, timing,
and task placement. Do not import a third-party theme, signature scene,
brand, or media pack as a substitute for a design. Use existing media
and stacks when they fit. This pass does not require generating new video.

---

# Cinematic media production

Use this when a generated or filmed asset carries a real decision, demonstrates a product or establishes an identity the site needs. Skip it for purely decorative motion: a static composition or a small UI transition may do the job. The generator is replaceable. The shot specification and approval evidence are not.

## 1. Decide before generating

- Use the brief before asking. Resolve only missing information that changes a decision: visitor and task; factual claims and destination; authorized logo, wordmark, product photos and reference sites; mobile constraints and release boundaries. Separate verified, assumed, and intentionally fictional data. A product image or mock-up cannot establish a fact.
- For a new identity, contrast two executable directions. Change focal subject, staging, composition, type hierarchy or narrative order, not just colors. Give a reason for the selection and a reason to reject the alternative. For an existing identity, pin the approved header, content order, typography and motion grammar; vary only the unresolved region.
- Set up one project with separate approved inputs, working concepts, rejected takes, accepted media, code, and review evidence. Name exports by shot, ratio and revision. Keep a trace from inputs through approved assets; do not overwrite a good take to iterate on a bad one.
- Make a working first viewport with a still, real title and action first, on phone and desktop. Leave text, logos, links and controls in HTML whenever possible. No unapproved media may be required for navigating, reading, ordering or booking.

## 2. Write a shot contract

**Review the page before the film.** Write the actual hero copy, action and destination. Record layout and type roles, quiet areas for text on both compositions, the headings that follow, and the scene's relationship to them. For a new commercial page, authorized product material, published buyer language and real questions can ground one distinct idea; paraphrase rather than inventing reviews or reprinting private feedback. Validate all factual copy. This design sheet is an editable project artifact, not an image prompt. Then pin the composition and produce the storyboard.

Choose a short, single clip first. A longer sequence is justified when multiple beats genuinely need continuity. Plan where the final subject comes to rest. For chained takes, keep a full-quality shared endpoint, preserve geometry and lighting, and inspect the seam before creating the next segment. Avoid continuity by crossfade if it doubles the subject or masks a composition error.

Record this before spending credits. One shot should usually have one main action.

| Field | Record this |
|---|---|
| Job | What the visitor learns or can decide at the end |
| Fixed | Authorized subject, silhouette, labels, light, perspective, background, safe bounds |
| Start and end | Exact file names, ratio(s), and meaningful visual states; match shared endpoints only when a transition needs continuity |
| Motion | Subject, trajectory, pace, continuity, camera movement or explicit lock, and motion the scene excludes |
| Framing | Subject and text-safe bounds at the extremes; desktop and phone independently; name what must never leave frame |
| Use | Still, playback, piecewise scroll, native CSS/JS, or 3D; fallback and what remains interactive |
| Production budget | Acceptable features, estimated retries/cost, and when to change approach instead of repeating |

Use source artwork for exact identity. When it is appropriate to synthesize imagery, keep a consistent product reference from shot to shot and distinguish illustrative media from photographs of an actual venue or product. Do not invent claims, ingredients, services, analytics or availability. Keep potentially fragile readable text or branding out of generated motion and composite authentic assets afterward if needed.

## 3. Produce one representative clip

Use ChatGPT for art direction, reference frames when available, shot prompts, review and implementation. In Google Flow, select a compatible mode and use start/end frames where they constrain the action; ingredients or alternate tools are useful only when they solve a defined problem. Verify supported modes, export formats and costs before using a paid or authenticated tool. A manual export is an acceptable handoff. Do not assume a connector, package, subscription or automatic publication is necessary.

Use a low-cost proof to evaluate shot grammar if it tests the same risk. Compare tools by cost per accepted shot and consistency, not the most expensive label. Rerender the failing shot or replace the technique, not the approved site. If exact text, geometry, fluid, or continuity cannot be held, try a practical or procedural render, a simpler move, or a still. Report the trade-off rather than hiding it.

Example for a dark draft-beer stage: lock one camera, retain the entire fixed spout and glass, move only liquid and foam, and keep pure black at the frame edges. Start with generous negative space (roughly 15–20% at source for this case, not a universal rule). Keep screen overlays, extra props, hands, and unintended refocus out. Match the site section to the approved encoded edge colors and use non-cropping placement for the critical subject; do not force the same crop on a tall phone. For the bar model, approve one Pilsen pour in the actual stage before producing other beers; distinguish that from the already accepted whole-glass transition, which contains no pour.

## 4. Gate the whole shot, then the actual page

1. **Clip:** view it at normal speed and inspect start, quarter, midpoint, three-quarter and end, plus any fast motion or extreme. A contact sheet is evidence, not a substitute for playback. Check silhouette, style and geometry drift, edges, flicker, double frames, impossible motion, unwanted objects/overlays, unwanted audio, and junctions.
2. **Stage:** compare shot bounds against the real viewport and surrounding layout. A correctly framed asset can still be cut by CSS. Keep aspect and dimensions reserved, give the first screen a meaningful poster, defer heavy assets, stop work offscreen. Measure on representative hardware/network when making performance claims.
3. **Interaction:** test scroll forward, fast skip, reversal, resize, anchor jump, reduced motion and media unavailable. Motion may never trap normal scrolling or move focus. If continuous timeline scrubbing is unreliable on the target phone, prefer a simpler local clip or still and retain the functionality. Validate touch and keyboard as applicable.
4. **Proof:** record which clip/version, viewports, states and playback were checked; report gaps. Do not import all variants until one representative scene passes. Apply corrections narrowly and retest its approved neighbors.

Reference: [Google Flow: start and end frames](https://support.google.com/flow/answer/16353334?co=GENIE.Platform%3DDesktop&hl=en). For originating decisions and their scope, see Production case notes.

## Optional scene receipt

In Codex or a shell-enabled host, run `python path/to/rb-web-design/scripts/check_scene.py scene-review.json`. In chat, review the same records manually. This checks that required states have findings and reported pass status. It does **not** validate a video, image, browser session, or reported observation.

Use an object with `scene`, `visitor_job`, `revision`, `clip`, and `site`. In `clip`, record `playback`, `start`, `quarter`, `middle`, `three-quarter`, and `end`. In `site`, record `desktop`, `mobile`, `reverse`, `fast-skip`, `reduced-motion`, `missing-media`, and `primary-task`. Each check is an object with `status` (`pass`, `fail`, `not-run`), a meaningful `observation`, and an optional local relative `artifact`. Include measurements or screenshots when they explain a result. A non-cinematic project does not need a scene receipt.

## Only when the scene needs continuous scroll

Start with a short test using real video on the target browser. A timeline can be a sequence of stills, a progress-driven effect, a short ordinary clip, or a seek-driven video. Choose a seek-driven video only if moving backward and jumping ahead add value. Give layout one native scroll range and map progress deterministically; do not combine a simulated and a native scroll container.

For each caption or callout, record both scroll progress and film time: the visitor needs enough scroll distance to read a quiet frame even if the filmed action at that point is short. Check local contrast on the lightest and darkest frames behind text; move the text or add a local scrim rather than dimming the entire image by default. Update text state only when a beat changes. Give mobile its own framing and rhythm, not just a scaled desktop timeline.

Set the video to paused and muted, never start playback while scrubbing, keep the poster visible until media can present a frame, and coalesce requests to the latest target while an earlier seek is in progress. At the last scroll position, target a decodable frame before duration. Aim for a higher keyframe density only as needed: it improves random access at the expense of file weight. Compare keyframe spacing, byte budget, and actual mobile seek delay; do not assume one encode works for all devices. On any unsupported or stalled path, keep the poster and complete task. Release listeners and stop work out of view.

The optional first-party `assets/scene-seek.mjs` encapsulates these seek decisions. It does not install scrolling, synchronize layout, choose the encode, or make the surrounding UI accessible. Connect `setProgress` to an existing progress mapping, `setVisible` to scene visibility, and `dispose` to removal. Provide `onFallback` to switch to the poster. The helper's simulated-media unit tests verify the state logic, not playback quality. Test the real candidate with real browsers before claiming smooth scrubbing.

## Repair before regenerating

- If only the last frames drift, inspect and trim to the last stable frame if the story still resolves. Preserve the full-quality source and use the real finished frame for a chained clip.
- If the original plays correctly but the web encode seeks poorly, compare the same shot with one encoding variable changed. Record dimensions, frame rate, keyframe spacing, bytes and target-device seek delay. Inspect the served copy after encoding; without HTTP, do not claim the same serving behavior. Use ordinary media delivery by default; consider buffered/local approaches only after a reproduced delivery issue and evidence that memory use is acceptable.
- If the file is framed correctly but the page clips the subject, fix layout or use a separate mobile crop. If the subject is already cut in the source, the only honest fixes are a new source or redesigned composition.
- If frames morph, flash, introduce objects or violate the brief, rerender the failing beat with a tighter action or switch medium. A fallback that keeps the task intact beats an unreliable hero.

## Live changes and seams

When a breakpoint, orientation, reduced-motion preference or power mode changes, test switching from scrubbed video to the composed still while already scrolled into the section. Keep the action in place, stop animation work, and avoid starting animated downloads when the page enters in static mode. On a supported viewport again, recreate an eligible controller and seek to current section progress rather than restarting the scene. The base route and captions must not depend on a stale JavaScript decision. Test a short landscape viewport and a coarse-pointer portrait view if relevant.

For a chained scene, inspect several frames around each splice in addition to the five normal clip checkpoints. Compare direction, speed, light and silhouette across the seam and during reverse progress. For the final beat, confirm the actual tail settles when the storyboard calls for rest. It is not enough that the isolated last frame looks correct. When tuning an encode, distinguish seek completion from the time the requested frame actually paints; report median and a slow percentile only if the sample count supports them. Test network and decoding separately to avoid spending on a new generation for an integration fault.

---

# Cinematic composition and motion

Cinematic means framing, cut, pace and movement clarify a story. It does not
mean dark colors, large video or scroll hijacking.

Write three beats for an editorial or product showcase: **orient,
reveal evidence, return to decision**. Each gets a focal subject and an
observable reason. A form usually needs only one purposeful transition, not
a film before the user can act. Keep normal scrolling and reading order.

Choose a visual axis and retain a recognizable detail between views. Move
closer to expose an actual detail; cut cleanly when the topic changes.
Reverse the beat and interrupt it. Scroll back, press Back or quickly
re-select; no duplicate layers, stuck transforms or stranded keyboard focus. On resize, rebuild bounds from the finished layout,
not from a partially transformed frame. Every effect must say what someone
learns, how the task works without it and what browser observation could
disprove its value.

| Need | Smallest useful implementation | Test |
|---|---|---|
| Keep a selected item recognizable | Move one named element or use local transform/opacity around its original anchor | Reverse, interrupt and disable transitions |
| Reveal real detail | Responsive crop or short muted clip with useful poster | Missing media, autoplay blocked, mobile crop |
| Explain geometry | Static explanation first; real 3D only when there is a useful inspection task | No WebGL, low-power mode, resize, native scroll |
| Confirm a state | Local feedback beside real status text | Reduced motion, cancellation, keyboard focus |

## Give the gesture one job

For interactive illustration or a signature scene, write one sentence: **the visitor does X, the same object changes Y, and that reveals Z**. Compose the resting figure before its effect. Keep the action area stable while the scene moves unless the brief deliberately moves the controls; a moving hit region can flicker or lose hover. A pointer gesture may enrich the experience, but meaningful information must also be available by touch, keyboard or a labeled still. Do not take over focus, or restart a passive sequence, when the visitor is acting.

When inspecting an authored scene, lay out at-rest, defining intermediate, proof and settled reverse frames side by side at matched scale. Track one visible feature in the same coordinate system and the stationary pivot if the mechanism has one. Measure clipping against the intended safe region, not just the viewport. Confirm at least one mid-flight change and quick reversal. If clipping, opacity masking or an occluding foreground intentionally hides something, say what may disappear and track the actual content that must remain visible. A contact sheet is evidence of framing; it does not prove smooth playback or accessible controls. Skip the sheet for ordinary state comparisons and test the named states instead.

## Motion implementation pattern

Model interaction before styling it: input, current pose, target, moving properties, settled feedback and reversal. Distinguish **the selected destination** from **the pose currently on screen**. The selected tab may change immediately, but a field labeled current depth must come from the pose being rendered. If the measurement cannot be computed, label numbers as destination measurements and preserve the actual intermediate evidence without making it appear exact.

Build a single render function. For a hinged desk, for example, one normalized progress draws the angle and computes depth in the same call:

```js
function paint(progress) {
  const radians = progress * Math.PI / 2;
  drawHingedPanel(radians);
  currentDepth.textContent = formatDepth(depthFromAngle(radians));
}
```

For discrete controls, use one cancelable animation loop or project-native equivalent. On interruption, start from the last drawn pose, not the last selected stop. Cancel stale callbacks, settle exactly at the target, and announce only the settled result rather than every frame. Make reduced motion resolve to the selected pose immediately; keep equivalent named states and controls.

For a native scroll sequence, map the actual track to a clamped progress value. With a sticky frame at inset `i`, and track top, height and frame height in CSS pixels, the active distance is `trackHeight - frameHeight`; while it is positive, progress is `clamp((i - trackTop) / activeDistance, 0, 1)`. Read after layout and resize. Sample scroll at most once per animation frame. No document-wide scroll lock, forced scrolling, or separate timeline that takes time to catch up with a reverse gesture. The main task must be reachable without replaying the chapter; release into normal reading flow. Without enough travel or reduced motion, show a meaningful still and provide direct controls, labels or profiles. Do not use a continuous animation solely to validate a static comparison.

**Check the implementation, not the promise:** verify actual pose and state immediately before input, in a mid-frame, at the target, and after rapid reversal. For scroll, verify the same fractional progress produces the same pose on the way down and up, that layout resize recalculates bounds, and that the next section is still reachable. The optional RB module can seed this pattern; the guide does not depend on it.

## Keep the mechanism intact while it moves

Separate two briefs at the start. In a **state comparison**, the question is
how the finished states differ; a static comparison is often enough. In a
**physical-path walkthrough**, the visitor needs to see the same sheet,
assembly, or moving part travel, pivot, or pass through an obstruction.
When following the object is the main task, include a short traceable
transition in normal motion, not an automatic loop or a cut between
pictures. Put the stationary frame and the stop controls on the screen
before the motion starts. If the brief forbids animation, use annotated
in-between drawings or a clearly drawn path. Do not claim continuous motion
from that static fallback.

For a physical-path walkthrough, list the invariant
parts, the stationary reference, the movement axis or path, and the fact
the motion should reveal. Use one model or projection for the same part.
A hinged surface must retain its hinge and shape, rather than changing into an
independently drawn silhouette. A moving measurement must be derived from
the same state as the geometry. Only interpolate a value if its calculation
describes the actual intermediate geometry; otherwise label and compare the
tested stops. Never imply a decorative path or sample measurement is exact.

Keep the selected finish or option on the object; changing the view or
reversing direction must not reset it. During a rapid reversal, start from
the current geometry, not the last preset. The destination stops, data and
controls must work with the motion turned off. For reduced motion, render the
same model at the requested stop immediately and leave a static comparison of
the key states. A deliberate cut may be better for a reading task where
motion is not the explanation.

**Prove the mechanism:** capture each stop from a consistent view, then capture
one midpoint and a reversal. Verify the anchor did not drift, geometry and
numbers agree and the selected finish survives. A smooth crossfade is not
evidence of continuous movement, and functioning controls do not prove that
the visualization taught the visitor anything.

Compare before, mid-transition and after in the actual browser. Test fast
scroll or direct anchor navigation if relevant. Give reduced motion an
equivalent still, cut, shorter fade or static outline. Do not infer real
device smoothness from a desktop software render. See
Materials on the web and Web engineering.

On a review, link every motion recommendation to a reproducible moment and distinguish measured work from hypotheses.

For generated or filmed assets, use Cinematic media production before implementing the final timeline.

---

# The craft pass

A working first frame is a baseline, not an art direction. Before building the full page, grade an actual rendered pilot for the decision it supports and the specificity of its composition. Improve the rendered pilot before replicating it. A screenshot concept is a hypothesis, not proof of functional UI.
Each visual review should point to a viewport, a state, a named region, and its consequence. “Looks premium” is not evidence.

## From the subject to the screen

1. Collect two pieces of subject evidence, not two UI styles: a part and what it does, a document and how it is used, a gesture and its consequence, or an actual service sequence. Document whether these are supplied, researched, newly illustrated or fictional. A factual-looking overlay is never evidence by itself.
2. Pick one device that the evidence earns: an annotated technical crop, a layered document proof, a spatial comparison, an editorial photo with a precise crop, an interactive before/after, or nothing if the content already provides the focal subject. Name what it explains. If the user's only task would get slower, make the proof secondary or reveal it as needed.
3. Make the same visual concept work both wide and narrow. Keep the heading that tells the visitor what this is with the first consequential action. On mobile a change of hierarchy is allowed; shrinking necessary copy to preserve a desktop composition is not. Treat 14–16px as a starting range for routine reading, not a universal standard. Test actual readability, 200% zoom/reflow and focus; footnotes and labels need meaningful contrast too.
4. Derive type, color, surfaces and motion from roles. Identify a display voice, reading voice, and metadata only if needed. Quiet active/inactive contrast must still be perceivable. Test the densest state, the lightest image behind a surface, the first visible focus and an interrupted transition. Use a complete section to set the rhythm, not a collage of individually attractive components.
5. Define a rejection condition. Temporarily neutralize the accent and remove the brand name, then compare the page with a different project using the same medium. If the same headline, section order, framing and interaction survive a domain swap, revise the structure. Don't reject shared semantics like radio groups or obvious navigation just to look original.

## Protect the decision region on a short phone

When the task is to compare or configure a pictured subject, treat the
subject, one usable primary control, and its current consequence as one
decision region. Test the opening at a short supported phone size (use
320 × 640 CSS pixels when there is no narrower specified baseline), not
only at a tall emulated phone. Open it at the top: the visitor should be
able to see the decisive detail, read the option label and see its value or
effect without chasing three separate regions. An icon clipped at the
bottom does not count as a visible control. Put secondary settings and
explanations below. If the subject and control cannot fit, show a true
representative crop or a compact equivalent; retain the full view and
give the visitor a clearly named route to it. Do not shrink type, clip the
subject, hide an essential value or manipulate scrolling to pass the test.

Measure bounding boxes for the label and associated value, not just the
container. Use the longest realistic option and the largest state. Check
the actual next control again after a selection or resize. Compare with
the approved mobile frame at the same scroll position and viewport.

## Read screenshots like a designer

Capture the same narrow and wide view for the candidate and baseline. Assess the threshold before sharing a rationale.

| Pass | Concrete questions |
|---|---|
| First glance | Does one thing clearly lead? Can I say what is offered and find a consequential action? Does the crop preserve the subject at both widths? |
| Close reading | Are service differences, technical values and notices readable at actual size? Do numerals, rules and baselines align? Do empty areas create rhythm or just separate unrelated modules? |
| Domain swap | Which visual element stops making sense for another business? If the answer is just a name, logo or accent, redesign. |
| Live use | Does a change reveal an intelligible consequence? Are focus, selected state, errors, back/edit and confirmation clear? Is there a coherent reduced-motion or asset-failure path? |

## Compose surfaces and edges

Decide what reads as canvas, what reads as one intentional surface, and what is a control. Give the scene or main reading surface a recognizable silhouette. For a tactile, modern treatment, soften the boundary of the main surface; give controls a smaller related radius; leave groups within that surface open. Pills are justified for compact choices, not whole content sections. If the art touches the edge, its clipping and radius should belong to that same surface, never to another hard rectangle sitting on top. Keep visual focus borders and modal boundaries where they have a job.

Build one representative slice before repeating it. Replace a row of identical bordered rectangles by a shared tray, an open typographic group, or a paired editorial layout when that makes the relationship clearer. Compare this slice with the old one at desktop and 320px. Name what to retain (reading order, subject size, anchor or action) and remove any wrapper that still reads as a competing box. Use scale, alignment, spacing, one focal accent and real material or light before adding glow, glass or gradients. Do not round charts, plans or archival imagery just to pass an aesthetic rule.

## Triage the actual problem

Classify each finding before editing: **defect** (task, access, readability or geometry fails), **design reflex** (a stock pattern not earned by the product), or **taste** (multiple plausible treatments). A defect needs a reproducible fix; a reflex needs a product-specific reason to keep it or a better replacement; a preference is not a test failure. Do not cover overflow by clipping the root, make headings generic to pass a word count, or ban an approved treatment because it appears on a checklist.

If the work is a refinement, snapshot the same view and state; record one thing worth keeping. Fix reading order and spacing first where they are the problem. Set action labels before tuning type around them. Refine surface and motion only after checking that the underlying action is understandable. Use as many passes as the defect needs, not a ritual for every changed screen. Reopen the busiest state and repeat the failed check after the fix. If a design reflex is kept, record its region, why it serves the product, and the exact state that demonstrates this. Do not waive defects as preferences.

For a new design, compare structural propositions, not two theme names. State what survives if you remove the hero effect and what stops making sense if you swap in an unrelated product. If the composition survives both unchanged, rewrite the visual idea around a real product detail.

## Review the opening without the brief

For substantial opening or identity changes, capture the first phone viewport
at rest, with the intended poster or still and before any entrance animation.
If an unfamiliar reviewer is available, show the frame before explaining the
brief. Ask in order: What caught your eye? What is this for? What would you
do or read next? Record the answers before giving context. For a portfolio or
article, the next step can be reading or inspecting work, not necessarily a
button. Repeat at a wide viewport when the composition changes materially.

Compare the answers with the intended focal point, offer and next step.
If the reviewer notices the art but cannot explain the offer, fix the crop,
heading or reading order before adding effects. If the offer is understood but
the next step is unclear, fix its label or placement. Run the domain-swap
check separately: a legible opening can still be interchangeable. Repeat the
task in the live build; a still cannot prove usability, trust or conversion.
Without an unfamiliar reviewer, report this as a self-review. Do not invent
participant findings or require a universal time limit.

Stop styling after a functional failure. Fix clarity, readability, and reachable state first. Change the framing, content or hierarchy before adding visual effects. For a new aesthetic, show both a wide and a narrow crop and say what the pictures cannot prove.

Example: an independent bike shop may use an open service ledger and a diagram that changes with the selected repair, rather than a slogan in one column and a booking widget in the other. The diagram is useful if it answers what's checked and does not postpone the first decision. Do not import this composition into other domains; find their own evidence.

---

# Decision protocol

## Compare without confusing color and structure

Start from the actual task, not the most familiar genre. For material work, keep a small design record:

- **Person and decision:** who arrives, what they need to decide or complete and what proves success.
- **Baseline:** what a competent, fast, ordinary implementation would do. Name the opening content, first action, main state and handoff. When comparing outputs of two independent model runs, mark this as observed only if the baseline run was actually made.
- **Alternative:** change which content appears first, how it supports the decision, or how the state flows. A typography, palette or asset change alone does not qualify. Reuse approved visual primitives in both routes when existing identity is in scope.
- **Choice:** identify the one task outcome you expect to improve. Name meaningful constraints and where the chosen route might perform worse.
- **Proof:** compare the first visible step and the complete task, including recovery. If the alternative does not improve the selected outcome, revert the structural experiment or name the compromise rather than declaring it more original.

A structural choice may be made on paper and tested on the selected implementation; do not describe that as a measured A/B. Do not build two elaborate sites just to make a routine decision.

## Decide what deserves the opening viewport

The opening view should answer the visitor's first question and reveal enough to act on it. For booking, ordering or registration, prefer a real service, price, slot, quantity or eligibility decision visible on phone and desktop. If the next safe action first requires an explanation or prerequisite, expose that and keep the decision reachable without losing context. Do not hide a complex form on screen just to satisfy this guideline; use the next useful decision.

Ask of an illustration: which fact, option, or relationship could the visitor not understand equally well without it? Label the evidence and make factual diagrams legible and accessible. If the art only conveys feel and character, treat it as such. Never label fictional visual details as real availability, measurements or mechanics. On task-heavy screens, cut or move decorative material if it blocks the opening decision.

## Cut competing content without hiding consequences

Before expanding a crowded layout, make a subtraction pass on the busiest
decision state. Group content as **needed now**, **useful beside a particular
choice**, or **repeated or irrelevant**. Keep the first group prominent. Put
the second next to the choice it explains or disclose it when useful. Cut
the third. Keep relevant cost, availability, restrictions and consequences
visible before the visitor commits; do not make the screen quieter by hiding
terms or uncertainty.

Compare the same decision before and after on a narrow screen. Can a visitor
find the next step and still explain what their choice changes? A configured
fixture can show its revised total and lead time next to the finish selector
instead of explaining the pricing logic on every option. Verify that the
total and lead time are correct, not simply more prominent.

## Examples across unrelated categories

| Brief | Plausible default | Structural alternative and proof |
|---|---|---|
| Independent bicycle workshop | Hero and bike illustration, service catalog, separate booking wizard. | Put service or sample availability choices beside a short introduction. Selecting from the catalog uses the same booking state as the quick start. At 320px, choose a service, change the time from review, and check the confirmation and keyboard focus; no network booking is sent. If diagnosis is genuinely required, make service triage the first decision instead. |
| Editorial guide to a city flood | Large moody photo, broad summary, long article. | Open with a dated map or a small section showing which streets are affected, followed by the narrative. Accessible text or a table must convey the same geography. If street-level data is unverified, lead with a checked fact or uncertainty instead of drawing precise-looking boundaries. |
| Product photography portfolio | Branded hero, gallery grid, contact form. | Let the first case show one project and its constraint (e.g. matching six variants under the same light), with a meaningful comparison. The first question is whether the work fits the client's need; do not force an early form. Check that the comparison still works with keys or stacked images on mobile. |
| Internal expense dashboard | KPI cards above a searchable table. | Prioritize a work queue organized by the next action (e.g. resolve missing receipt) and move context metrics beside it. Demonstrate selecting a real row, fixing the state, undoing when permitted and maintaining filters/page position. If the audience is a reporting-only executive, the baseline overview may be better. |
| Technical renderer demo | Hero and polished effect with slider labels. | Start from a meaningful output pair or a reproducible material preset; show which layer changed and let the result be used in a second renderer. Test independent import, invalid input and maximum bounds. If the task is to study visual behavior, no transaction widget belongs there. |

The examples are comparisons, not templates. Do not import their layouts, type, copy or decorative motifs into unrelated work.

---

# Evidence and release

Before editing a working page, name the primary path and non-regression checks. On delivery compare the real entry point against the intended result.

| Check | Observable result |
|---|---|
| Identity | Compare same-size screenshots or computed tokens with the approved reference. Review shell and content separately. |
| Core path | Exercise a real task with a meaningful input; inspect actual domain outcome and reload if persistence is claimed. |
| Layout | Phone, desktop and a transitional width. Check oversize data, translated labels, zoom or actual device when material. |
| Input and access | Visible focus, meaningful labels, keyboard progression and touch. Add scan results if available; scans do not prove accessibility. |
| Failure and fallback | Loading, empty, error and reduced-motion behavior where relevant. Turn off the primary enhancement when there is a fallback. |
| Creative motion | Capture rest, transition, maximum effect, interruption and reversal. Check frame bounds rather than only a contact sheet's nicest image. |
| Build and scope | Open production/standalone entry, record checks and change only authorized files/routes. Leave publication off unless requested. |

Use a short evidence record for consequential change. The optional dependency-free
checker is run from the project folder:

```sh
python path/to/rb-web-design/scripts/check_evidence.py review.json
```

It checks the structure and artifacts, not the quality of the design. A confirmed browser run still needs human or agent visual inspection. For handoff, state what changed, what was verified and anything materially unverified. Avoid “mobile-ready,” “accessible” or “faster” unless the actual scope of the evidence supports the claim.

Minimal receipt (add three `kind: "viewport"` rows with distinct `width`,
relative `artifact` PNG and optional `dpr` when `responsive` is true):

```json
{
  "mode": "refine",
  "baseline": "approved shell, commit or dated file",
  "task": "change material and reuse the configuration",
  "entrypoint": "dist/lab.html",
  "responsive": false,
  "checks": [
    {
      "id": "primary-path",
      "status": "passed",
      "observation": "Exported a cube preset at 16,500 points, reset, imported, and observed the original form and density."
    }
  ]
}
```

Use `not-run` rather than a guess. The checker returns 0 for a structurally
consistent receipt, 1 for incomplete evidence, and 2 for invalid claims/files.
It reads the local receipt and checks PNG chunk integrity and dimensions; it does not capture or interpret the image.

Fixture-based audits can include one known negative case: a sticky footer
covering focus, a false saved state or an intentionally visible clipping
boundary. Make sure the test catches that problem before interpreting a pass
on the fixed artifact. For a browser or workflow you cannot access, label
what remains untested; do not turn off a check to get a green result.

## Report two different kinds of proof

Keep visual quality and task correctness separate. For visual judgment, inspect paired output at equal scale, preferably without variant labels. For a cinematic change, record first paint, defining intermediate pose, proof pose and settled frame after reversing. For an interface change, record action, actual state, and return or failure. Report what was inspected in a real browser, what was checked only in source, and what was not verified. A successful build, popular reference or screenshot at rest is not evidence that the effect works.

When comparing skill revisions, hold model, reasoning setting, brief, assets and output constraints fixed in fresh chats. Vary only the skill or only the project contract in any one comparison. Compare one cinematic brief and one practical non-cinematic brief before asserting a general improvement. Keep any earlier solution that performs better. Do not run this experiment when a user only needs the page.

## Keep an evidence receipt when the risk warrants it

For complex work, record each tested viewport and state, the observation and its source (measured in browser, inspected visually, or not verified). In the standalone chat, apply these checks directly; no tools are required simply to read the skill. If an optional local receipt checker is provided separately, it can reject impossible bounds, missing evidence and failed invariants, but it cannot measure a browser by itself or replace screenshots. Do not fabricate coordinates, interactions or a pass report. A skipped check is unverified, not successful. Capture cold first paint before scrolling to load media. If you also capture a warmed state, label it separately. For text over a moving image, inspect the most difficult relevant patch behind the actual text in each threatening frame; a representative average is not proof of legibility.

## Narrow transaction and comparison proof

For a responsive transactional screen, measure document scroll width versus
viewport width at both 320px and 390px, and on a desktop. Check the opening
viewport before scrolling: is the promised first decision visible, usable and
accurately labeled? Record the interaction, not just the presence of a button.
Exercise the same flow from a catalog choice and any quick-start path. On
review, edit a dependent field, preserve unaffected valid values, return to
review and confirm the new state. Tab through the transitions and record the
actual focus target. In simulations, inspect navigation and request behavior
where tools permit. When a score or theme looks better, verify it changed
something material about the task; visual difference alone has no credit.

## Make the critical state harder to pass by accident

Choose a stress case that belongs to the product. For a dense or localized
page, try the longest realistic label alongside its real icon, value and
action at the minimum supported width. For translation work, check a real or
synthetically lengthened locale without changing placeholders or numerical
values; test RTL only where in scope. Check that a sticky bar or dialog never
covers the control reached by Tab. Match the content and viewport when
comparing images. On compatible pages also try zoom or font enlargement; a
narrow viewport alone is not a browser zoom or screen-reader test.

For a routed task, test Back and Forward with a non-default choice and a
change in availability. Record whether stable choices survived, what was
revalidated and where focus ended. List visual judgment, automated checks and assistive-technology observations separately.

---

# Materials on the web

Apple's Human Interface Guidelines describe native material. Apple Design
Resources are platform design kits and templates; WebKit is a browser engine.
Study layering, alignment and states, not assets to redistribute. A system
font stack uses the installed platform font; do not bundle Apple font or
symbol exports without applicable rights.

1. Identify the foreground control and what really passes behind it. If there
   is no meaningful overlap, use a solid surface.
2. For long reading, dense forms, charts and review summaries, favor opaque
   content surfaces. Reserve one material for navigation, a transient overlay
   or a floating control cluster that benefits from separation. No glass on glass.
3. Start with a solid CSS baseline. Progressively enhance a small area with
   tint, edge highlight and backdrop blur if needed. Use a localized scrim
   or more opacity over busy content. Frosted blur is not optical refraction.
4. A shader is justified for an explicit optical/product experiment. Keep
   a recognizable background feature unmoving; compare one variable at a
   time. Keep primary text and interactive semantics out of the canvas.

## Release check

- Use real pixels from the calmest and busiest backgrounds, both themes and
  during scroll. Verify labels, focus and selected states still read.
- Respect reduced transparency where exposed, forced colors and reduced
  motion. Preserve states with text, borders and shape when effects are absent.
- Verify opaque fallback and Safari itself when claiming Safari support.
  Feature detection checks syntax, not whether SVG displacement really
  appears. Do not make SVG reference filters necessary for reading.
- Avoid blur over full-screen moving backdrops and stacked surfaces that
  resample them. Measure on intended devices. If the interface feels slower,
  cut the effect before compromising the main task.

## Primary references studied

- [Apple HIG: Materials](https://developer.apple.com/design/human-interface-guidelines/materials)
  and [Meet Liquid Glass](https://developer.apple.com/videos/play/wwdc2025/219/):
  regular versus clear materials, legibility and separate content/control layers.
- [Apple Design Resources](https://developer.apple.com/design/resources/),
  [Typography](https://developer.apple.com/design/human-interface-guidelines/typography)
  and [Font terms](https://developer.apple.com/fonts/): use platform patterns
  without copying native assets or treating kits as HTML components.
- [WebKit Safari CSS notes](https://webkit.org/blog/15865/webkit-features-in-safari-18-0/)
  and [reference-filter review and tests](https://github.com/WebKit/WebKit/pull/68614/files):
  blur support is not displacement support. Review does not prove release support.
- [W3C Media Queries](https://www.w3.org/TR/mediaqueries-5/) and
  [CSS View Transitions](https://www.w3.org/TR/css-view-transitions-1/):
  enhance preferences and transitions without dependencies on them for reading.

---

# Production case notes: a cinematic product-site tutorial

This reference records decisions transferred from an external case, not the case's prompts, source files or media. Read it to understand why the rules exist, not as a default recipe.

Source: [Tiago Lemos, Do Zero ao Publicado](https://www.youtube.com/watch?v=GVgbPPRw630), chapter list and YouTube transcript. The narration was reviewed; the visual sequence was not verified frame by frame. Examples of value or speed in the tutorial are claims, not a measured commercial result.

| Chapter | Evidence from the tutorial | RB adaptation |
|---|---|---|
| 00:00 | Scroll demonstrations of assembly and a drink being served | Motion earns its place if it reveals a real product detail; do not use it as ornamental default |
| 01:45–05:56 | Separate build, asset generation and hosting; project workspace; tool setup | Portable workflow; scoped workspace, approvals and organized assets; no fixed vendor or permissive mode |
| 05:56 | Load product and brand assets, select a direction spanning two audiences | Evidence-led intake, separate audience and goal, compare concrete concepts or preserve approved identity |
| 07:35–11:14 | Choose generation method, constrain endpoints, fix an unwanted object during transition, approve the motion before extending the site | Shot contract, one representative proof, inspect intermediate frames and target viewport, budget failed takes; fully navigable static slice in parallel |
| 11:14–14:44 | Differentiate local files and a publicly hosted domain; demonstrate deploy with hosting credentials | Staged review, secrets out of project files, least privilege, project-specific costs, no automatic production on feedback |
| 14:44–18:11 | Screenshot and voice revision, thin text, mobile animation initially not working, button opens external store | Convert feedback into scoped reproducible tests, verify real mobile behavior and destination; distinguish link-out from checkout |
| 18:11 onward | Maintenance through the existing conversation | Maintain a versioned project and acceptance evidence independent of chat history |

The coffee example favors concrete product/process details over generic claims. Only use the real venue's values. The energy-comparison example is not evidence by itself; omit quantitative superiority claims without independently verified inputs. Adapt the production discipline, not the animation's appearance.

## Original skill audit

The [author's guide](https://www.tiagopro.com.br/guia10k/) links the [original public archive](https://drive.google.com/file/d/1hpP15Bsoz3X5LkDha92ONmIZftXWqnwZ/view). The archive contains the entrypoint and six references. They were inspected as text; no code, prompt template, vendor configuration, media or credentials were imported.

| Original component | Useful decision transferred | Deliberate difference |
|---|---|---|
| Main eleven-stage workflow | Author the page before the storyboard; validate source inputs, asset cost, integration and release separately | Do not force a cinematic hero, one particular vendor or repeated approvals for routine changes. Approval of a creative brief is not approval to spend or deploy. |
| Design package | Exact editable copy, real action, safe composition and a below-the-fold plan before video | No fixed font trio, aesthetic or single-CTA rule; use RB's existing reference and UI finish passes. |
| Prompt guidance | One subject/action, planned final rest, intentional negative space and quality seam for chaining | No mandatory duration, aspect, language, presets or pasted prompt. Choose a format for the real mobile and desktop layout. |
| Media recipes | Diagnose trim, encode, framing and regeneration separately; test the actual binary | No fixed server, encoder values or spending estimate. Measure timing versus bytes on the target instead. |
| Scrub pipeline | Coalesced seeks, separate scroll distance and clip time, readable overlays, independent still fallback | RB implements a small optional controller, not a universal prefetch-through-Blob approach or forced desktop-only policy. |
| Troubleshooting | Separate authoring artifacts, transport, video decoding, layout and input failure; test the served version | Record the smallest reproducible fault and retest the surrounding approved UI. |
| Release playbook | Verify deployed URL, final action, mobile and speed independently of preview | No shared hosting password, general FTP account, blanket permissions, sponsorship assumption or automatic changes to production. |

The RB contribution is portability, scope preservation, explicit evidence, and a narrower implementation with tests. The original is more prescriptive about cinematic production; that is useful specialist guidance, not an upgrade for every kind of web interface.

---

# Reference-led design

A named design reference is evidence, not a suggestion to use its font or palette. When the user supplies a reference they like, inspect it before designing. Make one real frame carry the same design judgement in the new subject. Do not transfer the reference site's business facts, artwork, brand tokens, or choreography by default.

## Draw a small design target first

For each relevant reference, pin the version and crop, then write four short observations:

1. **What owns the frame?** Name the actual subject and medium. Locate it relative to type and action. Record crop, negative space, and what remains visible at phone width.
2. **What makes it one scene?** Identify the surface, light, texture or spatial axis that ties adjacent sections together. Separate that from practical boundaries that help users read and operate.
3. **What changes when I act?** Name the state shown by the visual, its labels and nearby action. For motion, compare the entry, one intermediate frame and the resting frame; switch direction and try reduced motion. An effect that brings no new information or orientation does not need to ship.
4. **What must not be transferred?** Set aside palette, typeface, assets, data, motion pattern and layout unless they genuinely belong in the new project. Record at least one visual choice that the new subject earns instead.

Then express the chosen target as a specific frame, not a mood board. Example: a mechanism or material in close view reveals what is being selected; a short heading and one action share the same view; a quieter surface contains labels and options. Make the object, action and their spacing concrete at desktop and phone widths. Do not default to a decorative hero above an unrelated functional widget.

## Three calibration examples

| Reference | Why the frame works | Transfer the judgment, not the surface |
|---|---|---|
| Burger menu | A full burger, edge light and restrained reflection dominate one dark stage. Condensed type and orange mark the pace and primary action. The selected item comes forward, with its name, price and action nearby. | Pick one recognisable product anchor and make the focal treatment explain the selection. When exploration is expressive, offer a direct path too. Don't copy the orbit, orange palette, or pre-rendered frame budget by default. |
| Japanese restaurant menu | The space between the sushi and plate does as much work as typography. In the menu, related products share a table and plates instead of a wall of matching boxes. The imagery itself is browseable. | Use negative space to isolate the subject; use a common field to group related options. Reveal details and help people choose at the object where it matters; keep a legible, labelled path independent of tiny hotspots. Don't mandate black, gold, sushi-style spacing, or glass. |
| Pizza customizer | A face-on pizza becomes an oblique view and gives way to a sharp, overhead pizza in the menu. The black stage keeps the handoff continuous. Mobile is recomposed, not a scaled desktop. Name, price, personalization and a full list remain available. | Preserve one recognisable visual anchor when dimensions or state change. Change viewpoint to reveal what the visitor needs next: crust for texture, overhead for topping comparison and half-pie choices. Keep the list, price and next action clear without effects. Never require a tall dark gap, scripted scroll or full-screen scene. |

The samples share a clear subject, calm supporting UI and a distinctive relationship between action and evidence; they do not share one mandatory look. In a booking flow, use a preview that changes with the selected service or a real close-up that makes the choice intelligible, and keep the first actual choice visible. In a dense tool, precision, useful spacing and state feedback may carry the same quality without imagery. For a photo-led catalogue, choose the object first and let media drive the scene, not a blank panel filled at the end.

## Acceptance

Render and inspect one prototype frame at the target wide and narrow sizes before repeating it. Compare it with the pinned crop side by side. Name what transfers and what stays deliberately different. Check that the visual anchor is visible, key labels are readable, the action remains reachable when media fails, and the finished surface retains the intent in the live state. If you cannot inspect the supplied reference or page, state that; do not claim visual fidelity based on the CSS.

---

# Review and release

## Make feedback reproducible

A screenshot, voice note or annotated clip should become a bounded fix: **entry point + viewport/state + observed problem + expected result + what must remain unchanged**. For example: “At 390 px, in the pour scene at mid-scroll, keep the glass and spout fully visible; keep the approved header and order flow.” Verify the original failure, compare before and after at matching sizes and retest neighbors. Treat “fill the image area” as a composition request, not permission to cover the subject or reduce text contrast. Test the most crowded state and verify the real destination of the final action.

Keep polish distinct from proof. A finished-looking graphic cannot imply verified product effects. A button linking away is a handoff; do not describe it as your own checkout or reservation integration. A visual draft stays labeled as such wherever it could be mistaken for live functionality.

## Retain work that already wins

Use this gate when refining an existing design, particularly when the feedback targets one screen, component or transition. Work in a reversible preview based on the named approved revision. Start with a **keep/change list**: identify two or three existing outcomes that must survive and the precise fault a change is meant to fix. A requirement is locked until the user changes it; an unlocked detail can still be better in the original.

Compare the same entry point, viewport, content and component state. For scroll-driven media, compare equivalent points, the return path and the edge between the asset and its backdrop. For a task, keep the same inputs and verify the same outcome. Do not judge a comparison by its prettiest still or change the brief to make a candidate look better.

Decide separately for each candidate change:

| Decision | Evidence |
|---|---|
| Keep the original | The candidate adds decoration, changes a locked trait, or loses a useful behavior or stronger composition. |
| Keep the revision | It fixes the named problem; neighboring states still work and the retained qualities survive. |
| Defer | A needed state, timing or device could not be verified. Mark it as untested and keep the known-good version. |

Discard a losing change without throwing away a separate improvement. Keep a narrow change if it is the only improvement. When nothing improves, leave the design unchanged.

**Example:** On a restaurant site with an approved scroll scene, keep the frame direction, black backdrop and product silhouette. Compare the same order with the same extras at phone and desktop sizes. Reject a new scene background if it exposes the video edges, even if the cart styling also improved. Keep an isolated cart legibility fix if the item, extras, subtotal, focus and close behavior still work. Capture the scene and the populated cart, not the empty shell.

## Catch a visual improvement that breaks something else

For visual or motion changes around a decision region, capture the same
short phone viewport on baseline and candidate, at rest and after one
meaningful non-default action. In both builds verify label and value
visibility, the useful next control, keyboard reset or Back, and the
accessible name of repeated actions. Check the normal and reduced-motion
paths when they differ. Keep successful art direction if a nearby control
needs adjustment, but fail the candidate until those regressions are fixed.
A pleasing screenshot cannot offset a broken or unreachable interaction.

## Separate preview, approval and maintenance

- Make the actual testable entry point portable. An offline review bundle can be opened locally; shared preview may require an access-controlled link. Keep the preview, approved revision and production deploy distinct.
- Choose hosting for the actual stack, domains, access model, handoff and ongoing costs, not for a tutorial sponsor. Scope credentials to one project; use the platform's secrets store or scoped deployment connection. Never store host credentials in repository files, project prompts, or artifacts delivered for review. Keep normal permission boundaries.
- Before an authorized publication, check final URLs, domain/HTTPS, expected indexing/visibility, mobile and desktop action paths, network failures and the previous known-good revision for rollback. The deployment candidate must be identifiable, independently of the conversation that made it.
- Treat maintenance as small versioned changes with regression checks and a repeatable handoff. A follow-up message is not release permission, and an update to a live site must not silently ship every unreviewed change.

See Evidence and release for the existing RB verification receipt.

---

# Task, UI and states

A control needs a verb, a state and evidence. “Glass” becomes “Set refraction, see a changed ray path, export the setting, restore it from the file.” State includes a default and the effects of errors. Separate a visual switch from real transactional behavior.

For each important path, write:
1. **Entry and expectation:** what the user sees and expects to happen.
2. **Inputs:** defaults, range, meaningful minimum/maximum, valid but extreme text, empty or unavailable data.
3. **Action and evidence:** the visible before/after and, when relevant, persistence or a usable output.
4. **Recovery:** back, undo, retry, cancel, reload or invalid import without losing good state.
5. **Alternative input:** keyboard, touch and pointer, including external keyboard on narrow screens.

Implement navigation and forms with native controls unless the product genuinely requires custom interaction. A custom widget must define focus entry, order, keyboard handling, dismissal and focus restoration. Error messages should name a correction next to the field; async work must not mask a stale or duplicate operation as success. A disabled control should not be the only explanation of what is missing.

For a lab or configurable product, test each engine control with an observable input pair, not just a changed number beside a slider. Test preset round-trip at non-default values; validate schema/version and reject unknown or invalid values without partially mutating the scene. A glass effect whose fallback only approximates the material must be labeled, not presented as pixel-identical.

Apply an exported configuration in a second, newly mounted instance if reuse is claimed. Restore the first instance independently; shared state can make reloading there pass by accident.

When a new intent interrupts a transition or operation, test what happens on
the first interruption and the next interaction, including Escape and focus
return where relevant. When typing can race async results, confirm that an old
response cannot replace a newer one. For nested scrollable controls, test that
operating a control keeps the surrounding page predictable.

## Prove one component in context

Do not select a component by its thumbnail. Name the job, decision state and screen role; design one necessary component using the project's primitives and real labels. Compare it against a simpler native control before replicating it. Test default, focus, selection and the failures relevant to the task. Preserve unrelated selections on filtering, editing, Back and dismissal. Test inside the narrowest *container* as well as the viewport.

- **Compare:** align scale, crop and reference points before creating a reveal. Expose named states and their meaningful difference without requiring a precise drag. Use a labeled native range when interpolation has meaning, and named positions when the decision is discrete. Preserve page scrolling on touch. If one image fails, show the evidence still available and say what cannot be compared.
- **Browse:** preserve a predictable reading order and usable names without hover. If an enlarged view adds value, provide visible buttons, keyboard navigation and a normal close. Return focus to the actual originating item, or its nearest meaningful replacement if filtering removed it. Treat swipe and animated transitions as enhancements, not the only controls.
- **Compose:** bring the pattern, not the kit. Unify radius, type, action hierarchy and focus treatment with the real page. Do not rewrite the stack to use a reference component. Use third-party material only with explicit sourcing and checked terms; this guide imports none.

## Write a component contract only where it will be reused

Name its job, stable parts, action and label, states that actually occur, and what can wrap or collapse. Separate the behavior from appearance: a project color token is not an interaction state, and a pretty selected state is not a selected value. For an icon-only action, the visual can stay compact but must keep a discernible action label, usable focus and a target that survives container pressure. For a text action, exercise a long real label and busy/error states; avoid invisible geometry shifts. Use the established stack and approved primitives. For a component seen in a catalog, compare the native alternative first and do not request, transmit project context, or install a dependency just to use a reference.

## Keep transactional choices connected

If a service, product or time is presented as selectable, using that choice must
enter the next step with the exact selection shown. If a card is information
only, do not style its whole surface like an action. Avoid two visually
equivalent paths backed by separate form state.

Define dependencies before editing: when a service change invalidates a slot,
clear only the dependent slot, explain the change, and leave unrelated valid
inputs intact. When the changed value is still valid, preserve it. From a review
screen, an edit returns to the relevant control and then rejoins review. Keep
keyboard focus on the acted-on control when it remains, or move it to the
meaningful heading/control in the new step when it disappears. Do not let focus
fall to the document body. Confirmation must show the final selection, not a
stale copy of the first attempt. A simulated form must not send anything.

For overlay placement, use the viewport and the real clipping container.
Specify when it flips, shrinks or switches to a sheet. A modal must trap
focus deliberately and restore it to an appropriate target. A nonmodal
popover should not steal focus back from an outside control the visitor chose.
For tabs, separate focus from selection if following focus would start
expensive work; arrow keys explore, Enter/Space commits. Color and the moving
underline must not be the only selected-state cue.

## Make a dependent choice discoverable

Immediately after the longest upstream choice, test the smallest supported
phone viewport in its new state. If the next control has appeared below the
fold, put a short continuation cue beside the upstream group. Move focus or
scroll only when the person explicitly activates the cue; arrow navigation
must not eject them from their choice. A page with no horizontal overflow
can still fail this check.

## Preserve keyboard orientation after cleanup

For collections with repeated actions, give each control an accessible
name that identifies its record. A visible “Field notes” label can stay
short, but the announced name should identify which field note opens,
and should include the visible words. Verify from the accessibility tree
or with a reader; a DOM count of buttons does not prove meaningful names.

Classify reset before implementing it. If it restarts a filter workflow
from the first meaningful control, intentionally return focus there and
show the restored count; if it is a local reset and the invoking control
stays the useful next target, keep focus there. Never leave focus on the
document body or yank it away on routine filter changes. For a refinement,
keep the existing valid focus behavior unless the task changes. Test by
Tab and Enter: non-default selection → reset → next key press. Verify both
focus and the new data.

## Browser history and volatile information

When a multi-step or routed task promises continuity, return from review or
detail using the browser Back button, then go forward again. Restore valid
choices and orient the person after navigation without sending a second
request that mutates data. Recheck anything that may have expired, such as a
pickup slot or price. If it changed, explain which choice needs attention and
retain the rest. Restoration can return the old document rather than mount a
new one; report whether that specific cache behavior was tested.

## Feedback without moving focus

For a result count, saved state or recoverable error, show a visible message
next to the action. When the message needs an announcement, verify the final
result after fast consecutive actions without moving focus or announcing an
outdated result. A live region observed in the DOM is not proof that assistive
technology spoke it. Record the reader and browser used, or mark speech as
untested.

## Prove what the interface says happened

For each consequential action, record **action → visible response → actual
effect → what stays intact on failure or edit**. Keep it to one line per
action. Verify the destination or domain state, not just an animation,
banner or success message. For example: change an order option → updated
total in the order summary → the new option and its price appear at review
→ an unavailable option leaves the last valid selection and unrelated
items intact. Check a rapid repeat where it could duplicate a change.

If the site offers choices about optional storage or tracking, check the
behavior they control. In a fresh browser context, inspect relevant
requests and storage before choosing, after refusal and, if supported, after
changing the choice. A dismissed banner is not evidence that optional
requests stopped. Do not add tracking, a consent banner or a vendor merely
to run this check, and do not present this test as legal certification.

---

# UI finishing

Use this pass when a page works but feels unrefined, and before delivering any new visible interface. Structure and art direction set the idea. Finishing carries it through every visible detail. Preserve useful behavior and approved identity: an awkward control does not justify moving the whole flow. On a refinement, keep only the changes that win the matched comparison in Review and release.

## Work on the rendered screen

1. **Pick the slice.** Capture the real page at matched desktop and phone sizes at normal scale. Include the busiest meaningful state as well as the first frame. Pin the facts, states and layout that must survive.
2. **Name the three most visible defects** before touching CSS. Point to the exact element and its peer, describe what the eye reads wrong, and pick one change. Start with composition, then fix text and alignment, then surfaces and feedback. A fresh palette or more animation is not a diagnosis.
3. **Compare at the same crop.** Use a zoomed crop to trace rules, baselines or clipping; judge the result at normal size. Promote a fix to a semantic token or component rule only after it works in the slice.
4. **Finish the reading, not the screenshot.** Re-run the unchanged task with default, focus, selected and disabled states. Check for a blink or jump when real copy changes. If the host cannot render the page, flag visual checks as pending; don't call the UI finished.

## What to change when it looks wrong

| What you see | Adjustment to try | What proves it worked |
|---|---|---|
| The headline, caption and control all shout or have the same weight | Change one role at a time: simplify the display line, strengthen body type, reduce metadata or vary space by relationship. Keep a deliberate break for a short headline; let long content flow. | Main subject and action still read without color. At narrow width, long real labels stay readable without tiny type. |
| A row lines up in CSS but the icon, text or number looks off | Align type on the baseline and glyphs by visual mass. Use an equal slot for control icons, then adjust the asymmetric glyph only if the crop needs it. Align comparable quantities; use tabular numerals for changing values, not ordinary copy. | Change 9:05 to 12:45 or a short label to a long one. Endpoints and nearby content hold their position. |
| Everything looks boxed in, or controls drift apart | Share outer gutters. Tighten space inside groups, then make space between groups. A divider is for structure, a surface for a layer, and a shadow for depth. Correct mismatched corner silhouettes only where rounded surfaces really nest. | Remove a redundant line or surface without losing meaning. In a grouped control, give the perimeter one outline where appropriate, while each focused member remains visibly independent. |
| Fill, tone and selection fight | Separate resting, hover, pressed, selected, focus and disabled. Use accent for action or current state, not as wallpaper. Pair it with a marker, outline, weight, underline or label where needed. Check contrast against the actual composited surface. | A focused, selected control reads as both. In grayscale and forced colors where available, boundaries and necessary cues survive. |
| Photo, illustration, video or glass looks pasted on | Match crop, light direction, scale and contrast to the adjoining content. Treat a material as a surface, edge and backing, not a blur value. Don't use a vignette to hide a poor edge. | The subject and text survive narrow crop and actual bright/dark backings. An opaque or static replacement still communicates. |
| The interface feels dead, busy or fragile on click | Make resting and active states work before adding motion. Reserve room for labels and icons. For a moving indicator, use measured geometry, retarget on interruption, and remove unnecessary motion on reduced-motion settings. Touch cues cannot depend on hover. | Repeated clicks, keyboard use and reduced motion don't flash, leave a stale target, or move the input away. |

Use these checks to fix specific problems. A menu, a dense control panel and a checkout need different type, spacing and emphasis.

## Calibrate with concrete changes

- **Booking ledger:** align times and durations, keep descriptions readable, and let the selected row retain a marker and a visible focus ring. The form doesn't need a decorative panel just because the rows have dividers.
- **Operations panel:** inspect a crowded row with long text, real statuses and a loading action. Compact repetition before shrinking headings, labels or targets. The row and its toolbar can share alignment without sharing density.
- **Photo-led landing:** protect the subject at narrow crop, make one action visible against the actual image, and correct spacing and type before adding effects. If there is no good image, design for the assets you have.

For finishing only, report what changed in the visible screen and where. Passing automated tests is the floor, not proof of visual quality.

---

# Visual calibration pairs

These are original worked decisions, not styles to copy or a benchmark.
For each, identify a default the project does not need, make a specific
replacement, then check the actual opening frame and one interaction.

## Independent repair shop: workshop, not theme demo

- **Weak:** slogan in huge italic display type, technical stock silhouette,
  evergreen gradient and four lookalike cards above a separate booking form.
- **Better direction:** a repair docket anchored on a real choice: two likely
  services with duration and availability, clear priority, one applied
  technical detail from the customer's bike where that asset exists.
  Align type and dividers like a printed job ticket, not a dashboard.
  A close crop of a derailleur can earn a short editorial opener; a fake
  live wait-time badge cannot. If there is no authentic asset, use type
  and timetable geometry instead of pretending to show the actual shop.
- **Evidence:** on a phone, a service selection crosses into booking without
  repetition; editing time preserves service and moves focus correctly.

## Architect's portfolio: material evidence, not a slideshow

- **Weak:** ten cards with equally lit wide-angle images and animated text.
- **Better direction:** open on a specific joint or material intersection;
  leave one quiet column for location and verified constraints. Pull to a
  stable establishing image only after the detail gave the project a thesis.
  Use a solid frame for the specification table and one shared crop between
  detailed and wide views. No ornament panels around every caption.
- **Evidence:** two crops show the same landmark; on reduced motion a cut
  retains both frames and the caption. Proof is visible without scrubbing.

## Product support dashboard: precise does not mean flat

- **Weak:** floating cards, blurred navigation and oversized numbers treating
  history, warning and next action as equally important.
- **Better direction:** a rooted workspace: calm base, one unmistakable issue
  row, meaningful status tokens, visible last update and a persistent summary.
  A discreet overlay may separate filters over the list, but the table never
  depends on blur. Group comparable metrics and give constraints real labels.
- **Evidence:** an operator can select, remove and undo a filter by keyboard;
  the status and focus still read with borders only and delayed results.

## Lesson page: use visual motion to teach

- **Weak:** particles and neon curves decorate a generic formula screenshot.
- **Better direction:** let one annotated figure own the screen. Show the
  effect of a single adjustable quantity against a fixed axis and keep the
  sentence that explains it visible. Use motion only to carry the same
  geometric landmark between states. Use solid text and technical accents
  that distinguish roles, not saturation as a difficulty indicator.
- **Evidence:** a student can explain what changed from either still frame;
  reduce motion, expose values as text and test graph controls on a phone.

## Glass material demo: show a difference, not a filter menu

- **Weak:** dramatically labeled material, arbitrary gradients, unmarked
  backgrounds or stacked glass panes. An animation conceals the comparison.
- **Better direction:** a fixed scene, one reference line or backlight and
  two directly comparable states. Distinguish optical refraction (a ray
  path in a controlled scene) from frosted UI (legible content layering).
  Stage the material with calm incident light and keep captions apart.
- **Evidence:** the reference is stable outside the material; each
  control changes the promised visible feature. Check extreme values and
  light/dark backgrounds; label approximations and unsupported engines.

---

# Visual contract

## Match first, design second
For an extension, pin a specific approved reference. A screenshot shows the target state; the source tells you why it looks that way. Record actual values or point to the source of truth: type family, line height, tracking and treatment of numerals; neutral surfaces and foreground roles; rhythm, corners, outline and density; header alignment and width; animation duration and origin. Say what is pinned and which region may adapt to new behavior. If more than one approved page exists, find shared primitives rather than averaging the designs. Compare the unchanged shell before judging the new stage.

Reference extraction template:
- **Anchor:** screen/commit and width at which it was approved.
- **Keep:** tokens, layout boundaries, primary controls, and states that belong to the existing family.
- **Change:** element, rationale and what observable behavior should improve.
- **Pairs:** same-size before and after; same input, renderer and animation state.
- **Exceptions:** differences the new purpose requires, with a concrete reason.

## Design memory and drift

For an existing family or a substantial new design, keep a small, project-specific contract. Use an existing `DESIGN.md` when available. Otherwise record the contract in working notes or, if the project needs to reuse it, in its own `DESIGN.md`. A single-HTML request still gets a single HTML file. Do not change an approved contract merely to make the current draft pass.

- **Anchor:** name the approved revision, view, viewport and state. Distinguish values read from source, values measured in a rendered screen, and decisions proposed for this brief. If they disagree, report the discrepancy instead of averaging it.
- **Roles, then values:** record just the repeatable choices: type roles and widths, color by job, surface depth, radii by component family, layout boundaries and what can reframe. Pair a representative value with its reason and an explicit exception. Record unknowns instead of inventing brand rules. A token defines a value; it is not a storyboard.
- **Invariants:** state what must survive in new screens, narrow layouts and busy states. Mention one pattern to reject and why, rather than banning a color or layout everywhere. A product render may need containment while adjacent editorial photography may crop.
- **Drift review:** inspect the exact rendered target and baseline at the same width, state and zoom. Sample one opening, one repeated primitive and one stressed state. Separate unapproved drift from an intentional exception. Report a difference as **viewport/state → expected → observed → repair or approved exception**. Token checks can catch inconsistent values, not poor composition, clipped subjects or unclear actions.

A Markdown consumer can use this contract without a CLI or network. Keep the rules needed for this task in the chat guide or supplied attachments, not in a temporary folder the receiving chat cannot read.

## New visual direction
Write one sentence: “The user sees **[specific aspect of the product]** through **[visual idea]**, so **[decision]** is easier.” Test with a representative section or realistic data. Do not make all screens expressive in the same way: a portfolio can be editorial while its tools need information density and obvious states.

Ask what the composition is drawing attention to. Use typography to organize decisions rather than as decoration, and contrast first for meaning. Keep type levels and alignment through long labels, translated labels and narrow containers. Use original imagery when available. Don't fight a reference with a new typeface, layout or material unless the user asked to change that layer.

## Specific examples
- Product in 3D: use the view to explain assembly, fit or a configurable feature; provide a still and preserve controls without 3D.
- Restaurant: show the food and the actual path to visit or order. Use verified information or explicitly labeled examples.
- Technical portfolio: show the feature doing work. Demonstrate specific inputs, outputs, limitations and reuse, not claims about conversion or a client that does not exist.

## Compare without drifting
For sibling projects, sample the identical shell under the same viewport, zoom,
language and state. Track each difference to an approved decision, not a mood
board. A good alternative layout is still a regression if the assignment is
preserving the existing system.

---

# Web engineering

## Architecture crosses product requirements, not popularity
- **Plain HTML/CSS/JS:** isolated demo, brochure, prototype or one-page artifact with no app runtime. Keep the offline HTML build if the user needs to open a file directly; test it without a network, not only under a dev server.
- **Static generation/content-first:** several pages, a content model, SEO and very little state. Ship interaction only where needed.
- **Application stack:** justified by shared component state, authenticated routes, server-dependent data, collaboration or explicit deployment/runtime constraints. Prefer the already chosen framework when it can do the job. Record why not to add a runtime, not only which runtime was chosen.
- **Persistence or payments:** use verified integrations and honest statuses. A prototype does not silently become a live transaction.

## Layers and fallbacks
Use intrinsic sizing (grid, flex, content width) before exact viewport coordinates. Add a breakpoint when the composition no longer works, not because a particular phone exists. Verify longest text in both supported languages and overlays with zoom. For graphics, decouple world size from pixel density; cap render resolution deliberately. Use a bounding viewport and prove both minimum and maximum effect states keep the subject inside it. Don't fix clipping by cropping off the symptom. Stop work offscreen and when a page is hidden.

Motion must explain ownership, order, position or state. Run an interruption immediately after activation, rapid input, direction reversal and reduced motion. No-hardware or no-JS alternatives must still show content and allow the primary task. Inspect a measured bottleneck before introducing animation libraries, layers or GPU complexity.

For performance, compare like-for-like measurements: same device or emulation, network conditions, screen size, browser, flow and dataset; distinguish a lab observation from field data. Set budgets appropriate to the product for initial bytes, expensive effects and responsiveness; track the cost of the new feature against the baseline. Preserve dimensions for media and defer offscreen work. Test quick exit and re-entry on mobile.

For apps that genuinely require JavaScript, no-JS may mean a still, an alternative path or a clear statement of what cannot run. Do not claim parity. For measured framing, isolate the subject from the backdrop; compare its occupied bounds against a meaningful margin at the largest effect and the narrowest stage. Record device pixel ratio or use CSS pixel bounds.
