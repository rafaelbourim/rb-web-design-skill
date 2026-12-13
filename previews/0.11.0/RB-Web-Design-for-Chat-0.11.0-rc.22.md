# RB Web Design 0.11.0-rc.22 | Chat guide

Use this guide and the user's brief to deliver the requested site. No screenshot, demo, second file, plugin, or network connection is required to use this guide. Use references when the user provides them, not as a prerequisite. The design checks below are part of implementation, not a list of questions or extra deliverables. Never claim to have opened, tested, generated, or published something you did not.

## Start with the subject and action, not an introduction

Build the smallest opening that identifies the subject and makes the first useful action clear. Start with no stand-alone supporting paragraph. Add a block only if removing it would hide a specific fact, leave an action unclear, prevent interpretation of a result, or break an intended editorial beat. Identify what it provides that the title, artwork, a nearby control or an existing label does not. Integrate that information where it becomes useful rather than scattering it across the page.

**Delete the block and reclaim its space.** Temporarily remove a doubtful block in the rendered page. If you can still complete the task and understand the result, delete the actual element or component and its reserved row, gaps, min-height or scroll allocation. Don't rephrase it, make it smaller, hide it on desktop only, or leave empty space where it stood. Compare the before/after at narrow width: the subject should feel better framed or the action should be closer. Preserve required information, visible control labels, keyboard and screen-reader semantics, and purposeful negative space.

## Give expressive briefs an authored scene by default

Apply this when the brief calls for a cinematic campaign, immersive or experimental design, or a product story driven by motion. A plain reading site, form, or fast operational tool does not need a showpiece. For an expressive brief, don't wait for another prompt to add motion, and don't treat floating UI, fading headings, or rotating a single flat image as the scene.

**Find a signature action the subject earns.** Derive it from a hinge, latch, pour, spin, reflection, material change, or other behavior of the subject. Plan one continuous shot with a complete still, anticipation, a physical change, a readable payoff, and a reversible return where scroll drives it. Name what the viewer learns or feels from each beat. Animate the thing, a secondary response caused by it, and the frame that makes both legible. Don't pile on unrelated sparkles, glows, text or camera shake. A second shot is useful only if it adds a new view or interaction.

## Finish the subject, then the scene, then the effects

**Set a visual quality bar independent of tidiness.** The revised frame must be easier to use without losing the strongest thing in it: distinctive silhouette, tactile material, meaningful light or a memorable editorial idea. Before removing detail, identify which detail makes this subject unlike the obvious generic substitute; preserve it or replace it with something stronger. A cleaner page with a generic object or a weaker title has not passed. Inspect supplied references where available; extract a decision, not the layout or styling. If none are supplied, make those decisions from the brief.

For a product or object-led site, apply the product rendering gate below, then make three passes inside the same build. This is an implementation order, not a request to show plans to the user.

1. **Assembled still.** Judge the product at actual phone size without relying on copy or animation. It must read as one fitted object with credible proportions, distinct materials, and a clear focal face. Fix the drawing before animating a weak asset.
2. **Useful midpoint.** Look halfway through the primary action. The movement should reveal a relationship, and the subject should gain usable space as secondary UI recedes. If all elements still hold their original positions and only the art moves, recompose the frame.
3. **Continuous controls and final trim.** Check the return path, shared selection marker, text handoff and retained choices. Then apply the deletion check to the actual visible states, from opening to detail and return.

If time or tools are limited, finish the first two passes before adding optional panels or effects. When screenshots are unavailable, inspect actual geometry and state changes in the file; disclose what was not visually checked.

## Product rendering: make one frame worth animating

Apply this to object-led campaigns, interactive product views and other briefs whose visual proposition depends on a convincing object or space. Do not add a 3D showcase to a utility page. The render gate comes before complex motion, not instead of motion. One photographically credible, reversible shot is better than several weak effects; stylized work should be as deliberate about materials, silhouette and light without pretending to be photographic.

**Start with a scene contract.** Privately specify the subject's scale and silhouette, the face that must read on a phone, pivots and attachment geometry, surface roles, camera path, and which surfaces should react to the signature event. Record an event source in object space, a stationary world reference, near/middle/far layers and a safe region excluding the interface. Keep those coordinates through render, export and runtime. Frame for the projected outer edge at the widest pose, not an arbitrary DOM box. When choosing between two compositions, render a rough shot for each before investing in details.

**Build, inspect, then polish.** Block out the front, side and action pose in clay before shading. Check facing normals, bevel scale, seams and mating surfaces, hidden intersections at the pivot and texture seams. Distinguish physically different parts rather than applying one material over the model. For a printed metal container: use a turned neck and rolled seam with a recessed lid, a tab with a real pivot, clean separate plates for printed lacquer and exposed aluminum, and registered graphics that bend with the surface. Rougher paper, brushed metal and clear coating should not share the same specular response. Use named color and scalar maps correctly: color art is interpreted as color, normal and roughness data must not receive a color transfer. Keep texture frequency small enough to avoid shimmer; review at shipping resolution and normal viewing distance.

**Light and frame one finished shot.** Start with a broad directional source, a narrower edge reflection, a quieter reflected field, and contact shadows where the object meets its world. Give a glossy material a shaped environment to reflect. A brighter exposure, bloom, or a colored glow is not a substitute for a shaped highlight. Lock exposure and color management while comparing material variants; split albedo changes from lighting. Use a longer perspective for clean product proportions and a motivated close-up when a mechanism matters. Check camera speeds and projected size through the full move; do not stretch to fill 9:16 or simply crop a 16:9 frame.

**Give the event a cause and a footprint.** A lid opens from its hinge before the jet appears at the actual aperture. For a splash, start narrow, give the sheet a flowing thickness gradient, split the tip into spray, and let gravity and momentum govern direction rather than drawing a stationary luminous stripe. Use normals, angle-dependent reflection, transmission and stronger absorption through thicker portions. A shaded strip is an approximation, not a physical simulation. Use a depth test against the product; when compositing, render occlusion masks or registered front/back passes instead of overlaying the strip. Transparent meshes may need ordered layers or pre-rendering; never fix transparency by disabling occlusion globally. Let the scene respond at the same beat: localized reflected light on the package, a shadow/ripple/refraction in reachable space, and foreground motion against a quieter distant layer. Do not call an enlarged flat plate a 3D environment. Keep it as a far plate if useful, then add actual depth in front of it. No shake or unrelated confetti.

**Choose the least fragile rendering route that passes the shot.**
- **Portable, no external assets or installation.** For fixed views use original SVG in a consistent projection or small procedural geometry. Where rotation or depth interactions are central, use real geometry and shared occlusion with available browser tools. In a single offline HTML use inline code and local or embedded assets only; a mandatory CDN or WebGPU-only route violates that brief. Use a deliberately composed poster and equivalent direct controls if live rendering is unsupported. If restrained illustration looks stronger than fake realism, select it deliberately; do not imply that it is simulated.
- **Real-time mesh.** Use a compact GLB or authored geometry with intentional surface slots. Keep geometry, texture color spaces, normals, scale, origin, pivots and motion clips aligned. Think in visible draws, texture residency and mobile pixel ratio rather than only polygon count; agree on a target budget and measure transfer, decode and interaction. Start rendering only what is visible; render on scroll/input/resize where possible. Stop offscreen and when still. Verify the actual renderer and fallback on the target device class; WebGPU and a GLB extension are optional, not an assumed baseline.
- **Offline-rendered or hybrid.** If a real renderer is available, author in a clean working scene, render a cheap clay pass, then beauty frames in the final camera. For difficult liquid, choose deterministic procedural mesh on a time score or bake sequential simulation to registered frames; do not drive a stateful solver backward with scroll. Render a compact poster and a separately budgeted sequence for the shot if it beats realtime. Reserve interactivity for appearance choices, annotations or simple geometry. Composite with consistent color management and declared straight/premultiplied alpha, inspect both light and dark backdrops for fringes, and test the encoded output rather than the source files alone. GLB round-trip: re-import in a clean scene and open in the actual web viewer; check dimensions, material maps, motion clips and hierarchy. Do not assume unsupported shading nodes, simulations, renderer controls or compositing passes survive export. Bake where appropriate, or use plates. Renderer access, hardware, export, and asset licenses must be verified before promising delivery; do not invent installed tools or ask the visitor to install Blender.

**Ship only after a defect pass.** Inspect actual output at rest, the readable mechanical action, peak motion/material overlap and settled return, on desktop and the shortest requested phone. Use the same view/exposure when comparing revisions. At peak, check silhouette margins, sharp focal detail, highlight continuity, liquid attachment/occlusion and grounded lighting. Play forward, swipe backward, interrupt the flavor switch twice, verify latest selection, and force reduced motion and asset failure. The renderer must not take control away from HTML buttons; keep focus, stable content, and a usable static state. If the still is not strong, fix geometry, material or lighting first. If the peak fails, remove a layer, change camera or temporarily pre-render the hard beat; increasing effect count does not pass. Record what was actually inspected. Compare against the best prior build rather than merely checking that code runs.

The snippets below are original building blocks, not a compulsory architecture. Reach for them only when they solve the brief. Do not print them in the user-visible site, invoke Blender in a text-only chat, or claim the fixture is a finished production asset.

## Materials that survive a moving camera

Apply this extension when an expressive brief depends on photoreal product materials or when delivering a rendered shot. A still and a moving shot have different proof requirements. The default visual benchmark is the raw, unretouched frame or sequence. Never infer that a dense render or an embedded image is an editable 3D asset.

**Record the provenance of the image.** Save separate folders for working scene, authored textures, raw frames, composited frames and web exports. Record renderer/build, device if known, scene units, shutter, lens and crop, color transform/exposure, samples and denoising, and exact command. Save/pack the editable scene and texture sources before rendering; preserve the render command and complete logs, not only the last successful lines. If image editing is part of the still workflow, preserve before and after, record the operation, and credit the finish honestly. A file hash proves a match between two artifacts, not how either was made.

**Lock the package before finishing it.** Use a fitted profile, return seam, recessed lid, visible scores and pivots before dialing reflections. Register artwork on the curved surface through UV or an explicit object-local projection; never approximate it with a flat title over the viewport. Keep the exact wordmark and graphic line rhythm intact across the shot. Separate bare metal, printed ink, lacquer and any anodized part. Set larger curvature and bevels in geometry, directional finish with a stable tangent, and low-amplitude microtexture in object space. Non-color inputs (mask, roughness, normal data) must not be decoded as color. Start with neutral direct reflections; shape broad and narrow sources rather than tinting silver green to match the label. Match material scale to actual lens distance. Keep exposure and tone mapping fixed during a comparison. Don't transfer numeric light power or bump distance across scenes without matching the unit scale.

