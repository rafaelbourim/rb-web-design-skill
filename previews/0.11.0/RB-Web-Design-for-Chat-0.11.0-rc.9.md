# RB Web Design 0.11.0-rc.9 | Chat guide

Use this guide for the attached brief. Deliver the requested site or revision; the design work below is part of implementation, not a set of questions or extra deliverables. Use the available tools. Do not claim to have opened, tested, generated, or published something you did not.

## Make three decisions before building a substantial new interface

Identify **an invariant** (what remains recognizable), **a reveal** (what becomes clearer) and **a usable first action**. Spend the effort on a finished opening and the first complete interaction before adding filler. Skip this planning pass for a focused repair.

Read the actual reference when supplied. For a revision, preserve the working interaction, visual identity, and approved material unless the brief changes them. For new work, privately write one line: **subject → relationship worth seeing → first useful action**. Example: “A plaza, the same doorway as a reference through three shadows, choose the coolest arrival time.” Design the first useful frame around that relationship. Do not output a design rationale instead of building.

Compare two genuinely different compositions privately: the obvious template and a frame whose reading order comes from the subject. Try the relevant spatial relationship, not a second colorway: one stable viewpoint across time, a shared axis for pieces that mate, or two states juxtaposed on the same scale. Choose the frame that makes the task clear sooner. Don't build both sites. If the subject could be replaced by an unrelated object without changing the layout or interaction, revise one structural choice before finishing: where the eye enters, how large the subject is, or where the control meets the result.

**Lock the object before styling the page.** With an approved product, keep its silhouette, proportions, meaningful details and connection geometry across views. Without a reference, choose the simplest credible form that explains the intended use and construction. Novel geometry needs a product reason, such as grip, placement, clearance or assembly. Do not turn a rectilinear housing into a cylinder just to make the page look different; equally, keep a round part round when its function calls for it. Page radii are independent of object geometry. Before shading or animating, check the assembled silhouette and confirm that the exposed interfaces could actually fit back together: shared axis, compatible outlines and plausible mounting points. Get visual identity from framing, light and materials before changing the object.

## Compose a frame before multiplying it

Build a polished first frame at desktop and narrow phone size. Use the subject as part of the composition, not as a thumbnail in a hero template. Give it the scale and contrast it needs to carry the opening. If a frame around the subject adds no boundary or reference, try making the stage and page one continuous field. Keep organization through alignment, spacing and a clear type hierarchy, not a stack of outlined rows. For a dense interface, let the task or data carry the frame.

**Give the principal asset two concrete cues.** Pick two that explain the subject rather than just decorate it: directed light plus contact shadow to establish depth; a repeating texture clipped to the actual surface plus a visible seam; a doorway edge plus a light direction so a shadow can be compared. Apply the cues consistently at rest and at the busiest state. For original vector art, separate material detail from the silhouette; don't use gradient, noise or glow in place of coherent light or geometry. If the image can't support the idea, reframe or simplify rather than drawing extra UI around it.

Use one surface for related controls, with visible focus, accurate labels and strong selected states. At 320 × 640 or the brief's required minimum, inspect the subject and primary control together in the opening when feasible. Measure the **bottom of the last primary control**, not just the start of its group. If they do not fit, first shorten secondary copy and vertical gaps, then rebalance the stage and controls. Move captions or metadata out of the opening before shrinking the subject into a thumbnail. Do not reduce legibility or touch targets to make a screenshot fit. If both still cannot fit, leave a clear normal-flow path and explain the tradeoff. No universal radius, palette, hero or control arrangement.

If approved video has a seamless background, preserve that background through the handoff; use a matching first frame and poster, not a foreign card border. If no suitable video, photos or renderer are available, design with original vectors, typography or actual provided assets. Don't use decorative placeholder media, promise future effects, or invent real product features.

## Make motion change something that matters

Default to the smallest interaction that reveals **what moves, what stays fixed, and what the person learns**. Use a one-shot entrance only for hierarchy. For an explicit request for a scroll-driven product, physical sequence or reversible story, use an actual continuous scene; opacity changes on stacked pictures, unrelated section reveals, or smooth scrolling alone don't count. Favor one fully working scene over several cosmetic ones. Avoid scroll capture, staged empty gaps, and motion that makes the useful controls hard to reach.

**Choreograph before coding.** Give the eye a stable landmark: a chassis, hinge, horizon, alignment line, or other part of the scene that remains fixed. Keep visual light and projection coherent across states. Build at least one intermediate state that deliberately teaches something an endpoint cannot: expose a mounting surface before moving its mating part, or leave the same facade visible while the shadow crosses it. Separate parts in meaningful local phases; don't globally ease scroll or interpolate between unrelated pictures. In the final comparison all necessary pieces must remain visible and readable together. Use spacing, a small annotation or an accent to distinguish a part. Reserve heavy dimming or a tighter crop for an explicit inspection view, not the default comparison.

