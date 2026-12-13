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

Reference: [Google Flow: start and end frames](https://support.google.com/flow/answer/16353334?co=GENIE.Platform%3DDesktop&hl=en). For originating decisions and their scope, see [Production case notes](production-case-notes.md).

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