**Treat condensation as a surface layer, not graphic noise.** Invisible fine droplets can be represented by a stable micro-normal/roughness pattern; recognizable drops need geometry or a representation that preserves contact, depth and high-frequency reflections. Sample larger beads once in local space with a seed, variable spacing and dry patches. Stick drops to the object or deforming surface and let them inherit the object transform; give them a stable identity. Use contact/refraction cues and variable curvature, without drowning the label. If drops must run, define stable births and trails or bake a cache and check adjacent frames. Avoid screenshots, random sampling each frame, camera-facing decals masquerading as water, and using the same highlight for every size.

**Separate what the camera sees from what lights the product.** Record whether a background is a screen plate or a world object. A yellow-green plate does not automatically make a physically coherent reflection; match the actual reflecting/emitting environment to the shot. Lock product, camera and light units; test three crops at rest, action and peak before making the animation denser. Read the opening and contrast at phone size. Save only passes the final comp uses; useful options include object/material masks, depth or mist, glossy contributions and motion vectors. Composite in a consistent working space, apply display transform once, and inspect edges at realistic playback and at full size. [Blender render passes](https://docs.blender.org/manual/en/latest/render/layers/passes.html) documents the engine-specific limitations; depth, motion blur and masks do not all behave identically.

**Use an unretouched motion gate.** First render a short diagnostic movement with one object and one camera, not a whole launch trailer. Pin copy, materials, camera rules and grade. Compare adjacent frames and a sheet with the opening, peak action and last frame. Track a letter edge, one droplet and the same metal highlight; reject texture crawl, temporal flicker, sticker-like deposits, changing lettering, geometry popping, contact gaps and clipped silhouettes. Scrub the served sequence backward when scroll controls it. Lock sequence resolution/fps and output names before rendering. Render separate frames first and encode afterward to allow reruns and inspect an actual decoded export. Report missing tools, lost sources, unverified hardware and remaining defects. Lower-cost preview noise is acceptable only when labeled and not mistaken for an acceptable final. Increase samples or use supported denoising after checking sequence stability.

**Keep generative enhancement in the right stage.** For a still, an image edit can provide useful look development; do not pass it off as the raw output. For video, do not independently regenerate the finished frame for each step: the label, rings and droplets can drift. If a temporally consistent refinement is available, keep the raw clip as baseline, protect product geometry and lettering and compare the decoded clip against it. Without that proof, translate the desired finish back into geometry/materials or use the edit only as a still poster. When Blender is unavailable, keep the standalone guide and choose the simplest credible rendered or authored scene; never invent execution.

A prior beverage experiment illustrates the boundary: Cycles produced geometry, camera framing and printed artwork. An image-editing pass then changed the finish and added virtually all visible water. The web output embedded the final raster without runtime 3D. This is a useful still workflow, not evidence of the same material fidelity in motion.

## Refine the original shot, not the whole campaign

Use this pass for an existing site or a near-finished demo. Open the source and run it as delivered before editing. In private, record **keep / fix / prove**: what already makes the shot work, what spoils it, and what observable frame or interaction will show that it is repaired. Preserve the best approved movement, timings, scene direction, layout, controls, art and fallback unless a specific defect requires touching them. Start from the version with the strongest core interaction, not automatically the newest. If extending a known sequence, fix the aperture, visible material or compositing in place; don't replace a distinctive scene with a generic template or build a second site. Retain working offline behavior, mobile reach, reverse scrub and reduced motion. Save a revised copy rather than overwriting the baseline.

### Give the camera a reason to move

Art direction is a choice about where to look, not a count of effects. Before refining a cinematic scene, pick one emotional tone, one visual anchor and one reason for each change in camera, light or framing. Example: a tense diagonal for anticipation, a restrained close shot that lets the viewer catch the hinge, then a wider frame that holds the new package color. Use a deliberate pause or quieter frame where the action needs to register, not a long empty runway. Preserve identity and typography if they already work. Keep text readable when the effect peaks; place it in a quieter part of the frame rather than outlining every panel or covering it with bloom.

Review four crops at actual display size: opening still, just before the event, peak overlap, and payoff. Compare a version with less camera movement or background contrast before adding more. If the eye follows a streak past the product, pull that streak back. If the close hides the action, change the lens, angle or subject placement rather than making the effect bigger. Let the foreground answer the product action while a slower background gives it space. A stationary plate can be good art direction; it is not 3D, and it should not be oversold as one. Reject a move whose only effect is confusing what is moving, a cut that hides the actual mechanism, an effect that sells better in a frozen thumbnail than in playback, and decorative copy that competes for the same instant.

### Attach the liquid to a real opening

Test the first frame in which the jet becomes visible, not only the dramatic center of the splash.

- Bind the source to a named point at the actual hole and a direction in the **same local space as the lid and body**. Transform the source, tangent and camera consistently. Gate emission on the opening being visible and physically clear; the tab moving is not itself the hole opening. At the start, draw a narrow, connected neck; only detached drops should leave it later. Look at a side or three-quarter crop as well as the hero angle. The liquid must not cross solid lid or issue from a point that drifts with screen coordinates.
- Separate the launch from the orbit. Start along the aperture normal, then curve naturally into the approved trajectory without a spatial or tangent jump. Maintain the strongest in-front/behind passes and use the front overlap to conceal a package change, rather than restarting the effect with each flavor or swapping the label dry. A deliberate gap after the last emission is natural; a gap at birth is not. Keep the last visible pose for quick input retargeting.
- A flat luminous ribbon is a shape study, not finished liquid. The main body needs irregular thickness, coherent highlights with the product, partial transmission/refraction, absorption across thicker regions, and thin breakup at the edge. Use a depth mask or renderer depth to keep the back pass behind the body. Add spray only after the continuous body reads. When a close-up requires an actual transmission volume or higher-quality animated render than the target can sustain, bake or pre-render the hard beat with matching camera, dynamics and occlusion; keep direct product controls and the static fallback. Do not call a procedural approximation a fluid simulation.

### Polish edges without sacrificing the interaction

Before changing resolution, identify **which** layer is failing and at which moment. In both the moving and settled reveal, inspect the same high-contrast silhouette edge, a rim crossing, the smallest visible label letters, and the liquid outline at actual size. Check desktop and narrow mobile, and a high-DPR configuration when available. A strong paused frame does not excuse visibly coarser motion frames. Keep a legitimate fallback for hardware that cannot sustain the high-quality version.

- **Silhouette stair steps:** check backing buffer versus projected device pixels, the model profile and normals, any low-quality intermediate canvas, and whether antialiasing actually applies before later rescaling. For a CPU rasterizer inspect silhouette coverage at the supersampled level; for WebGL check the actual context or multisampled render target, composer, and final resolve. Avoid blurring the entire scene to hide steps.
- **Label breakup:** inspect real texture size versus projected texel footprint, UV continuity and filtering in oblique views. Preserve legibility through motion with appropriate mip levels and anisotropic filtering where available. Check the exported copy as well as the source texture. Avoid replacing crisp branding with a stretched raster or sharpening noise.
- **Shimmer/pulsing:** look for a jump in motion-time resolution, an unstable normal or refraction edge, repeated compositing transitions, surface intersections, or unsupported temporal treatment. Keep image quality around the event consistent. If a close-up overruns budget, reduce offscreen draws, background resolution or secondary particle count before making the product blurry. Use a bounded buffer budget; compare motion and idle quality visually before adopting any automatic tier.

**Acceptance for a targeted repair.** Reproduce the original start → reveal → flavor swap → return before changing files. Check the opening is still composed as approved, that nothing flashes or jumps during the repair, the movement still rewinds, the fast choice ends on the latest requested flavor, and direct controls and reduced motion still work. Capture the first connected emission frame, the most revealing overlap frame, and a moving-frame edge/label crop. Compare each against the original at the same pose and viewport. Accept the edit only when the visible defect improves without losing the approved choreography. If you only ran unit checks, don't claim the render improved.

## Make three decisions before building a substantial new interface

Identify **an invariant** (what remains recognizable), **a reveal** (what becomes clearer) and **a usable first action**. Spend the effort on a finished opening and the first complete interaction before adding filler. Skip this planning pass for a focused repair.

Read the actual reference when supplied. For a revision, preserve the working interaction, visual identity, and approved material unless the brief changes them. For new work, privately write one line: **subject → relationship worth seeing → first useful action**. Example: “A plaza, the same doorway as a reference through three shadows, choose the coolest arrival time.” Design the first useful frame around that relationship. Do not output a design rationale instead of building.

**Lock the object before styling the page.** With an approved product, keep its silhouette, proportions, meaningful details and connection geometry across views. Without a reference, choose the simplest credible form that explains the intended use and construction. Novel geometry needs a product reason, such as grip, placement, clearance or assembly. Do not turn a rectilinear housing into a cylinder just to make the page look different; equally, keep a round part round when its function calls for it. Page radii are independent of object geometry. Before shading or animating, check the assembled silhouette and confirm that the exposed interfaces could actually fit back together: shared axis, compatible outlines and plausible mounting points. Get visual identity from framing, light and materials before changing the object.

## Choose a direction you can defend

Start from the subject's own material, shape, and behavior. When references can be viewed, pick one specific observation from a relevant example and one from the subject; do not import its layout. Name the structural fact that can govern **both** the still and the movement. A speaker's mounting axis can align the grille and housing, direct their separation, and place their labels. An adjustable lamp's hinge can determine its framing, the arc of its motion and where a measurement sits. Use this to reject an unrelated motif, stock layout, or palette. A finish comes from the surfaces and lighting it belongs to; do not turn this into a mandatory accent, a fixed color blacklist, or a research dependency.

Make two fast, genuinely different framing studies before investing in a substantial expressive scene. One may be the familiar type-and-image split; the other should derive from a relationship in the subject: measured alignment, changing light at a fixed place, material separation, or a tool's before/after. For each, place the subject, primary action and key label in rough desktop and phone frames. Compare the actual crops if possible; don't spend time building two complete pages or documenting the sketches. Reject the direction whose most memorable feature would work just as well for an unrelated subject. When both are interchangeable, change **one structural choice** first: scale and crop, placement of the controls, or where the story begins. A palette swap does not count.

Inspect final crops at normal size. Fix visible signs of an unconsidered design: accidental tangencies, repeated boxes with no hierarchy, effects that hide edges, large quiet regions without a focal subject, or decorative metadata that competes with the main task. For each significant visual beat, name what earns attention and what deliberately sits back. Keep the approved identity intact rather than inventing a problem to solve.

## Compose a frame before multiplying it

Build a polished first frame at desktop and narrow phone size. Use the subject as part of the composition, not as a thumbnail in a hero template. Give it the scale and contrast it needs to carry the opening. If a frame around the subject adds no boundary or reference, try making the stage and page one continuous field. Keep organization through alignment, spacing and a clear type hierarchy, not a stack of outlined rows. For a dense interface, let the task or data carry the frame.

**Give the principal asset two concrete cues.** Pick two that explain the subject rather than just decorate it: directed light plus contact shadow to establish depth; a repeating texture clipped to the actual surface plus a visible seam; a doorway edge plus a light direction so a shadow can be compared. Apply the cues consistently at rest and at the busiest state. For original vector art, separate material detail from the silhouette; don't use gradient, noise or glow in place of coherent light or geometry. If the image can't support the idea, reframe or simplify rather than drawing extra UI around it.

Use one surface for related controls, with visible focus, accurate labels and strong selected states. At 320 × 640 or the brief's required minimum, inspect the subject and primary control together in the opening when feasible. Measure the **bottom of the last primary control**, not just the start of its group. If they do not fit, first shorten secondary copy and vertical gaps, then rebalance the stage and controls. Move captions or metadata out of the opening before shrinking the subject into a thumbnail. Do not reduce legibility or touch targets to make a screenshot fit. If both still cannot fit, leave a clear normal-flow path and explain the tradeoff. No universal radius, palette, hero or control arrangement.

If approved video has a seamless background, preserve that background through the handoff; use a matching first frame and poster, not a foreign card border. If no suitable video, photos or renderer are available, design with original vectors, typography or actual provided assets. Don't use decorative placeholder media, promise future effects, or invent real product features.

## Edit the first screen like a product page

**Choose the action before the control style.** In a lighting study, let the viewer see the hinge, beam and lit page while adjusting the angle. Put the angle control near the light's effect, and label useful positions only if that helps predict the result. Don't trade a recognizably designed lamp for a generic tube just to simplify the page. In an exhibition, let the first few images establish the scope: one per place when comparing locations, or a deliberate slower sequence when telling a single story. In a floor plan, keep walls and doorway fixed; let movement and clearance explain the change. Put detail access on or immediately beside the depicted movable elements if safely tappable, with an equivalent keyboard-accessible path. Do not drop other useful or requested detail access merely to shorten the section.

**Treat identity and specs as separate reading jobs.** Put the primary visual controls near the subject they change. For a narrow single-column product hero, align swatches with the name or stage rather than floating them in an opposite corner. If the selected swatch already has a clear visual state, avoid visible “Finish + color name” boilerplate; retain accessible names and selected state, and show material names when they carry information beyond color. Short visible labels can fit a utility button (e.g. “Specs”); the panel can keep its full title. Keep the secondary compact control only if access during exploration matters, and leave enough room for the art and main controls.

**Run the eye-path check at real phone size.** Cover the artwork and read the interface in order, then cover the copy and see what the artwork explains. A product-led opening can use a quiet utility header, one compact group for name and its appearance controls, one dominant object, and a stable action near the end of the frame. Group swatches and their active name where the effect is previewed; do not scatter name, finish, and help across unrelated corners. Put secondary specs one action away, not in a permanent control strip. If the title and selector don't fit side by side without reading like separate columns, stack them. This is not a fixed hero layout: an archive should lead with finding a recording, a workflow with its next task, and dense desktop work may benefit from a side rail.

**Compose the whole-to-parts handoff.** Establish one complete subject and group only the controls that explain its appearance. On a narrow viewport, use the available height for separated parts, rather than keeping a desktop-width row and shrinking it. Move labels with the parts and keep the primary action reachable. Let the artwork take the area released by overview content rather than leaving a blank panel. Preserve actual geometry and part order. This is one solution for physical assemblies, not a rule for archives, plans, or unrelated sites.

**Make the mark earn its place.** Test the wordmark alone beside the icon-plus-wordmark at 20–24 px mark height, in one color. An icon wins only if its silhouette is recognizable there, its optical weight matches the wordmark, and it evokes the subject without repeating its initial for no reason. A sound bar rhythm marks an audio object; an offset hinge line can mark a folding object. Neither is a brand template. Prefer a well-set name to an arbitrary icon. Maintain an existing approved mark.

Keep a distinctive title if it gives the experience a point of view, not because a template has a headline slot. Give each fact a primary home: a specification in Specs, a changing value by its control, a part name by its part, and an action at the point of use. A nearby label and a necessary screen-reader description may coexist; the problem is redundant visible display, not accessibility. Do not pair a heading with a subheading that paraphrases it or place a slogan between the visitor and the useful action.

Set typography by role: one distinctive display voice with deliberate line breaks, then a quiet, legible UI voice with stable numbers. Choose a pairing that suits the subject, not the same serif/sans split on every project. Use compact tracking for large type only where strokes still have breathing room; do not squeeze labels or use faint gray to make a busy page look refined. Prefer reliable local stacks or licensed embedded fonts if the user supplied them and the output must work offline. Check the first line, control labels and title swaps at 320 px and desktop, including the widest visible title.

Keep an existing identity unchanged unless a rebrand is requested. For a fictional brand, a well-set name is enough; add a small original mark only when it has a connection to the subject. Draw the mark as a reusable inline SVG whose silhouette still reads beside the wordmark at 20–24 px. Use a consistent SVG icon family for controls, arrows, expand, close and directions. Do not use Unicode glyphs as visual controls or decorative marks: iOS may render them as colored emoji. Use `aria-hidden="true"` on the artwork, and visible text or an accessible name on the control. Use currentColor and consistent strokes; don't put arbitrary borders around the mark or icons.

## Render a finished subject in an ordinary chat

Use this route when the output needs to open as a single HTML file, no external renderer is available, or image generation wasn't requested. Renderer choice is a craft decision. When a fixed-view product has a few moving pieces, prefer one original SVG scene with groups for the pieces over a custom software rasterizer or runtime 3D engine. Choose canvas or 3D when the task genuinely needs free camera movement, geometry that must be inspected from arbitrary directions, or a justified performance tradeoff. A specialized renderer isn't proof of better imagery.

**Build a still before building motion.** In one viewBox, put matching faces on the same projection, with a shared attachment line or datum to check alignment. Draw the back, thickness and facing surface as connected planes, not as three flat cards. Use one light direction across the frame: a broad light plane, a narrow rim or bevel and a soft contact shadow beneath the fixed part. Clip texture to the material's inner surface so its noise does not spoil the silhouette. At narrow sizes, lower pattern frequency or simplify it before reducing the whole object. Compare the first frame at actual size and improve the loudest visual defect before adding a second effect.

**Center the solid object, not its container.** In the assembled opening, measure the union of the visible drawn parts, excluding transparent sprite margins, shadows, captions and hit regions. In SVG, measure the shape groups after projection; for image layers, use recorded non-transparent bounds or checked framing offsets. Align that optical center to the figure column on desktop and to the content center on narrow single-column layouts. Allow a deliberate offset only when a nearby label or composition justifies it. Verify front, intermediate and exploded bounds independently at 320/390 px so the whole object stays visible. Reflow a narrow assembly along its long axis without tilting or changing the geometry of each part.

**Start near the face.** When the front of a product teaches the interaction, use a low, mildly angled three-quarter view: the front is dominant; a small top and side show depth. Keep the same projection and mount geometry for every separated piece. Do not achieve a “more cinematic” view by flattening the front with non-uniform scaling or a high camera that makes the object hard to recognize. If the stage is tight, recenter the projected group, scale it uniformly, or stage a different mobile arrangement; do not squeeze the product vertically. Optional sprites: generate or render every part against a common camera, scale, light and registration frame; embed only assets you may use. Treat their quality as separate from the quality of the page animation.

**Prove the proportion before adding depth.** With motion off, compare the bare front-face width-to-height ratio with the reference or the intended product dimensions. Then inspect the projected outline at phone size. Uniform scaling can still preserve an incorrectly wide drawing: correct the source geometry or camera, not the CSS, when the housing looks flattened. Keep matching pieces on the same mounting plane; do not make a wide object square unless its intended form calls for it.

**Separate materials at a glance.** Give the hero surface, the housing and any inner mechanics distinct roles. Establish separation by lightness, texture scale, or sheen before reaching for more hues. A single accent can identify a part, but is not required. Keep one coherent light direction and enough edge contrast to read the joins. For a product study, the opening still should read as a credible, finished object at narrow phone size without labels, motion or decoration. If the materials merge, adjust one surface or its lighting and compare the still again before animating.

**Make the seams and mounting surfaces agree.** Draw the assembled silhouette first, then give the parts separate groups that fit it. Match mating outlines, fastener placement and thickness along the shared attachment axis. Recess hidden layers in the assembled pose instead of exposing three equally spaced rims. Keep a small facing bevel and a visible junction; use a grounded contact shadow rather than a glow around the perimeter. At the independently inspected part, put emphasis on the piece that matters (e.g. cone and surround), not the largest enclosing rectangle. Check a subdued finish as well as a vivid one: if the object loses its form without the accent, fix light, edge contrast, or texture hierarchy.

A small original SVG material pattern; adapt the coordinates to the commissioned object, do not reuse this generic rectangle as product art:
```svg
<defs>
  <linearGradient id="faceLight" x1="0" x2="1" y1="0" y2="1">
    <stop stop-color="#b8aa8a"/><stop offset="1" stop-color="#5b5347"/>
  </linearGradient>
  <pattern id="perforation" width="6" height="6" patternUnits="userSpaceOnUse">
    <circle cx="3" cy="3" r="1.15" fill="#161713" opacity=".66"/>
  </pattern>
</defs>
<g id="module">
  <path d="M94 74 108 66 108 112 94 120Z" fill="#4b463b"/>
  <path d="M20 74 34 66H108L94 74Z" fill="#d0c4aa"/>
  <rect x="20" y="74" width="74" height="46" rx="3" fill="url(#faceLight)"/>
  <rect x="25" y="79" width="64" height="36" rx="2" fill="url(#perforation)"/>
</g>
```
This is a material coupon, not a template: choose a silhouette, texture and light justified by the brief. For an exploded product, translate otherwise unchanged groups along their shared projected rail. Freeze the stationary part, shadow origin and camera as long as doing so still keeps the comparison legible. Reframe the phone through composition, not by squeezing the SVG. Make the surfaces and labels strong enough to hold up without animation.

## Add choice where the product can show the difference

If the brief includes finish choices, or a fictional product can benefit without crowding its primary task, offer a small curated set of believable finishes. Treat pixels, materials and casting as the product, not the page theme: change the relevant surfaces and highlights, not the entire site. Use a named “Finish” selector with visible selection, accessible names and adequate touch targets. Avoid adding color choices to unrelated sites or products that do not support them. A finish is separate state: switching it cannot change pose, camera, scroll progress or the part under inspection; returning from detail must keep it. Verify a non-default option while the object is open and while the tour resumes.

## Let the subject inherit space

For a scene that opens from a compact overview into a full comparison, plan three frames: **overview → expanding comparison → settled comparison**. In the overview, group name, one useful line if needed, and any finish selector near the subject. Keep part navigation or the primary action in a stable place. When the subject opens, let nonessential overview controls leave in an early local phase and animate the subject into that freed region through a partially overlapping phase. The two should feel like one handoff, not an empty pause, an overlap, or a sudden layout reflow. Reversing the same scroll progress must restore the same composition and current finish. Never recolor the page, reset camera progress, or move focus just because a finish changed.

Use one stable outer stage and interpolate its internal framing, not normal-flow height. On narrow screens check that art clears the controls *while moving*, not just at endpoints. Where the secondary controls leave, make them inert when out of use; never hide a focused control under the user. Defer its removal until focus leaves, or return focus to the explicit trigger when the user intentionally closes that view. Keep finish access discoverable if comparison depends on it; hiding choices is optional, not a general design pattern. Direct inspection and reduced motion are in-place paths with the selected finish preserved, not a forced tour.

Implementation sketch for a scroll handoff: compute separate local weights from the same normalized progress (`departure = phase(p,.08,.26)`, `expansion = phase(p,.16,.54)`). Use departure for the compact group's opacity/offset; interpolate the camera target or SVG scene bounds using expansion. Reserve safe swept bounds for both the art and the retreating controls. The values are examples: adjust them after seeing the midpoint, and leave the actual scrolling and navigation native.

## Make motion change something that matters

Default to the smallest interaction that reveals **what moves, what stays fixed, and what the person learns**. Use a one-shot entrance only for hierarchy. For an explicit request for a scroll-driven product, physical sequence or reversible story, use an actual continuous scene; opacity changes on stacked pictures, unrelated section reveals, or smooth scrolling alone don't count. Favor one fully working scene over several cosmetic ones. Avoid scroll capture, staged empty gaps, and motion that makes the useful controls hard to reach.

**Choreograph before coding.** Give the eye a stable landmark: a chassis, hinge, horizon, alignment line, or other part of the scene that remains fixed. Keep visual light and projection coherent across states. Build at least one intermediate state that deliberately teaches something an endpoint cannot: expose a mounting surface before moving its mating part, or leave the same facade visible while the shadow crosses it. Separate parts in meaningful local phases; don't globally ease scroll or interpolate between unrelated pictures. In the final comparison all necessary pieces must remain visible and readable together. Use spacing, a small annotation or an accent to distinguish a part. Reserve heavy dimming or a tighter crop for an explicit inspection view, not the default comparison.

**Label the comparison on the object.** In the separated comparison, put short part names beside the parts they identify, not only in a distant control row. Anchor to projected object coordinates or known sprite landmarks, outside the silhouette. Delay label entry until the part clears its neighbor; group labels by column or along the long axis on mobile to avoid collisions. Use a short leader if identity could be ambiguous. Provide the same information in semantic text and keep diagram labels out of the tab order unless they really open an inspector. Reserve room for labels in the camera framing. Never make the text tiny just to fit: shorten the label, move it or pair the full-size diagram with readable numbered callouts.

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

For a single interaction or product study, the opening and the working scene may be the whole site. Put a part's one useful explanation next to its control or inside its inspection state. A section below the scene earns its place only if it answers a new question the brief requires and cannot be answered more clearly in the current view. Do not append generic specs, a feature grid, a duplicate construction guide, a manifesto or calls to action just to make the page feel complete. Treat production directions as instructions, not page copy. “Use fictional details” is not a request for a fictional-studio footer; “deliver a single HTML file” is not a tagline. Omit the footer if it has no job. Keep disclosures that prevent a real misunderstanding, such as a sample checkout that places no order; put them beside the relevant action. Give a sticky scene a natural exit without adding empty scroll distance, fabricated material or a verbose section to prop it up.

## Put the scene on a score

**Stage in depth when depth is the point.** Use real axis rotation (reveals side, back or top through changing perspective) rather than simply banking a 2D asset in screen space. Keep an object's thickness, surfaces and attachment landmarks consistent. For continuous viewpoint changes use original geometry, a suitable licensed model, or a small procedural renderer; for a fixed axis or camera, use properly registered authored frames or a lightweight layered scene. An isolated poster cannot reveal a surface it doesn't contain. If a high-quality video or image sequence is available, scrub it deterministically rather than autoplaying it on scroll. If not, build a smaller, coherent geometry-led shot and keep it functional. Do not require paid media, external assets or the user's prior examples.

**Design the interaction as a shot, too.** For a beverage campaign, try a near-front can as the opener, a turn that exposes the lid, a pull tab that pivots on its rivet, then an opening that releases a ribbon of liquid. Start the ribbon at the opening. Wrap it behind the object and back in front, with occlusion, a thinning trail and droplets that detach rather than orbiting forever. Let taste choices launch a brief new beat in place: anticipation → liquid crosses and wraps the object → change the relevant label art and lighting near the overlap → settle to a stable product. A hue shift alone is not a scene. Keep mixed-up labels, unreadable type, full-screen flashing and cuts out of the result. This is an example for a drink brief, not a default for all websites. A folding product might instead reveal a joint; a lighting studio might use a moving beam and shadow tied to one pivot.

**Give the backdrop motion with its own depth and timing.** Design a far plane, a middle layer, and a restrained foreground cue when the shot needs it. The far plane drifts slowly as the camera moves, the middle layer responds to the swing or burst, and an occasional near streak gives acceleration. Use one vanishing point and light direction; vary speed, amplitude and decay rather than making the whole background zoom, hue-shift, or run an unrelated loop. On a drink campaign, distant terrain can drift, road streaks can accelerate briefly during the turn, and the newly selected flavor can light the scene as its liquid passes. At rest, settle to a stable readable frame. Keep the upper and lower UI calm, test against poor contrast in the brightest moving pose, and don't make reduced motion simply a slower version of the same moving background.

**Make the product's pose, effect, and interface agree.** Use one pure score for reversible scroll geometry and a separate short state animation for direct selections. Compose the two in one renderer instead of letting CSS and JavaScript fight over a transform. Selection semantics and the flavor name change promptly; sampled visual properties retarget from the current drawn frame on rapid taps. Maintain the current scroll position and keep the chooser reachable through all poses. On a short phone, measure the swept silhouette and move the scene, not each control; avoid clipping at the peak. Reduced motion gets immediate final states and direct inspection, with no orbit, simulated inertia, or scroll jump.

The following score is illustrative; implement actual geometry and depth ordering rather than treating the numbers as a finished effect. Its independent channels let scroll reversal retrace poses and selection transitions retarget from the current state:

```js
const unit = x => Math.max(0, Math.min(1, x));
const mix = (a,b,t) => a+(b-a)*t;
function phase(p,a,b) {
  const t=unit((p-a)/(b-a));
  return t*t*(3-2*t);
}
// Scroll alone sets the deterministic reveal pose.
function revealAt(progress, reduced=false) {
  const p=unit(progress);
  if (reduced) return {yaw:0,tab:p>=.5?1:0,rise:0,caption:p>=.5?1:0};
  return {
    yaw: 1.8*phase(p,.02,.58)-.85*phase(p,.70,1),
    tab: phase(p,.37,.66),
    rise: phase(p,.16,.73)-.28*phase(p,.76,1),
    caption: phase(p,.74,.94)
  };
}
// 'from' is sampled from the last rendered frame, not the preceding destination.
function switchAt(from,to,progress,reduced=false) {
  const p=reduced?1:unit(progress);
  const release=phase(p,.13,.54), settle=phase(p,.58,1);
  return {
    colors: from.colors.map((v,i)=>mix(v,to.colors[i],phase(p,.24,.79))),
    yaw: from.yaw*(1-phase(p,0,.21))+1.2*(phase(p,.11,.63)-phase(p,.63,1)),
    trail: mix(from.trail,1,release)*(1-settle),
    sweep: from.sweep+Math.PI*2.65*phase(p,.08,.83)
  };
}
```

When painting, project a common position for the opening and the effect, split rear/front passes by depth, and use a single requestAnimationFrame loop only while input or settling makes it necessary. Clip dynamic blur to the moving surfaces; avoid repeated full-screen filters on phones. Encode or compress original imagery for its actual display size, reuse assets rather than embedding the same full-resolution image for every state, and check byte weight in the final deliverable. An offline demo must not depend on streamed media. Test a cold load and the busiest pose at the target widths, then rapid selections, reversal, and reduced motion. Report what was actually tested; an attractive poster is not evidence of interaction.

Use this pass when the brief asks for expressive motion, continuous scroll or a visual explanation. Don't add motion to unrelated UI.

- **Establish:** the opening is already a complete, attractive frame. Reveal the subject, what the visitor can do, and a visual anchor. No blocking intro or motion before a useful frame.
- **Reveal:** the first gesture makes one meaningful change. Stagger movement by cause, not by card order. Give the eye one lead and one subordinate response: a joint separates, then its shadow shifts; the sun moves, then the same doorway comes into shade. A subordinate effect must follow the physical event or the information, not demand attention on its own.
- **Resolve:** make the result easy to read and hold it long enough to compare. Reveal labels beside the thing they describe when they can fit without collisions. Do not use repeated blurs, generic staggered reveals, or hard cuts to compensate for weak choreography. No added scroll runway just to hold an already finished view.
- **Return:** reversing should retrace the same positions and illumination, not trigger a different entrance. Pause for an explicitly selected detail, then restore the pose, scroll position and relevant control focus. Offer an obvious return along with keyboard support; don't make Escape the only way back.

**Compose the phone scene, don't scale down the desktop.** If a wide separation becomes a row of tiny parts, re-stage it along the long edge of the phone or use a sequence with an optional readable whole-view. Keep the same attachment order, anchor and relationships; re-position labels with the objects and reserve room for controls. On a tall phone, keep the continuous tour when the scene and controls fit. On reduced motion, provide labeled states in place, without scroll jumps.

**Drive related cues from one clock.** Use linear normalized progress as the input; ease local phases, not the whole scroll. Keep one stable reference. Pick real start/end ranges for the main physical change, its secondary response and the caption. A score describes progression, not a mandate to fade or move a specific element. Example implementation:
```js
const unit = n => Math.max(0, Math.min(1, n));
function phase(p, start, end) {
  const t = unit((p - start) / (end - start));
  return t * t * (3 - 2 * t);
}
function scoreAt(p) {
  p = unit(p);
  return {
    primary: phase(p, 0, 0.52),
    secondary: phase(p, 0.43, 0.88),
    labels: phase(p, 0.68, 0.94)
  };
}
```
Call the same score for forward scroll, backward scroll and direct stops. Map it to actual transforms or light; label visibility may be eased, but don't hide primary parts or meaningful measurements in a comparison. For video, scrub only when the source and browser actually render the desired frames; use a stable poster or equivalent interactive diagram while decoding or offline. Prefer transforms, SVG geometry or pre-rendered transparent layers over heavyweight per-frame filters unless profiling and the brief justify the cost.

## Let type carry the edit between scenes

Make three layers behave differently: the object does the physical work; a single heading changes with the meaningful state; a local light, shadow or background change leads the eye toward the next section. Keep text, backgrounds and the object coordinated under the same local progress. On a chart or operational interface the same principle may mean a terse changing label and no atmospheric effect.

Give each change in the heading a short, purposeful beat: start the physical move, then move the text a fraction of its line height and pass it to the next label once the new state is readable. For a scroll-driven transition, use two visual title layers occupying the same grid cell and stable measured height; one leaves while the next enters. Mark the visual duplicates aria-hidden and keep one real heading or label in the accessibility tree. Update it only when the semantic state changes, and announce explicit controls rather than every scroll frame. Use ordinary semantic text if a duplicate adds no value. Do not split readable text into individual letters or animate instructions, input labels and navigation out of reach.

Example for two titles after mapping the local change window to a unit interval. Both values reverse exactly when scroll reverses:
```js
function titleBeat(u, reduced = false) {
  u = Math.min(1, Math.max(0, u));
  if (reduced) u = u < .5 ? 0 : 1;
  const t = u*u*(3-2*u);
  return {
    out: { opacity: 1-t, y: reduced ? 0 : -12*t },
    in: { opacity: t, y: reduced ? 0 : 12*(1-t) },
    active: t < .5 ? 0 : 1
  };
}
```
**Synchronize text with movement, then let the blur settle.** Keep both visual titles in one measured footprint. Use a short overlap, with the first title moving out in the direction of the scene and the next arriving before it is gone. A repeated abrupt reset in opacity, blur or position is a failure even if the geometry interpolates. Use an animation-frame loop to draw the shared pose; update layout measurements on resize, not on every frame. Keep text and scene responsive to the scroll; don't add drift that makes reversal inaccurate. For a direct choice, retarget the current drawn transform and opacity instead of jumping to a preset start frame. Keep semantic text immediate and separate from visual duplicates.

For expressive titles only, use a small, bounded blur in the moving overlap. Use the magnitude of observed scroll speed, let it fall smoothly when input stops, and clear the filter at rest and at both endpoints. Do not wait then remove a visible blur in a single frame. Don't blur interactive labels, body copy or the product. Example: update `energy` with real movement and use an animation frame only while it settles. Time-based title swaps can use their own eased progress instead of reading scroll speed.

```js
function titleBlur(weight, energy, reduced) {
  if (reduced) return 0;
  const w = Math.max(0, Math.min(1, weight));
  return 2.5 * Math.max(0, Math.min(1, energy)) * 4*w*(1-w);
}
function settleEnergy(energy, elapsedMs, reduced) {
  if (reduced) return 0;
  const next = energy * Math.exp(-Math.max(0,elapsedMs) / 48);
  return next < .015 ? 0 : next;
}
```

Apply these numbers as opacity and translateY(px), not as independent CSS transitions on scrubbing elements. Do not leave a pointer target inside moving text. For the page handoff, keep one visual cue continuous, such as a background tone or baseline; stagger the receiving section's short title and one detail as they enter the viewport. Clamp the progress to that section and leave normal scroll intact. Do not invent another section to show this effect. In reduced motion, skip the shifts and reveal the destination immediately; with JS unavailable the content should still be visible. Verify at the midpoint, during fast reversal and immediately after jumping between direct states. If the words, comparison or controls get harder to read, shorten or remove the effect.

## Give controls their own motion pass

If the interface has tabs, disclosures, selectable capsules, or an overlay, choreograph those state changes as carefully as the scroll scene. Use a short feedback beat for a press, a shared movement for changing selection, and a longer beat for an expanding surface. Avoid applying one generic entrance to every component. Never use `transition: all`, animate focus outlines, or pause a working control until an animation ends.

- **Tabs and views.** Keep navigation anchored. Move the shared selection indicator as the new panel enters; subtly fade or move the outgoing view away from the direction of travel. Keep the panel's footprint steady if possible. A visual outgoing copy must be inert, hidden from assistive tech, and removed after the transition. Real selection and access update immediately; no duplicate focus targets, stale asynchronous callbacks or artificial loading state. For true tabs use the tablist, tab, tabpanel relationship and arrow keys; use ordinary buttons when the action isn't a tab. Rapid A → B → A must land in the correct state without leaving a ghost. Prefer a brief reveal over a full-screen slide on a dense interface.
- **Capsules and segmented controls.** Keep text and hit targets still. Move one shared highlight in position and size from its current rendered state, not a fade-only swap between independently colored buttons. If decorative motion is disabled, show the final highlight immediately. Test a rapid reversal and verify a visibly intermediate position; correct selected semantics alone are not a pass.

For horizontal controls, this is a minimal CSS-transition recipe. Give the track `position: relative`, the marker `position: absolute; left: 0; top: 0; bottom: 0; pointer-events: none`, and put it behind the labels. Use no border on the track in this example; otherwise subtract its left border width. Only enable transitions after the first positioning; turn them off in reduced motion. Let CSS retarget a running transition instead of cancelling it and resetting styles.

```css
.track[data-ready] .marker {
  transition: transform 210ms cubic-bezier(.2,.75,.25,1),
              width 210ms cubic-bezier(.2,.75,.25,1);
}
@media (prefers-reduced-motion: reduce) {
  .track[data-ready] .marker { transition: none; }
}
```

```js
function installMarker(track, marker, buttons) {
  let active = buttons.find(b => b.getAttribute("aria-pressed") === "true") || buttons[0];
  function place() {
    const base = track.getBoundingClientRect(), target = active.getBoundingClientRect();
    marker.style.width = target.width + "px";
    marker.style.transform = `translateX(${target.left - base.left}px)`;
  }
  place();
  track.getBoundingClientRect(); // commit the initial geometry without motion
  track.dataset.ready = "";
  const observer = new ResizeObserver(place);
  observer.observe(track);
  buttons.forEach(button => observer.observe(button));
  return button => {
    if (!buttons.includes(button)) return;
    active = button;
    buttons.forEach(b => b.setAttribute("aria-pressed", String(b === button)));
    place();
  };
}
```

Use this pattern only with pressed buttons; true tabs use `aria-selected` and the tab keyboard model. If scroll and click each drive a highlight, choose one source per interaction. Do not apply per-button selection backgrounds behind a shared marker.
- **Cards and disclosures.** Open from the trigger or edge that explains where the content came from. Expand the real layout from zero to the content height instead of scaling the text; add a light fade/translation to the inner content if useful. With a CSS grid disclosure use `0fr → 1fr`, an inner wrapper with `min-height: 0; overflow: hidden`, and set the closed content inert so it cannot be tabbed into. Reversal should continue from the current height, not jump or wait. An overlay should appear above a stable page, not shift the page beneath it. A dialog uses native modal behavior or equivalent tested focus handling; on close return focus to the triggering control. Close promptly on Escape.
- **Close icon.** Give it a 44 px or larger touch area and a descriptive accessible name. The SVG X has no permanent ring, filled chip or border. In a read-only dialog, put initial focus on its visible title (`tabindex="-1" autofocus`); don't autofocus or forcibly focus the X. When a keyboard user tabs to it, show a clear cue, for example a contrasting underline, not a circle. Scope that cue so an inherited global button outline doesn't draw another ring. Capture the opener from the activation handler, keep the native dialog and focus trap during exit, then restore focus to that real opener without scrolling. Never remove focus indicators globally. Test tap and keyboard separately; Chromium touch emulation is not iPhone Safari.

**Remove decorative perimeter chrome before adding effects.** If a border only announces that something is a box, try separation by spacing, alignment, tone or typography. Avoid a border on the parent surface plus another on each child, blanket input-like outlines on unrelated elements, and default rectangular rings on tiny utility icons at rest. Keep borders that communicate an editable field, a genuine divider, selection, or visible keyboard focus. Test the page in its resting state: hierarchy should remain clear without outlining every surface. Do not compensate with a large shadow around everything.

Working timing defaults, not mandated values: 90–130 ms for feedback, 180–240 ms for selection and panel changes, and 240–320 ms for expanding content, with one decelerating curve. When users request reduced motion, change states instantly, including any height expansion, and cancel current decorative animations if the preference changes. What remains without motion must still be complete and responsive.

### Native detail dialog recipe

Use only when the brief needs a read-only overlay. Give the native `dialog` an accessible name via `aria-labelledby`, set its visible heading to `tabindex="-1" autofocus data-dialog-heading`, wrap the animated content in `data-dialog-surface`, and use a real `type="button"` with `data-dialog-close`, an accessible name and an inline SVG. Base styles for the surface must be its fully visible state. If there is no suitable animation API, or reduced motion is active, open and close directly. A form can instead focus its first relevant input.

```css
dialog [data-dialog-close] {
  position: relative; width: 44px; height: 44px;
  border: 0; background: transparent; box-shadow: none;
}
dialog [data-dialog-close]:focus-visible { outline: none; }
dialog [data-dialog-close]:focus-visible::after {
  content: ""; position: absolute; inset: auto 10px 5px;
  border-bottom: 2px solid currentColor; pointer-events: none;
}
```

```js
function wireDetails(dialog, trigger) {
  const heading = dialog.querySelector("[data-dialog-heading]");
  const surface = dialog.querySelector("[data-dialog-surface]");
  const close = dialog.querySelector("[data-dialog-close]");
  const reduce = matchMedia("(prefers-reduced-motion: reduce)");
  let active = null, opener = null, closing = false;
  function stop() {
    const previous = active;
    active = null;
    previous?.cancel();
  }
  function sample() {
    const css = getComputedStyle(surface);
    return { opacity: css.opacity, transform: css.transform };
  }
  function finishClose() {
    closing = false;
    stop();
    if (dialog.open) dialog.close();
    if (opener?.isConnected) opener.focus({ preventScroll: true });
    opener = null;
  }
  function move(from, to, done) {
    stop();
    if (reduce.matches || !surface.animate) { done(); return; }
    const now = surface.animate([from, to], {
      duration: 220, easing: "cubic-bezier(.2,.75,.25,1)", fill: "both"
    });
    active = now;
    now.finished.then(() => {
      if (active !== now) return;
      stop();
      done();
    }, () => {}); // A newer action canceled this transition.
  }
  const shown = { opacity: 1, transform: "none" };
  const hidden = { opacity: 0, transform: "translateY(10px) scale(.985)" };
  function openFrom(source) {
    const wasOpen = dialog.open;
    const from = wasOpen ? sample() : hidden;
    if (!wasOpen) {
      opener = source; // event.currentTarget, not document.activeElement after a tap
      dialog.showModal();
      heading.focus({ preventScroll: true });
    }
    closing = false;
    move(from, shown, () => {});
  }
  function requestClose() {
    if (!dialog.open || closing) return;
    closing = true;
    move(sample(), hidden, finishClose);
  }
  trigger.addEventListener("click", e => openFrom(e.currentTarget));
  close.addEventListener("click", requestClose);
  dialog.addEventListener("cancel", e => {
    e.preventDefault();
    requestClose();
  });
  reduce.addEventListener("change", () => {
    if (!reduce.matches) return;
    if (closing) finishClose(); else stop();
  });
  return { openFrom, requestClose };
}
```

Bind once with `wireDetails(dialog, specsButton)`. For more than one opener bind the additional triggers to `openFrom(event.currentTarget)`; do not reinstall listeners. If filtering can remove the opener during close, supply a logical fallback focus target. Keep animations and real layout changes separate: a panel fade is not a substitute for revealing the right information.

### Connect the whole page, not just its widgets

**Verify motion state by state, including the reverse.** For controls actually present, walk A → B → A; open, partly close and reopen an accordion; open a selector, choose and close; and open then dismiss a detail with both X and Escape. Verify one intermediate rendered frame for each real entrance and exit in ordinary motion. The absence of an overlay on close is functional, not evidence of an exit transition. Keep the native dialog and animated surface present until the exit finishes, unless a tested discrete transition preserves the frame; use the same close pathway for X and Escape. On rapid retarget, start from the current drawn state and cancel stale completion callbacks. Keep the existing keyboard focus behavior, chosen state and return path. Reduced motion can skip animation; never make content or controls disappear. Use inline SVG for icon-only affordances, even arrows or crosses that happen to look monochrome in your desktop browser; verify the rendered appearance on iOS if available.

For a substantial expressive site, inventory the transitions present in the brief: page entry, hero to later section, changing a view, expanding details, opening an overlay, closing it and returning. Assign each important handoff one visible continuation: the same image or subject stays anchored, the selection marker moves, or a surface or background tone continues across the seam. Use a quiet entry for the title and next surface rather than hiding the entire page until a load animation finishes. For full page or client-side route changes, do not leave people staring at a frozen or empty screen; let the outgoing and incoming states overlap briefly when supported and keep navigation native if the browser cannot animate it. Preserve URL, history and focus as needed. For local tab changes or two sections of one page, prefer a synchronized CSS or JavaScript handoff, not navigation workarounds.

For every implemented handoff, define which element stays stable, which element moves, how the next state takes over and what rapid reversal does. No abrupt cut between major states in ordinary-motion mode when the states can overlap safely. No flashing, empty midpoint, jump in content height, or duplicated controls. Use a simpler crossfade when genuine shared geometry is not available. Instant changes remain correct for reduced motion, unsupported environments and cases where leaving obsolete content visible would mislead. Cover all meaningful state changes that actually exist; do not decorate every line of text or make up sections so the site appears animated. Play through one complete visitor journey, including returning and closing, rather than testing an isolated hero effect.

A steady-height disclosure can use this CSS shape. Toggle `data-open`, the trigger's `aria-expanded` and the inner wrapper's `inert` together; return any inner focus to the trigger before making it inert.
```css
.disclosure { display: grid; grid-template-rows: 0fr; transition: grid-template-rows 260ms cubic-bezier(.2,.75,.25,1); }
.disclosure[data-open="true"] { grid-template-rows: 1fr; }
.disclosure > div { min-height: 0; overflow: hidden; }
@media (prefers-reduced-motion: reduce) { .disclosure { transition: none; } }
```

In a browser, try the shortest phone viewport, rapid repeated taps across tabs, opening then closing a partly expanded card, keyboard focus after close, and the same tasks with reduced motion. Record a pass only if the visual transition is observable in ordinary mode and the state, sizing, and keyboard behavior remain correct. Do not add tabs or dialogs merely to demonstrate these rules.

## Check the short-phone frame and the final beat

Before delivery, measure the assembled subject's visible horizontal bounds against the intended column on a short phone. Verify the browser can actually reach the nominal end of a pinned track: compare that last coordinate with the maximum document scroll, coordinate sticky inset and available runway, and check the visible progress reaches completion without adding a meaningless text section. At the final position, keep part labels clear of the objects and the last control within a comfortable margin. If a browser on the target device is unavailable, use portable SVG icons and say the actual device was not checked.

## Review the output, then repair it

**Check transfer without attachments.** Compare the same brief and model with only this Markdown across unlike jobs. In a product study, check art and response together; in an archive, check whether the collection does the explaining and filtering restores position; in an architectural comparison, check fixed landmarks, useful details and the last choice after rapid switches. A visually clean screenshot alone is not a pass. Compare a reachable action and at least one actual state change. No visual reference or external dependency is a required input.

When a browser is available, open the real entry point. Inspect actual frames at desktop, 390 px and 320 px; inspect the shortest target height as well. Use the main path with keyboard and direct controls; verify no horizontal overflow, missing assets, clipped focus, or label overlap. Inspect the opening without the brand color: does the layout still make the subject and main action obvious?

For scroll scenes, record the start, a useful intermediate frame, end and the same intermediate point on reversal. Check that the landmark stays stable and that neither the framing nor the highlight hides something needed to compare. At the shortest test viewport, verify the primary controls fit as designed; then check the same task after enabling reduced motion and that choosing an item does not change scroll position. Try fast reversal, exit or skip the tour, and test offline when required. For other interfaces, verify one non-default choice, an edit and a return without lost state.

For authored motion, verify separate things rather than one “feels smooth” check: stop mid-scroll and watch only the title blur settle; reverse from the middle and check the same geometry and control visibility; switch options twice before the capsule settles and check it travels from where it was. Confirm the finish survives direct inspection and return. Check the actual visible copy without giving points for a clean source: remove notes about building, filler claims, and any labels that merely restate the neighboring text.

Before delivery, look at **the worst frame**, not the prettiest: the busiest phone crop, the pose with the most overlap, and the action immediately after closing detail. For an expressive scene, inspect the opening, a working midpoint, the end and the same midpoint in reverse. Mark a pass only if the subject is readable, the action is available and the transition teaches something specific. When something fails, fix in this order: access or state loss; clarity of the subject; continuity of motion; cosmetic polish. Re-render and retest the failing width and one adjacent width. If polish is the remaining weakness, make a focused second pass on one distinction you can see, such as a legible silhouette, better light, or less competing chrome. Stop when the checks pass, or report the remaining compromise. Remove any final section that merely restates the interaction, but verify the scene still reaches its end and releases cleanly.

Do one concrete repair from evidence before calling the page done when a defect is visible: e.g., remove a duplicate caption that pushes a control below the fold, preserve contrast at the end of a comparison, or correct a jump on return. Repeat the affected check. Do not invent a failure to satisfy this step. Without a browser, review the state transitions, CSS and geometry and name the missing evidence.

**Edit what the visitor actually sees, including hidden-until-used states.** Walk the opening, a non-default selection, the resulting view, one representative detail panel, and return. Check an empty or error state if the interface has one. For each visible block ask: **What would the visitor no longer know or be able to do without it?** Mark it keep, move to point of use, or delete with its spacing. Do not turn the audit into a report unless requested; apply it to the output. Examples:
- A lamp title followed by “Tilt the shade to guide the light across the open book” can go when the labeled angle control and reacting beam already explain the action. Keep the slider's angle and a short reading of where the light lands if they help compare without animation.
- Remove “One compact apartment, three ways to inhabit it” above clearly labeled Work, Dinner and Overnight choices. Keep “A desk by the window” or the fact that the entry stays clear if it helps interpret the new plan.
- Keep a strong editorial premise such as “After closing,” but don't repeat the list of locations above the same list of filters. A count should describe a meaningful result, not be a stock eyebrow. Keep original field notes because reading them is the task.
- Don't put generation, delivery or fictional-data boilerplate inside Specs, a photo viewer or the footer. Keep required attribution and factual disclosures users need, including simulated actions, meaningful data provenance, or dimensions that are not suitable for real use. Place them beside the point of reliance, not in a generic closing paragraph.

## Original reference implementations

### Frame control and offline composition

The browser module can drive a real-time scene or a plate sequence. Keep native controls and announcements outside the renderer. Expose direct inspection independently of scroll; reduced motion may use a visible discrete pose control rather than an animated scrub. Use `score().liquid` as the strip phase and `impulse` for world light and foreground response, not for moving the entire document. Fit projected points from the actual pose. In production predecode nearby plates and evict distant ones after measuring memory; do not retain a long sequence at full resolution.

```js
// Original: renderer-agnostic framing and reversible frame selection.
export const unit = x => Math.min(1, Math.max(0, x));
export const ease = (a,b,x) => {const u=unit((x-a)/(b-a));return u*u*(3-2*u)};
export function score(progress) {
  const p=unit(progress);
  return {
    turn: 2*Math.PI*ease(.06,.54,p),
    lid: .92*(ease(.32,.51,p)-.82*ease(.61,.92,p)),
    liquid: ease(.49,.90,p),
    impulse: ease(.49,.59,p)-ease(.62,.87,p)
  };
}
// A track moves in document flow; convert its visible displacement to a stable score.
export function progress(track, stage) {
  return unit(-track.getBoundingClientRect().top /
    Math.max(1,track.clientHeight-stage.clientHeight));
}
// Bounding box from projected, visible product vertices, not a DOM stage or transparent PNG.
// If the renderer clips/occludes vertices pass a conservative silhouette sample instead.
export function frameFit(points, safe) {
  if (!points.length || !points.every(p=>p.length===2 && p.every(Number.isFinite)))
    throw new TypeError('Expected finite projected silhouette points');
  if (!['left','top','right','bottom'].every(k=>Number.isFinite(safe[k]))
      || safe.right<=safe.left || safe.bottom<=safe.top) throw new RangeError('Empty safe frame');
  const [xs,ys] = [points.map(p=>p[0]), points.map(p=>p[1])];
  const [x1,x2,y1,y2]=[Math.min(...xs),Math.max(...xs),Math.min(...ys),Math.max(...ys)];
  if (x1===x2 || y1===y2) throw new RangeError('Degenerate silhouette');
  const scale=Math.min(1,(safe.right-safe.left)/(x2-x1),(safe.bottom-safe.top)/(y2-y1));
  return {scale, x:(safe.left+safe.right-scale*(x1+x2))/2,
                 y:(safe.top+safe.bottom-scale*(y1+y2))/2};
}
// For an indexed same-camera plate sequence. Display only decoded frames.
// Keep the last good frame or a poster; async loads cannot commit stale selection.
export function bindPlates({image, poster, framesByChoice, setStatus=()=>{}}) {
  const jobs = new Map();
  let generation=0;
  function decode(src) {
    if (!jobs.has(src)) {
      const pic=new Image();
      pic.src=src;
      jobs.set(src,pic.decode().then(()=>pic).catch(e=>{jobs.delete(src);throw e}));
    }
    return jobs.get(src);
  }
  if (!image.getAttribute('src') && poster) image.src=poster;
  return async function show(choice,p,reduced=false,direct=false) {
    const request=++generation, frames=framesByChoice[choice];
    if (!frames?.length) return false;
    const index=reduced && !direct ? 0 : Math.round(unit(p)*(frames.length-1));
    try {
      const pic=await decode(frames[index]);
      if (request!==generation) return false;
      image.src=pic.src;setStatus('ready');
      return true;
    } catch {
      if (request===generation) setStatus('poster');
      return false;
    }
  };
}
```

### Aperture-bound trajectory for a targeted fluid repair

When a source already has a successful orbit, keep its outer trajectory and replace only the early launch. The helper starts exactly at the aperture, with a tangent along its axis, and blends into the existing orbit with a continuous tangent. It is a geometry aid, not a collision, occlusion, material or fluid solver. Inspect the resulting path against the lid and can: a smooth blend can still enter solid geometry. Sample it in the same coordinates as the product, use the aperture gate when the hole is actually clear, and evaluate thickness and depth separately.

```js
// Optional geometry helper, not a liquid renderer.
// Inputs share a frame: transform mouth, direction, gravity and orbit together.
const add = (a,b) => a.map((v,i)=>v+b[i]);
const mul = (a,k) => a.map(v=>v*k);
const finiteVec = a => Array.isArray(a) && a.length===3 && a.every(Number.isFinite);
const unit = x => Math.max(0, Math.min(1,x));
export function attachedPath({mouth, axis, speed, gravity, orbit, join=[.16,.39]}) {
  if (![mouth,axis,gravity].every(finiteVec) ||
      !Number.isFinite(speed) || speed<=0 || Math.hypot(...axis)<1e-9 ||
      typeof orbit!=='function' || !Array.isArray(join) || join.length!==2 ||
      !join.every(Number.isFinite) || !(0<join[0] && join[0]<join[1] && join[1]<1)) {
    throw new RangeError('Invalid jet frame or join');
  }
  const origin=mouth.slice(), acceleration=gravity.slice();
  const velocity=mul(axis, speed/Math.hypot(...axis));
  return progress=>{
    if (!Number.isFinite(progress)) throw new RangeError('Invalid path progress');
    const u=unit(progress);
    const jet=add(add(origin,mul(velocity,u)),mul(acceleration,.5*u*u));
    if (u<=join[0]) return jet;
    const path=orbit(u);
    if (!finiteVec(path)) throw new TypeError('Orbit returned a non-finite point');
    if (u>=join[1]) return path;
    const x=(u-join[0])/(join[1]-join[0]), w=x*x*(3-2*x);
    return add(mul(jet,1-w),mul(path,w));
  };
}
export function rootVisible({aperture, phase, threshold=.2}) {
  return Number.isFinite(aperture) && Number.isFinite(phase) &&
         aperture>=threshold && phase>0 && phase<1;
}
```

### Procedural ribbon geometry, not a fluid solver

Feed the typed arrays into your mesh renderer, keep the winding and depth test, and shade with the scene lighting. For example, bind the position, normal, UV and index buffers to a BufferGeometry where available. Reuse buffers during animation; the simple reference allocates them for clarity. It is a single sheet, not an enclosed volume; use thickness in the material or a true volume/plate when close-up refraction matters. Render transparent overlap in the tested order.

```js
// Original deterministic sheet generator. Coordinates: Y up, opening and
// orbit in the same object-local space. Feed its mesh to the scene renderer.
const clamp = x => Math.max(0,Math.min(1,x));
const mix = (a,b,t) => a+(b-a)*t;
const cross = (a,b) => [a[1]*b[2]-a[2]*b[1],a[2]*b[0]-a[0]*b[2],a[0]*b[1]-a[1]*b[0]];
const normal = a => {const d=Math.hypot(...a)||1;return a.map(v=>v/d)};
export function liquidStrip({mouth,radius,phase,segments=48}) {
  if (!mouth || mouth.length!==3 || !mouth.every(Number.isFinite)
    || !Number.isFinite(radius) || radius<=0 || !Number.isInteger(segments)
    || segments<4 || segments>1000 || !Number.isFinite(phase)) throw new RangeError('Invalid liquid parameters');
  if (phase<=0 || phase>=1) return null;
  const end=1-Math.pow(1-phase,1.65), start=Math.max(0,(phase-.44)/.56)*.98;
  if (start>=end) return null;
  function center(t) {
    const a=t*8.2, r=radius*(1.34+.61*t);
    const s=clamp(t/.25), w=s*s*(3-2*s);
    const jet=[mouth[0]+t*2.3*radius,mouth[1]+(3.4*t-2.3*t*t)*radius,mouth[2]];
    return [mix(jet[0],r*Math.sin(a),w), mix(jet[1],mouth[1]+(.24-1.9*t)*radius,w),
            mix(jet[2],r*Math.cos(a),w)];
  }
  const vertex=[], normals=[], indices=[], uv=[];
  for(let i=0;i<=segments;i++){
    const v=i/segments, t=mix(start,end,v), c=center(t);
    const lo=center(Math.max(0,t-.001)), hi=center(Math.min(1,t+.001));
    const tangent=normal(hi.map((x,j)=>x-lo[j]));
    const reference=Math.abs(tangent[1])>.94?[1,0,0]:[0,1,0];
    const side=normal(cross(reference,tangent)), n=normal(cross(tangent,side));
    const width=radius*(.036+.25*Math.sin(Math.PI*v)**.8)*(1+.15*Math.sin(39*t));
    for(const sign of [-1,1]){
      vertex.push(...c.map((x,j)=>x+sign*side[j]*width+n[j]*width*.12*Math.sin(22*t)*sign));
      normals.push(...n); uv.push((sign+1)/2,v);
    }
    if(i<segments){const k=2*i;indices.push(k,k+2,k+1,k+1,k+2,k+3)}
  }
  return {position:new Float32Array(vertex),normal:new Float32Array(normals),
          uv:new Float32Array(uv),index:new Uint16Array(indices)};
}
```

### Optional Blender studio fixture

An original hard-surface look-development study. It renders still, opened and return-angle plates for material/framing review, **not** a seamless sequence, fluid simulation, or export recipe. Its carton-free cylinder is a subject-specific fixture, not a universal visual identity. Extract the script as `studio.py`, then run `blender -b --python-exit-code 1 --python studio.py -- ./proof` only when Blender is actually available and the output directory is yours to write. The script resets the empty background session; never run it in an open project with unsaved work. If production needs more fidelity, check available device, use higher samples or a supported denoiser for final frames and review the actual result.

```python
"""Original Blender product still fixture. Run in a fresh background Blender."""
import bpy, math, sys
from pathlib import Path
from mathutils import Vector

out = Path(sys.argv[sys.argv.index('--')+1]).resolve() if '--' in sys.argv else Path.cwd() / 'proof'
out.mkdir(parents=True, exist_ok=True)
bpy.ops.wm.read_factory_settings(use_empty=True)
scene = bpy.context.scene
scene.render.engine = 'CYCLES'
scene.cycles.samples = 32
scene.cycles.use_denoising = False  # Also works on builds without OpenImageDenoise.
scene.render.resolution_x, scene.render.resolution_y, scene.render.resolution_percentage = 480, 600, 100
scene.render.image_settings.file_format = 'PNG'
scene.view_settings.view_transform = 'AgX'
scene.world = bpy.data.worlds.new('Dark studio')
scene.world.use_nodes = True
scene.world.node_tree.nodes.get('Background').inputs[0].default_value = (.06,.07,.09,1)
scene.world.node_tree.nodes.get('Background').inputs[1].default_value = .28

def surface(name, color, metallic=0, rough=.3, coat=0):
    m = bpy.data.materials.new(name)
    m.use_nodes = True
    s = m.node_tree.nodes.get('Principled BSDF')
    for k,v in {'Base Color':(*color,1), 'Metallic':metallic, 'Roughness':rough, 'Coat Weight':coat}.items():
        s.inputs[k].default_value = v
    m.diffuse_color = (*color,1)
    return m

def turn(name, profile, mat, closed=False):
    n = 144
    verts = [(r*math.cos(a*math.tau/n),r*math.sin(a*math.tau/n),z) for r,z in profile for a in range(n)]
    faces = [(j*n+a,j*n+(a+1)%n,((j+1)%len(profile))*n+(a+1)%n,((j+1)%len(profile))*n+a)
             for j in range(len(profile)-(not closed)) for a in range(n)]
    mesh = bpy.data.meshes.new(name)
    mesh.from_pydata(verts,[],faces)
    mesh.update()
    ob = bpy.data.objects.new(name,mesh)
    scene.collection.objects.link(ob)
    ob.data.materials.append(mat)
    for face in mesh.polygons: face.use_smooth = True
    return ob

def cylinder(name, r, depth, pos, mat, bevel=.007):
    bpy.ops.mesh.primitive_cylinder_add(vertices=96, radius=r, depth=depth, location=pos)
    ob=bpy.context.object
    ob.name=name
    ob.data.materials.append(mat)
    md=ob.modifiers.new('Machined edge','BEVEL'); md.width=bevel; md.segments=3
    ob.modifiers.new('Face normals','WEIGHTED_NORMAL')
    return ob

def aim(obj, target):
    obj.rotation_euler=(Vector(target)-obj.location).to_track_quat('-Z','Y').to_euler()

def area(name, pos, target, power, width, height, color):
    data=bpy.data.lights.new(name,'AREA'); data.energy=power;data.shape='RECTANGLE'
    data.size=width;data.size_y=height;data.color=color
    ob=bpy.data.objects.new(name,data);scene.collection.objects.link(ob);ob.location=pos;aim(ob,target)

al=surface('Brushed aluminum',(.67,.73,.77),.99,.26)
p=al.node_tree.nodes.get('Principled BSDF')
for key in ('Anisotropic IOR Level','Anisotropic'):
    if key in p.inputs: p.inputs[key].default_value=.36; break
coat=surface('Printed lacquer',(.04,.15,.21),.30,.29,.32)
ink=surface('Ivory ink',(.92,.91,.79),.04,.4)
dark=surface('Stamped recess',(.045,.056,.065),.7,.28)
ground=surface('Slate',(.036,.044,.055),.1,.37)
turn('Printed shell',[(.36,.04),(.405,.08),(.42,.14),(.42,1.36),(.408,1.43),(.369,1.5)],coat)
turn('Base edge',[(.34,.04),(.365,.029),(.392,.039),(.406,.068),(.402,.090),(.383,.069)],al,True)
turn('Rolled seam',[(.353,1.48),(.372,1.478),(.39,1.49),(.392,1.511),(.38,1.526),(.359,1.528),(.35,1.514)],al,True)
turn('Recessed lid',[(.018,1.482),(.266,1.482),(.303,1.476),(.328,1.49),(.358,1.495)],al)
cylinder('Stamped panel',.105,.011,(0,-.171,1.485),dark).scale.y=.78
pivot=bpy.data.objects.new('Tab pivot',None);scene.collection.objects.link(pivot);pivot.location=(0,-.017,1.5)
ob=turn('Pull-tab oval',[(.047,-.013),(.089,-.014),(.103,-.006),(.103,.006),(.091,.016),(.046,.012)],al,True)
ob.parent=pivot; ob.location.y=.067; ob.scale.y=1.42
cylinder('Rivet',.039,.027,(0,-.017,1.508),al)

# Register individual glyphs to the cylinder instead of laying a flat label over it.
for word, size, z, pitch in [('NORTH',.117,.91,.074),('07',.18,.66,.1),('TONIC',.046,.35,.031)]:
    for j,char in enumerate(word):
        angle=(j-(len(word)-1)/2)*pitch/.42
        font=bpy.data.curves.new('Label glyph','FONT')
        font.body=char;font.align_x='CENTER';font.align_y='CENTER';font.size=size
        ob=bpy.data.objects.new('Ink '+char,font);scene.collection.objects.link(ob)
        ob.location=(.422*math.sin(angle),-.422*math.cos(angle),z)
        ob.rotation_euler=(math.pi/2,0,angle)
        font.materials.append(ink)
bpy.ops.mesh.primitive_plane_add(size=200)
bpy.context.object.data.materials.append(ground)
area('Tall key',(-2.7,-3.4,3.3),(0,0,.77),235,1.1,3.5,(.86,.95,1))
area('Warm edge',(2.4,1.2,2.2),(0,0,.87),170,.55,3,(1,.7,.48))
area('Top reflector',(-.1,0,4.4),(0,0,1.1),120,2.8,1.3,(.83,.92,1))
cam=bpy.data.objects.new('Product camera',bpy.data.cameras.new('Product camera'))
scene.collection.objects.link(cam);scene.camera=cam;cam.data.lens=61
for name, position, target, opening in [
    ('01-rest',(1.66,-4.8,2.2),(0,0,.78),0),
    ('02-open',(1.05,-2.7,3.55),(0,0,1.14),.92),
    ('03-return',(-1.1,-4.5,2.15),(0,0,.81),.16),
]:
    cam.location=position;aim(cam,target);pivot.rotation_euler.x=opening
    scene.render.filepath=str(out/(name+'.png'))
    bpy.ops.render.render(write_still=True)
```

### Optional Blender motion and condensation proof

Take the studio fixture above and **replace its last still-render loop** with this extension. It renders a 24-frame technical preview with a moving camera, anchored water beads and a hinged tab. It does not perform tearing, droplets sliding, a fluid simulation, or generative retouch. For a moving object rather than a moving camera, parent the condensation container to the same product root without losing its local registration. Use the same isolated background invocation and a new output folder. After verifying the frame count, encode with FFmpeg if available:

```sh
ffmpeg -nostdin -framerate 24 -start_number 1 -i proof/frame_%04d.png -c:v libx264 -pix_fmt yuv420p -movflags +faststart proof.mp4
```

```python
# Original sequence extension: append in place of the still fixture's last loop.
# Assumes the fixture's scene, cam, aim, pivot, out and imports are available.
import random
rng=random.Random(2107)
water=surface('Water beads',(.975,.99,1),rough=.075)
bsdf=water.node_tree.nodes.get('Principled BSDF')
bsdf.inputs['Transmission Weight'].default_value=1
bsdf.inputs['IOR'].default_value=1.333
bpy.ops.mesh.primitive_uv_sphere_add(segments=16,ring_count=8,radius=1)
template=bpy.context.object
mesh=template.data
mesh.materials.append(water)
for face in mesh.polygons: face.use_smooth=True
# One stable sample in object-local coordinates, not a new random sample per frame.
wet=bpy.data.objects.new('Surface-local condensation',None)
scene.collection.objects.link(wet)
def bead(name, pos, normal, radius):
    ob=bpy.data.objects.new(name,mesh)
    scene.collection.objects.link(ob)
    ob.parent=wet; ob.location=pos
    ob.rotation_euler=Vector(normal).to_track_quat('Z','Y').to_euler()
    ob.scale=(radius,radius*.88,radius*.57)
rings=[]
for i in range(110):
    a=rng.uniform(-math.pi,math.pi); z=rng.uniform(.17,1.345)
    r=rng.uniform(.0035,.023)**1.08
    if any((.42*math.remainder(a-u,math.tau))**2+(z-v)**2 < (r+w+.005)**2 for u,v,w in rings):
        continue
    # Keep ink readable in this particular framing.
    if abs(math.remainder(a+math.pi/2,math.tau))<.47 and .61<z<1.03:
        continue
    rings.append((a,z,r))
    n=(math.cos(a),math.sin(a),0)
    bead(f'Body bead {i:03}',(.421*n[0],.421*n[1],z),n,r)
for i in range(14):
    a=rng.uniform(0,math.tau); r=rng.uniform(.19,.263)
    bead(f'Lid bead {i:02}',(r*math.cos(a),r*math.sin(a),1.483),(0,0,1),rng.uniform(.0035,.010))
bpy.data.objects.remove(template,do_unlink=True)

# Diagnostic orbit. The tab lifts; this fixture does not tear the scored panel.
frames=24
scene.frame_start=1; scene.frame_end=frames
scene.render.fps=24
for i in range(frames):
    u=i/(frames-1)
    beat=math.sin(math.pi*u)**2
    x=-.98+2.28*(3*u*u-2*u*u*u)
    cam.location=(x,-4.6+.7*beat,2.25+.78*beat)
    aim(cam,(0,0,.84+.14*beat))
    pivot.rotation_euler.x=.83*beat
    for obj, path in ((cam,'location'),(cam,'rotation_euler'),(pivot,'rotation_euler')):
        obj.keyframe_insert(data_path=path,frame=i+1)
scene.frame_set(1)
scene.render.resolution_x=288; scene.render.resolution_y=360
scene.cycles.samples=24
scene.cycles.seed=21; scene.cycles.use_animated_seed=False
scene.render.filepath=str(out/'frame_')
bpy.ops.wm.save_as_mainfile(filepath=str(out/'studio-proof.blend'))
bpy.ops.render.render(animation=True)
```

## Optional practitioner references and what they change

These are research references, not imported code or runtime dependencies. All three repositories state MIT at their reviewed revisions. Their examples, source art and media are not bundled here. Review the licenses separately before reusing any specific asset or third-party code. If you cannot access these links in a normal chat, use the criteria and code above.

| Study | Useful source paths | What RB adopts, and what stays outside RB |
| --- | --- | --- |
| [EL4CTEO / Blender Agent Skills](https://github.com/EL4CTEO/blender-skills/tree/ab56338e2c785a959d99fbaf31424e3dbae301fd) | `skills/blender-camera-framing/scripts/camera_frame.py`; `skills/blender-lighting-lookdev/scripts/turntable.py`; `skills/blender-pbr-materials/scripts/build_pbr_material.py`; `skills/blender-asset-qa/scripts/review_shots.py`; `skills/blender-interchange-qa/scripts/check_export.py`; rendering, simulation and compositing guides | Evaluate projected bounds over motion, separate clay/wire/beauty, use shaped lights, hold color management, and validate reimport. Also route hard-surface/UV/texture/baking and animation requests to their own steps rather than mixing them into rendering. Rigging, clothes, hair, facial animation, Gaussian splats, add-on development and NLE belong in optional specialist workflows, not site defaults. |
| [kajisho5 / blender-skill](https://github.com/kajisho5/blender-skill/tree/66499f34952003fe5ab794c0886d300caebf76fa) | `scripts/bpy/{scene,render,look,bake,optimize}.py`; `scripts/{check,fit,convert,verify}.py` | Separate scene description from outputs; inspect textures and silhouettes, render framing/alpha, test export and set target-specific budgets with bounded iteration. Don't adopt size thresholds for a whole scene as isolated-hero defaults; PSNR/SSIM measure likeness, not taste. Printability, USDZ packaging, general conversion and farm orchestration are conditional, not built into the chat guide. |
| [wolffe / Three.js Skills](https://github.com/wolffe/three.js-skills/tree/ce0611bba33ca68d0967bb24682953a2df28eab3) | `skills/materials/{metal,paint,glass,water,material-composition}/SKILL.md`; `skills/lighting/{lighting,indirect-lighting}/SKILL.md`; `skills/outdoor/ocean-water/scripts/ocean.tsl.js` | Use material-specific roughness and reflection, independent geometry and optical response, grazing-angle reflection and thickness cues, and a bounded render resolution. Their stylized weather, sky and scene layers inform a spatial stage when appropriate. Don't pull in the WebGPU-only engine, ocean-sized dynamics, vehicle physics, terrain, or character controller. |