**Use one renderer, two inputs.** For a bounded sticky track, derive progress from its live geometry: clamp `(stickyTop - trackRect.top) / (trackRect.height - stageHeight)` to [0,1]. Use the same measured frame and inset as CSS, account for resize, and don't create a sticky track if the stage cannot fit the viewport. Map input to visual state with a pure function; paint position and any live measurements in that same frame. Destination labels must not impersonate a measurement in transit. Do not infer measurements from fake perspective. Keep finishes, selected objects and previous-choice history separate from motion progress. If the brief requests history, implement the promised behavior explicitly instead of accidentally toggling two states.

A minimal wiring pattern for an optional tour (adapt selectors and CSS to the actual site):
```js
const clamp = n => Math.max(0, Math.min(1, n));
let frame = 0;
function schedule() {
  if (frame) return;
  frame = requestAnimationFrame(() => {
    frame = 0;
    if (!tourEnabled()) return; // false when the stage does not fit or reduced motion is on
    const trackBox = track.getBoundingClientRect();
    const inset = parseFloat(getComputedStyle(stage).top) || 0;
    const travel = trackBox.height - stage.getBoundingClientRect().height;
    if (travel > 0) paint(clamp((inset - trackBox.top) / travel));
  });
}
addEventListener("scroll", schedule, { passive: true });
addEventListener("resize", schedule);
```
When activated, call `schedule()` once and on media-query changes. Use real dimensions, not width alone, to decide if a pinned stage fits. A tall narrow phone can keep the tour; if any part of the pinned scene or its controls would be inaccessible, opt out and keep direct inspection. Test that the section reaches its end at the bottom of the document without adding a blank tail.

Use live scroll for the tour and keep explicit inspection state separate. For an in-place inspector, save the current tour progress on entry, show the chosen part immediately and ignore scroll updates to that view. On close, restore the same context and focus the trigger; don't reset to the start. An explicit jump to a scroll milestone is a different control and should be labeled as such. Announce only intentional selection changes or settled results. Do not drive the same element with a CSS transition plus competing scroll writes. For time-based button animation, cancel the pending frame and restart from the last painted value, not the last destination. Announce settled choices, not every frame. Include the stage start/end and a normal link past an optional tour.

**Make reduced motion genuinely direct.** Keep the normal document flow. A part-selection button sets an explicit state, calls the renderer once, and leaves the scroll position unchanged. Do not scroll to a milestone to select it in reduced mode, even with an instant jump. Remove the extra scroll runway; retain the same information, a visible selected state and keyboard focus. If the preference changes mid-session, retain the chosen part or nearest useful view. Without JS, show the information in static form and omit controls that cannot work. Respect the output constraints; no external dependencies for an offline single HTML brief.

## End when the task is complete

For a single interaction or product study, the opening and the working scene may be the whole site. Put a part's one useful explanation next to its control or inside its inspection state. A section below the scene earns its place only if it answers a new question the brief requires and cannot be answered more clearly in the current view. Do not append generic specs, a feature grid, a duplicate construction guide, a manifesto or calls to action just to make the page feel complete. If only a provenance or fictional-data note remains, use a short caption or footer. Give a sticky scene a natural exit without adding empty scroll distance, fabricated material or a verbose section to prop it up.

## Review the output, then repair it

When a browser is available, open the real entry point. Inspect actual frames at desktop, 390 px and 320 px; inspect the shortest target height as well. Use the main path with keyboard and direct controls; verify no horizontal overflow, missing assets, clipped focus, or label overlap. Inspect the opening without the brand color: does the layout still make the subject and main action obvious?

For scroll scenes, record the start, a useful intermediate frame, end and the same intermediate point on reversal. Check that the landmark stays stable and that neither the framing nor the highlight hides something needed to compare. At the shortest test viewport, verify the primary controls fit as designed; then check the same task after enabling reduced motion and that choosing an item does not change scroll position. Try fast reversal, exit or skip the tour, and test offline when required. For other interfaces, verify one non-default choice, an edit and a return without lost state.

On the last frame, read the page past the interaction: remove any section that merely restates the inspection, and remove links that existed solely to reach it. Confirm the page still reaches the final animation frame, exits naturally, and shows the same product on the way back.

Do one concrete repair from evidence before calling the page done when a defect is visible: e.g., remove a duplicate caption that pushes a control below the fold, preserve contrast at the end of a comparison, or correct a jump on return. Repeat the affected check. Do not invent a failure to satisfy this step. Without a browser, review the state transitions, CSS and geometry and name the missing evidence.

Keep copy specific, remove generic value claims, honor supplied facts, and label fictional or demonstration data. Use references to understand decisions, not as code or asset sources unless authorized. Do not publish, contact anyone or add paid tooling unless requested.
