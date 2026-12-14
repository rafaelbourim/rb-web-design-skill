# RB Web Design 0.11.0-rc.27 | Chat guide

Use this guide and the user's brief to deliver the requested site. No screenshot, demo, second file, plugin, or network connection is required to use this guide. Use references when the user provides them, not as a prerequisite. The design checks below are part of implementation, not a list of questions or extra deliverables. Never claim to have opened, tested, generated, or published something you did not.

**First-pass router — RC.27 (apply before implementation):** identify the interaction classes and read only their applicable gates. For an existing project, open the strongest baseline and protect accepted scene/state contracts before adding features. The always-on opening edit, palette, control motion, accessibility and final review remain in force.
- **Spatial journeys, shared objects, camera and material state:** use RC.25 | Spatial journeys, seamless shared objects and stateful surfaces. If physical realism matters, use the RC.23 rendering capability routes.
- **Collection becomes the main experience, continuous scroll or floating index:** use RC.26 §1–5 (primary route, one scroll owner, shared spatial coordinate, optional gentle magnetism, contextual disclosure). If hidden scroll chrome or edge compression is requested, also use §6.
- **A shaped boundary between sections:** use RC.26 §7. **Shared artwork across portrait/wide views or a surface-to-surface handoff:** use §8–9 with RC.25 §5–6. **Requested autonomous featured carousel:** use §10.
- **Architectural finish, fitted props, warm light or reframed immersive overview:** use RC.27 §1. **Coordinated physical entry, timed controls or world-linked labels:** use §2 with the RC.25 motion and state gates.
- **Liquid glass or stray blur around controls:** use RC.27 §3. **Opening/footer continuity or scoped scenic effects:** use §4. **An explicitly shaped or moving seam:** use §4 with RC.26 §7. **A smooth, conflict-free carousel exchange:** use §5 with RC.26 §10.
- **All pure icon controls:** apply RC.26 §11 alongside RC.24. **Final proof:** apply only the relevant RC.25 §9, RC.26 §12 and RC.27 §6 gates on the delivered entry point.

Before substantial implementation, privately record the primary task, preserved contracts, state keys, owning scroll coordinate, shared visual, and reduced-motion/fallback path, as applicable. Finish the useful route first; make the first delivery pass the relevant motion and regression checks rather than waiting for user feedback. The case-derived records are maintenance/benchmark notes, not mandatory reading for every brief. No additional dependency or renderer is required merely because an optional module exists; simple utilities and documents keep the lighter path.

**RC.23 entry point:** for a brief whose visual quality depends on physical materials, actual depth or a navigable space, read the Portable photorealistic rendering module before choosing a renderer. Probe available authoring resources, then select A (realtime PBR), B (web-baked lighting), or C (offline/hybrid). These routes are optional capabilities, not required installations; the requested output format and complete visitor workflow take priority. Use the original design and motion gates for every route.

**RC.24 interaction and restraint gate (all sites):** no accidental or authored perimeter rings as hover, press, selection or ordinary focus feedback. For pure icon controls also remove visible container fills/chrome in ordinary states, including hover (RC.26 §11); keep a stable target and visible keyboard cue. Use integrated state changes and a visible non-perimeter keyboard cue. Keep actual hit regions stable during feedback and independently of animated visual layers; test real pointer activation, not just scripted state changes. Do not expose implementation metrics, redundant modes or filler to occupy space. Preserve useful negative space. For immersive spaces, frame the overview from inside the environment, not as an isolated model. Apply the detailed rules in the opening edit, scene contract, control motion pass and final review.

**Palette entry point:** when deriving a new identity or supporting colors, apply the Palette direction module. Preserve approved brand colors, and omit any new accent without a job.

## Start with the subject and action, not an introduction

Build the smallest opening that identifies the subject and makes the first useful action clear. Start with no stand-alone supporting paragraph. Add a block only if removing it would hide a specific fact, leave an action unclear, prevent interpretation of a result, or break an intended editorial beat. Identify what it provides that the title, artwork, a nearby control or an existing label does not. Integrate that information where it becomes useful rather than scattering it across the page.

**Delete the block and reclaim its space.** Temporarily remove a doubtful block in the rendered page. If you can still complete the task and understand the result, delete the actual element or component and its reserved row, gaps, min-height or scroll allocation. Don't rephrase it, make it smaller, hide it on desktop only, or leave empty space where it stood. Compare the before/after at narrow width: the subject should feel better framed or the action should be closer. Preserve required information, visible control labels, keyboard and screen-reader semantics, and purposeful negative space.

**A fact being available is not a reason to display it.** Default to omitting computed measurements, angles, coordinates, progress numbers, implementation status, redundant microcopy and other metadata unless the brief requires them or they materially help the visitor decide, compare, understand a consequential result or complete the task. An illustrative scene can communicate a relationship visually without a numeric readout. Keep diagnostic values in private logs or verification code, not the visitor interface; preserve genuinely useful specifications at their point of use. Do not replace deleted information with a different caption, badge, statistic or control. Let deliberate empty space frame the subject, separate groups and establish hierarchy; never fill a quiet area merely because it is available. Reclaim only the layout space reserved for the deleted component, not intentional breathing room, and do not confuse negative space with inaccessible controls or artificial scroll runway.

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

The snippets below are original building blocks, not a compulsory architecture. Reach for them only when they solve the brief. Do not print them in the user-visible site, claim to invoke Blender in a text-only chat, or claim the fixture is a finished production asset. Use actual execution tools when available under the portable rendering module.

## Portable photorealistic rendering | capability-routed production

**RC.23 routing rule.** This module extends the rendering gate; it does not replace the composition, interaction, motion, editing or QA rules. Use it when a convincing physical object or spatial environment is central to the brief. Do not turn a simple content site into a 3D project. The Markdown is the only required input. Renderers, source assets, build tools, browser acceleration and network access are optional authoring resources, not prerequisites that the user must install. The visitor must never need Blender, Python, Node, a paid account or a developer console to open the delivered site. Do not add a dependency to the user's Windows, macOS or Linux machine just because it would make authoring easier.

### 1. Select a production route from evidence, not the chat label

Separate **authoring capability** (what can be generated, rendered, baked and saved now) from **delivery capability** (what the final browser can load and draw). A browser preview that can rasterize is not proof that it can bake HDR textures; a working CPU render does not prove WebGL works. A GPU on the user's computer is not a GPU available to the agent. A link to a tool, an installed package, `navigator.gpu`, a model description, a screenshot, and a successful import alone are not execution evidence.

Choose among these three routes. The route names indicate authoring methods, not a guaranteed ranking of image quality. Choose the least complex proven route that meets the visual and interaction target. C and B can export to the same A runtime. Always retain an accessible non-3D path for the primary task.

| Route | Authoring pipeline | Delivered scene | Promotion gate | Downgrade |
| --- | --- | --- | --- | --- |
| **A — Universal / realtime PBR** | Authored mesh and maps; Three.js WebGL2 rasterization; direct lighting, environment reflections, bounded contact-shadow/AO cues | Interactive geometry; deterministic pose and camera; static/diagram fallback | Exact dependency imports, real test draw and inspected frame when browser access exists | Offline bundled engine if possible; otherwise original procedural geometry or authored SVG/Canvas, with truthful visual-quality label |
| **B — Advanced / baked web lighting** | A + verified authoring-time lightmap/probe baker; WebGL2 or WebGPU, or a proven CPU reference backend for a bounded bake | Same realtime PBR geometry plus exported UVs, irradiance maps and optionally probes; no bake dependency in production | A small textured room proves actual bake, persistence, reload and visual improvement | A, retaining scene coordinates, materials and interaction state |
| **C — Cinematic / offline or hybrid** | Verified agent-side Blender Cycles or another supported offline renderer; detailed mesh, baked textures/light, or registered beauty frames | GLB + explicit lightmaps in the A runtime for free views; registered frames for genuinely bounded views | Completed diagnostic render, saved reproducible sources, export/import and visual continuity proof | B if its bake is independently viable; otherwise A |

**Decision procedure (private, run once early):**
1. Record the required camera freedom, interaction invariant, delivery format, target device, asset budget, and what makes the scene convincingly real. A selectable seat with free look needs geometry; a single known turntable may use frames. Do not decide rendering from the adjective “cinematic” alone.
2. Probe only resources actually available in this conversation, and only as far as needed. In a text-only chat, don't pretend to invoke tools. If a file-writing or execution tool exists, check executable paths/versions, write permissions, remaining time/disk, and any existing dependencies. If a browser exists, open a tiny actual page with the chosen library and draw a lit triangle/box; inspect the returned frame or read pixels, check console and context loss. If a render tool exists, make a tiny saved render using a real supported device. Record `passed`, `failed`, `not available`, or `not tested` separately. Do not expose private host details in the site.
3. For freely navigable, high-realism scenes, try C only when a short render and export/bake budget are credible, otherwise try B if the bake and reload probe works. Use A when the advanced paths are missing, slow, unstable, or inappropriate. If both Blender and a web baker exist, compare a small beauty crop from each if budget allows; prefer the simpler reliable result. For fixed cameras with a hard optical effect, C's registered frames may be preferable even if B exists. For simple meshes with no need for GI, A is already the correct choice.
4. Build the shared scene and primary interaction before committing to a long bake. Set a bounded retry budget for the same dependency failure (one targeted repair, then downgrade unless evidence justifies more). Do not spend the whole session installing tools while leaving the website unfinished. Never make the user or visitor run an expensive bake to obtain the promised initial visual quality. Return the best working artifact now, with the exact unmet visual or test gate stated.

### 2. Work and ordinary chat are different authoring surfaces, not different design standards

| Environment actually available | What to do | What not to assume |
| --- | --- | --- |
| Ordinary chat, no executable/file/browser tools | Author a complete portable source as requested; use original geometry/SVG/Canvas or a pinned Three.js dependency only if the brief permits it; include direct semantic controls; state that rendering was not executed | No hidden terminal, package install, GPU, filesystem, screenshots, saved file or deployment |
| Ordinary chat with file/container tools | Check writable workspace, installed runtimes and optional Blender; create the source and package assets there; use a small local browser test when available; render CPU-side if practical; deliver a real HTML or archive link | Container graphics, outgoing internet, npm registry access, access to the user's PC, or enough time for full-resolution offline renders |
| Work with project files, execution and browser | Use the project workspace and existing toolchain. Pin versions/lockfile; build, run, inspect, save sources, iterate and package. Use a browser for B only if its actual WebGL2/WebGPU workload passes; use C in the agent's own allowed execution environment, even on CPU when practical | Work alone does not guarantee GPU, Blender, unrestricted shell/network, browser readback, ability to install tools, or a public deployment |
| Hosted or connected renderer explicitly available | Use only with permission and verified access, time/cost, licensing and export; download actual outputs and preserve source correspondence; keep all runtime assets local to the delivered project if required | Free compute, a paid service, automatic uploads of project data, or background results |

Never require the user to switch modes or install Blender to make the guide usable. If a particular route cannot execute now, choose a lower route and disclose the gap. In Work use actual project paths and build commands; in Chat with tools use the current writable workspace. If an optional package can be fetched and the environment permits it, fetch it into the agent's disposable workspace using its official distribution and pin version/integrity; do not install globally, run arbitrary third-party setup scripts, modify the user's device, or bypass permissions. Do not depend on a remote CDN for an explicitly offline HTML.

**Fallback is a capability, not a required navigation mode.** When a semantic list, map, form or direct selector already works alongside a rich scene, keep it available in the same workflow and state. Do not add a switch to hide the scene, enter a redundant simplified mode or alternate between equivalent representations merely to demonstrate that a fallback exists. On actual rendering failure, unsupported hardware or asset loss, automatically retain the direct workflow, explain the limitation briefly if useful and offer retry only when meaningful. Offer a separate user-controlled mode only when explicitly requested or when it provides a distinct, demonstrable accessibility, performance, comparison or task benefit not already met by the direct controls; respect reduced motion without forcing an unnecessary mode change. Never remove a required accessible path in pursuit of visual minimalism.

**Delivery contract:** a single HTML that opens directly from `file://` and works offline must contain its JavaScript and required assets (including library and decoder code if used). Bundle module imports into a classic inline-compatible script with a verified build tool where available; escape closing script tags and preserve license notices. Prefer embedded procedural maps and meshes or an embedded GLB ArrayBuffer parsed by the loader, not `fetch('./scene.glb')` from a file URL. Test with network disabled and by reopening the exported file, not merely a dev server. If a large asset or WASM/worker cannot be embedded reliably, either choose a simpler offline asset or, only when the brief permits, deliver an asset-folder/ZIP and browser-ready hosted preview with instructions. A connected preview may use a verified exact-version CDN or self-hosted files; give import failure a direct fallback and never call it standalone/offline. A dev build that needs Node is not the visitor's deliverable. No imaginary attachment or preview URL.

### 3. Scene contract shared across all three routes

Use a small authored scene manifest in code or JSON. It is the authoritative reference for layout, units, transforms, camera targets, material slots, interaction IDs and light roles; not a second independently redrawn diagram. The following shape is illustrative, not a renderer API or a mandatory file structure:

```json
{
  "units": "m",
  "axis": {"up": "+Y", "forward": "-Z", "handedness": "right"},
  "objects": [{"id":"anchor-01","prototype":"static-module","position":[0,0,0],"yaw":0}],
  "viewpoints": [{"id":"anchor-01","eye":[0,1.18,0],"target":[0,2,-8]}],
  "materials": [{"id":"fabric","baseColor":"#40312e","roughness":0.82,"metalness":0}],
  "lightmapBindings": [],
  "revision": "scene-01"
}
```

- Use one right-handed coordinate convention in the runtime, converting exactly once if another renderer has a different up axis. Export/import anchors along with geometry; compare at least three non-collinear landmarks and an asymmetric object to detect flipped axes, scaling or handedness. Store physical dimensions and row/pivot heights, not projected screen coordinates.
- Separate authored static objects, repeated prototypes, moving objects, and interactive pick proxies. Each pick proxy resolves a stable semantic ID; do not use array order after mesh merging/optimization as identity. Derived UI data (layout, price, availability, current choice) must not be written into geometry or baked lighting. Motion state, camera state and user selection are independent. Maintain the same IDs if a route is downgraded.
- **Make spatial picking agree with the displayed frame.** The geometry, projected anchor, visible indicator and hit region must resolve to the same stable object ID. Derive them from the actual drawn camera, viewport, transforms and visibility, updating together on resize and motion. Use a depth-aware geometry/proxy pick or a registered DOM target; define one authoritative resolver if both exist. Avoid picking hidden, clipped or occluded objects through nearer visible ones. Keep overlay labels anchored without hover-induced displacement, size changes or stacking changes that steal neighboring targets. Show restrained persistent affordances when the user must discover many selectable objects; optional hover/focus emphasis may clarify the intended target, but must not be the only way to discover or activate it. If labels overlap, resolve the collision before enabling their targets, adjust framing or provide a stable alternate selector; do not silently let DOM order or hover z-index decide which object wins. On touch, use adequately separated targets where space permits; a dense projection needs an equivalent larger-target list/map or a deliberate zoom path. A tap on an exposed target must activate the depicted object directly, not merely reveal another moving target.
- Build real solid construction in a clay pass. Bevel and smooth with intended normals; avoid razor-edge boxes, silhouette faceting and overlapping surfaces. In an architectural interior, finish a single convincing detail module first, e.g. upholstered chair with fitted cushion, stitching/seams, armrest, base, hardware and underside; replicate the geometry, not a stack of unrelated flat layers. Add fixed walls, real floor elevations, stairs, ceiling, recesses, absorptive panels and believable passage widths before decor. In a product, preserve the real attachment/pivot. Contact, scale and line of sight outweigh polygon count.
- Author material roles and scale. Albedo/base color (sRGB), normal/roughness/metalness/AO data (no color transfer), believable specular and coat, geometric seam at close distance, low-frequency variation plus filtered detail at grazing angles. Use licensed authored images or deterministic procedural maps; never label a noise overlay a measured material. Use mipmaps and appropriate anisotropic filtering. Do not substitute a dark flat texture for shadows. Let the strongest material/light distinction read without added text.
- Use motivated light sources: broad source, edge/secondary light, quiet fill, contact occlusion and a plausible reflection field. Interior emissive surfaces are not automatically lights in a raster PBR engine; add a matched real light or a baked contribution. Avoid an outdoor studio HDRI spilling through opaque cinema walls. If direct shadows, bounce and reflected illumination cannot all be physical, choose the correct approximation and identify it. Hold exposure and tone mapping across comparison frames; do not make an object look better by changing the grade only for its reveal.
- Prove the camera is part of the same world. Use an appropriate perspective lens and actual eye height and aim, preserve screen/wall/anchor orientation across viewpoints, respect collisions and near clipping, and use a safe clearance path for transitions. An overhead overview may have different framing from a seated view but cannot show a different geometry. Recompute aspect and safe FOV on resize; never stretch the canvas. Use bounded rotations and intentional movement; camera moves only on explicit input or a requested deterministic scroll sequence. Reduced motion jumps to the same valid target; it never removes an accessible task.
- **Immersive space is a place, not a model on display.** When the brief invites the visitor into an environment, choose an inhabited, world-space camera even for the initial wide or elevated overview. Start within the enclosure or a plausible elevated interior viewpoint; keep the viewing frustum inside the finished world and frame the action with its actual surrounding architecture. Extend the scene beyond the viewport on all sides: walls, ceiling, floor, near foreground and practical light should continue naturally out of frame, without exposed wall thickness, roofless cutaway, visible slab perimeter, floating base, black void around the room or a miniature/dollhouse silhouette. Do not simply scale up, crop or add a vignette to an exterior model; solve the enclosure, lens, camera position and depth in the geometry. Use an appropriate wide perspective and compose foreground/middle/background through consistent scale, parallax, occlusion and motivated lighting. If the full inventory cannot be visible from a credible interior angle without severe distortion or tiny targets, use the simultaneous direct selector for the remaining items rather than removing walls or lifting the camera outside the scene. Keep the same enclosure and coordinates through motion and return; no sudden removal of architecture, camera traversal through solid surfaces or switch to a different world. An exterior orbit, sectional cutaway, exploded view or dollhouse is appropriate only when inspection of the model or spatial relationships is the actual purpose, not as a substitute for being inside it.

### 4. Route A — production-quality realtime PBR without Blender

**Baseline implementation.** Use a verified, pinned version of [Three.js](https://github.com/mrdoob/three.js) when a real 3D camera and depth are necessary. Prefer native `MeshStandardMaterial`/`MeshPhysicalMaterial`, `PerspectiveCamera`, `WebGLRenderer`, `Raycaster`, `InstancedMesh` and documented addons instead of writing a fragile complete graphics engine. A supported WebGPU route is optional, not the default compatibility promise. Use plain JS for modest projects; only introduce a framework when it solves an existing need. For an exact offline deliverable, the library must actually be bundled/embedded; otherwise choose the portable renderer described earlier. Do not paste a bare npm import into an HTML file and call it runnable.

**Authoring order:** (1) block and inspect near/mid/far views; (2) finish a close-up material module and light rig; (3) assemble repeated instances and light the room/object; (4) build the same camera/state controls around it; (5) measure the busiest frame; (6) add an optional limited post-process only if the measured result improves. Direct area-light/shadow support varies by engine; verify that a particular light contributes and shadows correctly. Use few targeted shadow-casting lights and localized soft shadow/AO approximations; keep visible fixtures aligned. Use a generated/authorized reflection environment with prefiltering when appropriate. Separate diffuse ambient from specular reflection; do not use global ambient intensity to erase contact shadows. For static architecture consider authored local occlusion/irradiance approximations on surfaces, but call these approximations unless a real bake computes transport. Tone mapping and exposure are not substitutes for shape and texture.

A small original adapter fragment for a bundled/imported Three.js runtime. The complete site supplies the scene, camera, fallback and viewport; this is a recipe, not an executable site. Use the pinned version's actual APIs:

```js
function initPbr(THREE, canvas) {
  const renderer = new THREE.WebGLRenderer({ canvas, antialias: true, alpha: false });
  renderer.outputColorSpace = THREE.SRGBColorSpace;
  renderer.toneMapping = THREE.ACESFilmicToneMapping;
  renderer.toneMappingExposure = 1;
  renderer.shadowMap.enabled = true;
  renderer.shadowMap.type = THREE.PCFSoftShadowMap;
  return renderer;
}
function fitBuffer(renderer, camera, viewport, maxPixels = 2500000) {
  const w = Math.max(1, viewport.clientWidth), h = Math.max(1, viewport.clientHeight);
  const ratio = Math.min(window.devicePixelRatio || 1, 2, Math.sqrt(maxPixels/(w*h)));
  renderer.setPixelRatio(ratio);
  renderer.setSize(w, h, false);
  camera.aspect = w/h;
  camera.updateProjectionMatrix();
}
```

Catch construction, shader/load and context-loss failures. An actual capability probe must draw and check the result; the following merely screens prerequisites on a disposable canvas, not proof of a GPU or performance:

```js
function screenGraphics() {
  const c = document.createElement('canvas');
  const gl = c.getContext('webgl2');
  if (!gl) return { webgl2:false, floatTargets:false, webgpuExposed:!!navigator.gpu };
  const result = { webgl2:true, floatTargets:!!gl.getExtension('EXT_color_buffer_float'),
    maxTexture:gl.getParameter(gl.MAX_TEXTURE_SIZE), webgpuExposed:!!navigator.gpu };
  gl.getExtension('WEBGL_lose_context')?.loseContext();
  return result;
}
```

For WebGPU, additionally request an adapter/device in a supported secure context, execute a real bounded workload, and handle denial/device loss; do not use it merely because the API exists. On the actual view use a single render scheduler, invalidating on camera, state, resize, asset-load and active animation; stop when still or hidden. Use native MSAA where applicable; if rendering to an offscreen target, verify its actual multisampling/resolve or use a measured alternative. Do not shrink the backing buffer during every motion. Cap pixels on small/slow GPUs and change quality tiers deliberately, with hysteresis if adapting. Share geometry/materials, instance identical unbaked objects, cull outside the view and measure draw calls, texture memory, frame time and decode cost. A static room should not require dozens of per-frame shadow maps. Preserve material quality near the camera before adding bloom, particles or blur.

### 5. Route B — authoring-time browser lightmaps, GI and probes

Use this route for architecture, a fixed showroom, a vehicle interior, or another scene whose lights and receiving surfaces remain largely static while the camera moves. A lightmap is registered to world geometry via unique UVs; it is not a screen-space screenshot. Baking moves cost into authoring, not into the final visitor's session. Static reflected diffuse light can remain convincing across views; specular, dynamic geometry and changed lights still need runtime treatment. Do not promise accurate glass, moving reflections or fluids from a diffuse baker.

**Candidate selection:** use the maintained Three.js `ProgressiveLightMap` addon for bounded accumulation/soft-shadow studies if it matches the lighting need; it is not a turnkey path-traced GI exporter. For a real diffuse bake try the reviewed `lightmap-baker` project only when its supported browser/context, peer versions and export workflow pass. Optional `three-gpu-baker` is an exploratory WebGPU/CPU-reference candidate, not a guaranteed substitute. Compare with C if authoring-side Cycles is available. Use the reference registry below; read the pinned package API before coding. Do not confuse a renderer that displays a path-traced camera image with a surface-space lightmap baker.

**Bake workflow:**
1. Separate static receivers/occluders from moving parts, selection markers and transient UI; freeze physical light positions. Keep UV0 for material maps. Generate non-overlapping, padded UV1 charts per atlas with sensible texel density; reserve more area for nearby seats and fine shadows. Record mesh ID and chart/atlas assignments. For repeated chairs, identical material maps may be shared, but different world light generally needs different atlas regions. De-instance static bake receivers if the baker requires it; re-instance only if a supported per-instance lightmap transform preserves each distinct light result. Never apply one chair's location-specific bake to every chair and call it correct GI.
2. Begin with a small white/gray test patch, a textured receiver, a colored reflector and a shadow occluder. Confirm direct and indirect contribution, no overlapping islands, nonzero exported texels, correct edge padding and a visibly sensible shadow. Then bake a representative module at 256–512 px and modest samples/bounces; measure elapsed time. Increase atlas size/sample count only if the observed bottleneck warrants it, and partition a large scene instead of blindly using 8K. Preview stages are starting budgets, not a quality certificate. Abort on context loss, excessive runtime or memory errors; retain the previous working render.
3. Decide the lightmap encoding contract before baking: incident diffuse/irradiance, color-baked surface radiance, direct-only, indirect-only, or full combined. For ordinary PBR keep the surface albedo separate; use incoming diffuse light with the renderer's expected normalization, not the already-colored beauty render. Validate with a neutral reference patch and colored material patch against the raw bake. Do not assume every baker's `composite` means the same thing. A deliberately fully colored baked surface may use an unlit material with the correct color conversion, but must be labeled as such and cannot change its albedo/light convincingly; don't combine it with PBR as if it were irradiance. Avoid accidental double diffuse lighting/AO when adding runtime lights or environment; retain only the required dynamic/specular contributions, or use an explicitly calibrated combination. Keep HDR/linear data and display transforms separate.
4. Export the prepared geometry **with its final chart UVs**, atlas/group mapping, stable object/material IDs, texture encoding and intensity metadata. Save the actual PNG/EXR/raw assets, not temporary GPU render targets or blob URLs. Preserve authored textures and a no-bake scene. Some browser export APIs trigger downloads rather than write arbitrary filesystem paths; use the actual supported export/download mechanism and verify the resulting files exist. Texture export without corresponding UVs and bindings is not a completed bake. A standard GLB does not guarantee restoration of an arbitrary Three.js `lightMap`; use a sidecar/embedded manifest and a verified loader binding.
5. Reopen the runtime in a fresh context with the baker removed. Load the exact delivered geometry and maps; inspect each atlas, near/mid/far camera, corners and seams. Flip/orientation, chart dilation and radiometric mismatch must be fixed in source or adapter, not by arbitrary exposure compensation. Confirm actual file size, console/network failures, and color consistency against the original bake. Only then promote from A to B. If it looks worse, keep the A result. Runtime keeps PBR roughness/normal detail and view-dependent reflections, and uses appropriate probes/live lights for moving objects. If changing the scene invalidates a bake, regenerate the affected lighting or fall back to live lighting; do not leave ghost shadows.

Original integration shape for the documented `lightmap-baker` API (reference snapshot 2026-12-13). This is an **authoring-only** fragment for a supported `THREE.WebGLRenderer` and scene. It is not a bundled library or a full export adapter. Check the installed package's peer range and public API before adopting it; if different, use its matching documentation. Never include this dependency solely to perform a bake on the visitor's initial load:

```js
import { LightmapBaker, preflightBakeScene } from 'lightmap-baker';
// scene and renderer are the actual authoring objects, not a placeholder DOM preview.
const issues = preflightBakeScene(scene);
if (issues.some(i => i.severity === 'error')) throw Error('Bake preflight failed');
const baker = new LightmapBaker({ renderer, resolution: 256, samples: 32, bounces: 2, denoise: true });
const controller = new AbortController();
const timeout = setTimeout(() => controller.abort(), 60000); // diagnostic budget; abort is cooperative
let result;
try {
  result = await baker.bake(scene, { signal: controller.signal });
  result.apply();
  // Inspect result.stats, result.groups and the actual scene. Keep result alive for capture.
  // Export via documented result.export(...), and separately save final UV geometry + bindings.
  // Reload those outputs in an independent runtime before disposing the author's result.
} finally { clearTimeout(timeout); }
// Once exported/inspected, call result?.dispose(); dispose author-owned GPU resources too.
```

The cited browser baker's documented r185 line requires WebGL2 + `EXT_color_buffer_float`, specifically `WebGLRenderer`, and does not support Node/headless baking or `WebGPURenderer`. It primarily models opaque diffuse color transport, not arbitrary shader graphs or mapped specular/transmission. The capability screen in A alone is insufficient. Check the dependency's supported peer version and a completed bake before claiming integration. Do not use unsupported browser flags to force hardware claims. If a CPU reference baker is available, verify its actual backend API, run the same small test and measure time; do not assume it is a practical whole-room CPU renderer.

**Binding sketch for the current Three.js UV naming convention.** This is for a verified, linear-HDR incident diffuse lightmap with matching UV1 and correct texture orientation/normalization, not a generic mapping for every image. Loader-specific code must set the texture's actual orientation and encoding; compare UV chart corners on import. Never bake exposure/tone mapping into an HDR map:

```js
function attachIrradiance(THREE, mesh, lightTexture, intensity) {
  if (!mesh.geometry.getAttribute('uv1')) throw Error('Missing lightmap UV1: ' + mesh.name);
  if (!Number.isFinite(intensity) || intensity < 0) throw Error('Invalid lightmap intensity');
  lightTexture.channel = 1;
  lightTexture.colorSpace = THREE.LinearSRGBColorSpace;
  const bind = old => {
    if (!old.isMeshStandardMaterial && !old.isMeshPhysicalMaterial) throw Error('Unsupported PBR material');
    const m = old.clone(); // avoid contaminating meshes with a different atlas
    m.lightMap = lightTexture;
    m.lightMapIntensity = intensity;
    m.needsUpdate = true;
    return m;
  };
  mesh.material = Array.isArray(mesh.material) ? mesh.material.map(bind) : bind(mesh.material);
}
```

For a PNG encoding or packed HDR texture, use the corresponding documented decode path rather than the linear-HDR fragment blindly. Use the same Three.js version for core, addons, geometry processing and loading. A simple sidecar entry might contain `meshId`, `atlasId`, `uvChannel`, `encoding`, `orientation`, `contribution`, `intensity` and `sceneRevision`; validate all entries against the delivered geometry. If materials are grouped, bind per slot instead of assuming a whole mesh shares one atlas. If source geometry was modified by the baker, verify exported coordinates and any chart remaps. A bake retained only in a live preview is an experiment, not a portable asset.

### 6. Route C — optional offline Cycles or another verified renderer

Use agent-side offline rendering to achieve a beauty baseline, generate material maps and lighting, or render complex fixed-path motion that the realtime viewer cannot reproduce at the required quality. Blender is an optional tool, never an installation requirement on the user's computer. The path `blender` is a placeholder for the executable actually discovered in the agent environment. If authoring tools exist, a minimal cross-platform Python check is `shutil.which('blender')`; verify with `[executable, '--version']` and the actual background render. A supported portable distribution or an already installed `bpy` runtime may be considered only in the agent's permitted workspace; verify version, platform, resource limits, actual Cycles support and redistribution rights. Do not assume these tools exist on Chat, Work or Windows. CPU Cycles is legitimate, potentially slow; GPU acceleration must be proven by the render log, not inferred from a graphics card name. Do not require a third-party paid GPU or server.

**Authoring steps:**
1. Generate the scene from the shared contract using the renderer's documented scripting API; create meters-scale objects and material IDs, named camera anchors, beveled and physically credible geometry, lights, and separate material and bake UV sets. Use a fresh scene/workspace, not an open project with unsaved user work. Keep sources/asset provenance and the full command/log. For a Blender scene use the installed `bpy` API and the correct world-to-runtime axis conversion. Save a `.blend` and scripts before longer jobs.
2. Run a bounded proof render (e.g. 320×180, 8–16 samples) with a known lit object and save the image; inspect it. Use CPU by default for a smoke test if no supported GPU was demonstrated. With a verified `.blend`, an illustrative command is `blender -b proof.blend -E CYCLES -o ./proof_ -F PNG -f 1 -- --cycles-device CPU`. Resolve actual paths, ensure outputs land in the project, capture stdout/stderr, exit status, file dimensions and nonblank image. Cycles-specific CLI options follow `--`; verify them for the installed version. For generation, `blender -b --python-exit-code 1 --python build_scene.py` is the pattern; the script must actually exist and configure scene/device/output. A command shown is not a completed render.
3. Render a clay pass of the entire geometry, then a beauty crop of the hardest material, then representative camera views using the same scene. Start modest (e.g. 640×360 or 960×540, 16–32 samples with supported denoising); compare settled frames and projected bounds before raising samples or resolution. Hold lens/exposure/grade. Iterate the most visible flaw: silhouette, material join, contact shadow, roughness or motivated light. Preserve camera registration, actual UVs and material definitions. Denoising cannot repair incorrect geometry or lighting.
4. Choose export according to interaction. For a freely moving camera, deliver GLB geometry and supported PBR material maps plus separately saved lightmaps/probes if needed; preserve transforms/IDs. Bake procedural material maps when they cannot be represented by glTF. For a diffuse lighting map in Cycles, prepare unique padded bake UVs and an active image target per material; choose diffuse Direct/Indirect contributions without Color when targeting separate illumination, and calibrate the result against the runtime's expected quantity. Check actual selected mesh/material nodes, bake output, atlas coverage and correct file saving. Export linear HDR where appropriate; a display-graded beauty PNG is not an irradiance map. Area lights, world lighting, arbitrary node graphs, volumetric/optical effects and arbitrary lightmaps are not automatically transported by glTF. Provide separate bindings and supported runtime lights/reflections. Preserve the unbaked model for future changes. Do not silently map a bake into base color if surface finish must remain editable.
5. For a truly fixed view path, use registered rendered frames, sprites or panoramas when they can pass the optical quality gate better than realtime. Generate each required camera from the same scene; store camera pose, resolution, frame order, passes, color space and scene revision. Use the same progress-to-pose score for reverse playback. Frame interpolation/crossfade does not create new viewpoint geometry. A panorama permits looking around at one center, not physically translating to arbitrary points. Never substitute one panorama or a few hallucinated views for exact-seat free navigation. If a hybrid is appropriate, use a consistent real-time geometry proxy for picking and transition; label any constrained pre-rendered views. No independent generative re-imagining of each frame. See the existing RC.22 motion/provenance rules.
6. Re-import the exact export in a clean viewer and the delivered runtime; compare three landmarks, UVs, material slots, optical cues, animated anchors and screen/projected bounds. Compare a beauty reference and runtime frame at the same camera; disclose differences rather than calling the Cycles reference a browser screenshot. The final product is the running experience, not a separately beautiful still. If lightmap baking/export exceeds the budget, keep the verified A/B runtime and any validated offline poster only when useful.

### 7. Asset package, budget and lifecycle

Use the smallest compatible structure. For multi-file delivery an illustrative structure is `src/scene`, `src/ui`, `assets/models`, `assets/materials`, `assets/lightmaps`, `assets/manifest.json`, `proof/`, and the build output. For single-file delivery inline the relevant data/code and do not ship unrelated sources to the browser. Keep authoring-only caches, blend sources, intermediate EXRs, logs and proof images separate from shipping assets. Include the editable sources and provenance as an optional deliverable when the brief requests reproducibility. Do not recreate lost sources and claim they were used.

Start with an uncompressed GLB and ordinary PNG/JPEG/WebP assets to debug correctness. After validation, use [glTF Transform](https://gltf-transform.dev/) or [meshoptimizer](https://github.com/zeux/meshoptimizer) selectively, not as a magical visual-quality switch. If available, check `gltf-transform --help` for the installed CLI, then use supported operations such as `gltf-transform inspect input.glb` and `gltf-transform meshopt input.glb output.glb --level medium`. Keep the pre-optimization copy and verify scene IDs, pick proxies, transforms, normals, UV1 chart registration, animated pivots, material slots and decoded texture colors after any transform. Do not join/prune interactive nodes blindly. Use compressed GPU textures only after a complete encoder/loader/transcoder test. KTX2 tooling may require a separate KTX-Software executable in the authoring workspace; the runtime needs the appropriate bundled decoder/transcoder and support detection. Ordinary WebP lowers transfer but is usually decoded into GPU memory; transfer bytes and VRAM are different. Use exact-version `GLTFLoader.setMeshoptDecoder()` / `.setKTX2Loader()` only when the corresponding extension and actual decoder files are present; do not make offline delivery depend on a hidden CDN worker or WASM fetch.

Example budget for one compact interior (adjust to actual device and scene, not mandatory thresholds): start with 1–2 MP backing buffer on mobile and up to ~2.5–4 MP desktop; 1K–2K shared material maps, 512–2K lightmap groups chosen by texel density, limited dynamic shadow lights and repeated meshes; aim for a single-digit to low tens-of-MB initial asset transfer if the delivery format permits it. Measure total decoded texture bytes (RGBA8 base level is `width*height*4`, mip chains add roughly a third; float formats cost more), triangles/draw calls, cold load, main-thread decode and frame times. Target a stable 30 FPS/33 ms on representative mobile and 60 FPS/16.7 ms on representative desktop when feasible. These are design targets, not measurements. Do not measure only an idle frame. Prioritize nearby silhouettes, real material highlights and contact shadows before extra passes. If over budget, reduce distant geometry, map sizes on small surfaces, dynamic shadows and optional post-processing first. Keep quality and antialiasing stable during camera moves. Release old textures, render targets, geometries, object URLs and worker resources when replacing a scene. On context loss preserve the independent UI state, show the fallback immediately and permit an explicit retry without clearing user choices.

### 8. Verification protocol: prove the room, not just one thumbnail

A scene is **not** photorealistic by definition because it uses PBR, Cycles, GI, a large mesh, a generated image or an expensive shader. The acceptance claim must follow observed output. For a substantial spatial scene, test the strongest intended composition and the least flattering permitted viewpoint:

| Gate | Evidence to inspect | Failure action |
| --- | --- | --- |
| Clay / contract | Correct physical proportions, camera/pivot anchors and consistent geometry at overview, near, mid and side | Fix scene before shaders |
| Material / beauty | Close edge, seams, contact shadow, textile/leather/metal response, motivated illumination; compare raw and exported frame under matched camera | Repair shape, material, map or light before adding effects |
| Bake persistence (B/C) | Actual nonblank bake, atlas/UV1 validation, fresh reload without baker, comparable lighting, no double shading | Repair bindings or fall back to A |
| Camera continuity | Start, midpoint, settled, return; rapid retarget from last drawn pose; no clipping or geometry jump, correct landmark projection | Fix path and physical positions; do not hide failure with blur |
| Immersive framing (when requested) | Actual opening, elevated overview, inspection, return and narrow-phone crops; camera inside the authored enclosure, no exposed model perimeter or exterior void, coherent depth and useful target access | Reposition the camera, finish missing architecture or revise the lens; retain direct selectors instead of cutting open the world |
| Runtime quality | Actual browser render at desktop, 390 and 320 px; test touch, keyboard, reduced motion, high-DPR edges, cold load, context/asset failure, peak frame time if measurable | Fix access/state first, then visual/runtime bottleneck |
| Delivery | Open the final artifact, not a development proxy; verify dependencies, file paths, licensing and offline when requested | Repair packaging or disclose exact unmet constraint |

**Spatial booking reference case (not a template):** use one manifest for screen plane, row rises, aisles, seat transforms and eye anchors. Compare front-corner, central-mid and rear/side views using their actual coordinates; use geometry/projection to verify different screen angles and distance, and visually inspect close adjacent seats. Route camera moves above/around geometry then settle at the chosen eye position rather than interpolating through chairs. Keep camera yaw bounded to the requested range around forward aim. Check a continuous, clearance-safe trajectory and the accepted ceiling/overview baseline on every navigation revision (RC.25 §3–4). Keep preview ID separate from cart IDs; occupied seats cannot be added, order persists across preview/overview and renderer failure. Render seat availability with a persistent ID and non-color cue as well as color. Preserve literal upholstery when its actual appearance is the task; for an explicitly requested integrated selection visualization, smoothly tint only the intended material slots, preserving the fabric response and redundant state semantics (RC.25 §7–8). Use raycasting or a registered pick proxy plus equivalent semantic map buttons. Default to an opt-in local motion-seat demo, disabled in reduced motion; when the brief explicitly requests automatic arrival motion, use the predictable one-shot arrival contract in RC.25 §4. Cancel on seat/view change and look input. Verify at least three genuinely different views, adding two seats and switching twice, returning on mobile, review/confirmation without real transaction, and a forced 3D failure with the same order state. If only a screenshot or projected coordinate check exists, say so; that is not visual interaction proof. Adapt this verification principle to any freely navigable interior or configurable object, not just cinemas.

**Private proof record:** route attempted/selected and why; exact engine and dependency versions; actual authoring/browser capability outcomes; asset origin/license; geometry/UV/encoding revision; render/bake settings and elapsed time if run; proof files or logs actually present; observed failures and targeted fixes; device/viewport tested; untested or downgraded requirements. In the final chat response, summarize only what affects trust or use. Mark evidence `executed and observed`, `static inspection only`, `not tested` or `failed/fallback` rather than reporting universal success. Do not show this record as marketing copy inside the site. When no renderer can be inspected, deliver the best functional authored result and do not claim photorealism.

### 9. Verified documentation and open-source candidate registry

Research snapshot: 2026-12-13. These are upstream documentation/source references reviewed for this guide, not code installed or tested by RC.23 itself. Recheck pinned versions, public APIs, platform constraints, dependency/asset licenses and actual execution before adopting. Preserve applicable notices when bundling code. A reference with a compatible license is not proof that its demo media, HDRIs, fonts or models are licensed for reuse. Do not make the core guide dependent on opening these pages; if they cannot be accessed, use only already verified tools and portable fallbacks. Prefer the established baseline over unproven extra packages.

| Candidate and role | What it can contribute | Important boundary / adoption rule |
| --- | --- | --- |
| [Three.js](https://github.com/mrdoob/three.js) (MIT); [installation](https://threejs.org/manual/pages/installation.html), [PBR](https://threejs.org/docs/pages/MeshStandardMaterial.html), [renderer](https://threejs.org/docs/pages/WebGLRenderer.html), [color management](https://threejs.org/manual/pages/color-management.html), [Texture](https://threejs.org/docs/pages/Texture.html) | Primary A runtime; physical material parameters, scene graph, texture channels, camera and rasterization | Exact pinned release; real WebGL2 test; environment and maps must be authored; no automatic GI from PBR |
| [ProgressiveLightMap](https://threejs.org/docs/pages/ProgressiveLightMap.html) (Three.js addon) | Progressive surface-map accumulation for stable lighting/soft-shadow studies | Uses WebGLRenderer and changes UV1/material maps; inspect/export separately; no assumed full multibounce GI or portable export API |
| [Ibrahim-3d / three-lightmap-baker](https://github.com/Ibrahim-3d/three-lightmap-baker) (MIT); [getting started](https://github.com/Ibrahim-3d/three-lightmap-baker/blob/master/docs/GETTING_STARTED.md), [API status](https://github.com/Ibrahim-3d/three-lightmap-baker/blob/master/docs/API_STATUS.md) | B candidate; npm package `lightmap-baker`; diffuse GI, xatlas UVs, BVH, AO, progressive bake and image export | Documented narrow peer range `>=0.185.1 <0.186.0` at review, WebGL2 float render targets, no supported Node/headless or WebGPU baking. Not a mature default without successful bake/reload. Shader and transport limits above |
| [Hoodgail / three-gpu-baker](https://github.com/Hoodgail/three-gpu-baker) (MIT stated) | Exploratory B candidate; documented WebGPU diffuse bake, exported HDR sidecars, probe data, CPU reference backend | Reviewed README identifies v1.0.0/r186 and opaque diffuse scope; verify package availability, backend and export, particularly CPU performance. Small project, not certified or a silent dependency |
| [gkjohnson / three-gpu-pathtracer](https://github.com/gkjohnson/three-gpu-pathtracer) (MIT) | Optional progressive still/look-development comparison using a compatible renderer | Camera-space path tracer, not a turnkey UV baker. Upstream renderer support is evolving; check specific WebGL/WebGPU release. Reset accumulation on camera changes, use raster during interaction if appropriate; not mandatory for mobile |
| [gkjohnson / three-mesh-bvh](https://github.com/gkjohnson/three-mesh-bvh) (MIT) | Acceleration for complex raycasting and bake/spatial queries | Native raycasting is enough for small scenes; pin peer version; use actual world/local transforms, no blanket prototype overrides without tests |
| [Blender Cycles bake](https://docs.blender.org/manual/en/latest/render/cycles/baking.html), [CLI](https://docs.blender.org/manual/en/latest/advanced/command_line/arguments.html), [glTF exporter](https://docs.blender.org/manual/en/latest/addons/scene_gltf2.html) (Blender open-source/GPL software) | C authoring, CPU/GPU render, material textures, bake and mesh export | Optional actual executable; match docs to installed version. Verify outputs and license of every asset; no runtime Blender dependency and no implicit GLB lightmap export |
| [glTF Transform](https://github.com/donmccurdy/glTF-Transform), [meshoptimizer](https://github.com/zeux/meshoptimizer), [GLTFLoader](https://threejs.org/docs/pages/GLTFLoader.html), [KTX2Loader](https://threejs.org/docs/pages/KTX2Loader.html) | Asset analysis, compression and correct browser decoding | Only after uncompressed baseline passes; check encoder/transcoder and compatible license notices; validate after optimization and offline packaging |

The three-route workflow is intentionally capability-adaptive rather than a new mandatory framework. Never give a less expressive result merely to satisfy a preferred tool. When no advanced renderer is proven, spend the remaining effort on one stronger authored scene, direct controls, and honest limits instead of fake GI, fake screenshots, or an unfinished pipeline.

## RC.25 | Spatial journeys, seamless shared objects and stateful surfaces

Use this module when the brief has more than one spatial scale (building → room → object), a shared visual that expands into detail, an object whose material communicates selection, or a cinematic route between functional screens. Apply only the relevant gates. Do not turn a simple utility, archive or landing page into a cinema, impose a full turn on every card, or use gold for every selected state. The earlier scene, accessibility, palette and rendering rules remain in force.

### 1. Establish the journey before polishing the hero

Write a private state/transition inventory before authoring the visual layers. For each state, identify the visitor's next decision, one stable reference, the required data, the valid exit, the focus destination and the minimum usable no-motion version. Distinguish navigation (where am I?), inspection (what am I looking at?), commitment (what did I choose?), and presentation (what is currently being drawn?). Never infer commitment from a preview or from an animation reaching its endpoint.

For a spatial commerce/booking example, the natural sequence might be venue → item/event → time or variant → exact position → review → simulated confirmation. A showroom might instead use entrance → collection → object → finish → compare; a museum might use corridor → gallery → artwork → detail. Build only the states that the brief earns. For a primary collection-to-inspection journey, use the RC.26 §1 route and data/return contracts; do not automatically add a second decorative tour. If a later brief extends the project upstream, keep the approved downstream experience as a component with an explicit entry/exit contract rather than rebuilding it as a second app.

- Establish the environment, its identity and the first useful choice in the opening frame. Place choice surfaces at meaningful locations: a poster beside its entrance, a gallery label beside its work, a product beside its display. Make the available time/variant visible at a glance; do not hide the first decision behind hover.
- Reuse the same artwork, object ID, visual identity and metadata at each scale. Expanded content can add real information and direct controls, but must not look like a different card substituted halfway through a move.
- Keep direct controls at every required scale. A stable semantic button, accessible map or item list can coexist with a rich stage. Provide a clear return to the parent level, distinct from returning to a local overview.
- For session-specific inventory use a composite stable key such as `(venueId, roomId, screeningId)` (or an equivalent unique event ID). Store selected/preview IDs and committed IDs by context; validate availability before committing and revalidate restored state against the correct inventory. Never leak choices or selection colors across dates, rooms or variants. A fixture may reuse one room geometry for multiple contexts if the layout really is the same; do not claim distinct rooms or layouts without distinct scene data. For a production service, prices and inventory must come from the authoritative backend; a front-end fixture must not imply a real reservation.
- On return, restore the parent position/scroll, correct origin object and focus. Retain choices within their original context, unless the user explicitly clears or changes them. Do not reset the whole project simply because a scene is hidden or its renderer fails.

### 2. Make spatial depth inhabitable, not a model on display

Choose the opening camera based on the visitor's actual task, not the easiest model to draw. A building plan or cutaway is appropriate if the task is understanding a floor plan; it is not a substitute for walking into a venue. If choosing an entrance is the task, favor a credible corridor, concourse, gallery or other connecting space with entrances placed along it. Keep architectural surfaces extending outside the frame. Show the relationship among entrances through coherent perspective, signage and a useful wide view; a wider field of view does not require removing the ceiling. On phones, a deliberate horizontal scene pan with direct location controls is acceptable when the wide composition cannot fit legibly; keep card selection and focus usable at every scroll position.

**Architecture before UI decoration.** Block a connected floor, ceiling, walls, door recesses/jambs, repeated bays and fixed landmarks at plausible scale. Finish one bay or detail module, then replicate it consistently. Use grounded contact shadows, floor/wall material changes, actual wall depth, restrained practical fixtures, soft reflected or approximated bounce, and atmospheric separation only if motivated by the space. The ceiling is an architectural surface, not blank page background. Match floor/wall/ceiling junctions and converging perspective. Do not use a row of floating rectangular room thumbnails, isometric boxes, or generic glowing panels as the environment when an inhabited room is requested. Avoid dark voids, unlit missing geometry, clipped ceiling panels and the model's outer slab perimeter.

**Select rendering freedom per state, not per project.** A fixed corridor shot with selectable wall-mounted cards may use a carefully composed real 3D render as a plate (route B/C if proven, or an authored raster render using verified available tools). A seat inspector, walkable environment or arbitrary free-look view needs actual live geometry. A hybrid is valid: a rendered architectural background plus registered interactive surfaces in the entrance; the existing live room behind a motivated transition. Do not fake free movement by stretching a still. If using a plate, maintain its projection and crop contract: normalized or world anchors, reference image dimensions, fit mode, crop/scroll transform, and visible target bounds. On resize, compute the actual image rectangle (including cover offsets) before positioning doors, posters and hit targets; use the same rectangle for drawing and picking. Test the extremes of pan/scroll and mobile aspect. If the architecture and a card cannot be aligned reliably, simplify to a legible direct selector instead of pretending they share 3D coordinates.

**Reusable spaces have a contract.** Keep the approved room asset, geometry units, material roles, camera definitions, lighting and pick IDs in a component independent of entrance navigation. Where several rooms truly differ, use a manifest per room rather than rotating a single inventory under different names. Preload only the selected destination or a small shared geometry pool; no expensive hidden rendering loop. Retain the accessible workflow in both fixed and live stages. Disclose the plate/live distinction in the delivery note when it matters, not as UI filler.

### 3. Elevated views: coverage and enclosure must pass together

An overview is a viewpoint in the same world, not a license to expose its exterior. Tune camera height, target, distance, pitch and lens as a coupled system; do not increase height in isolation until it crosses or scrapes the ceiling. Compute the camera's clearance envelope along the complete animation, including local motion effects, and check frustum rays at the widest and narrowest aspect. Use near/far planes appropriate to actual scale; do not try to repair a missing ceiling by globally disabling face culling, increasing far distance or painting a dark rectangle. Inspect normals/winding, material visibility, near-plane clipping, viewport/canvas bounds and overlay masks separately.

For an overview whose job is inventory, start with a credible elevated interior position. Compare at least two nearby compositions: a wider/higher angle that shows more targets and a slightly lower angle that preserves architecture. Check actual projected screen/aisles/first and last rows or equivalent landmarks. Prefer a view that keeps the target population recognizable and the enclosing ceiling/walls continuous, even if a direct map supplies the few obscured targets. At phone aspect, recompute projection, do not stretch a desktop render or crop away all depth cues. Keep the selected object findable after returning from detail. Save the best accepted pose as a regression baseline; future upstream additions must not silently overwrite it.

**Black-region triage:** compare the approved frame with the new frame at matched aspect, exposure and camera. Identify whether the new black area is an intended dark material, missing geometry, camera outside enclosure, clipping, a renderer clear color, wrong canvas size, an unready frame or a DOM overlay. Fix the actual cause. Restore the best known camera/geometry if the more extreme composition fails. Do not count more visible seats as a pass if the room now looks roofless.

### 4. Continuous camera choreography and intentional local motion

When moving between spatial viewpoints, animate position, orientation and lens together. Use one trajectory and one clock; avoid a lift → stop → lateral move → stop → drop sequence with independently eased segments unless stopping at each point is a real part of the experience. The camera can arc up and over obstacles, but simultaneous translation and elevation usually read as one purposeful movement. Derive duration from travel distance and rotation (bounded to keep small moves responsive and long moves comfortable). Use a collision-checked spline or a smooth clearance envelope, not an unchecked straight interpolation through chairs, walls, displays or floors.

An illustrative zero-velocity endpoint score for a simple, already clearance-checked arc:
```js
const unit = t => Math.min(1, Math.max(0, t));
const blend = (a, b, t) => a + (b-a)*t;
function arcPose(a, b, elapsed, duration, lift) {
  const t = unit(elapsed / Math.max(1, duration));
  const e = t*t*t*(10 + t*(-15 + 6*t)); // smootherstep, not three separate stages
  return {
    position: a.position.map((x,i) => blend(x,b.position[i],e)
      + (i===1 ? lift*Math.sin(Math.PI*e) : 0)),
    lens: blend(a.lens,b.lens,e),
    progress: e
  };
}
```
Here Y is up. The caller supplies valid orientations (shortest-path quaternion interpolation for free orientation, or correctly unwrapped angles for constrained yaw), the exact destination at completion, and a lift compatible with ceiling and obstacles. This is a motion primitive, not a collision solver or a promise that this path fits every room. Sample the full swept path with a clearance radius and repair it before use. For constrained viewpoint trajectories with direction changes, use tangent-continuous curves; use an arc-length estimate if parametric speed is visibly uneven. A quaternion shortest path is appropriate for a camera but not for an authored 360° object revolution: that requires explicit winding.

On rapid retarget, sample the current painted pose before canceling, not the old start or end. If preserving position alone produces a visible velocity break, carry the measured velocity/tangent into the new spline with bounded acceleration; a restart from rest is not necessarily a smooth interruption. Cancel stale completion callbacks with an animation identity or epoch. On look input, cancel decorative local movement and smoothly settle from the current pose; do not make the visitor fight a demo or reset to a previous anchor before translating. Keep camera animation and booking/selection state independent. Use one scheduler to invalidate on input, resize, active movement and material changes; stop when still.

**Local demonstration is different from navigation.** Default to explicit opt-in for motion that displaces the visitor's viewpoint. If the brief explicitly asks for an automatic arrival demonstration (e.g. a motion-enabled chair), make it predictable before selection using a concise visible cue where useful, trigger it once after the correct arrival completes, keep it brief and bounded around the exact eye pose, and cancel on look, new selection, return, Escape where appropriate, visibility loss or reduced-motion change. Do not trigger on hover, focus, ordinary seats, repeated repaint or a stale arrival callback. Do not auto-replay when reopening an unrelated panel; define whether a deliberate new arrival replays it. Prefer a smooth envelope that begins and ends at zero displacement and velocity. For people who prefer reduced motion or decline movement, show the exact resting pose and retain all functionality. Never remove an explicitly requested opt-in in favor of automatic motion without a changed brief.

### 5. Reversible shared-object motion: detach, inspect, dock

Use this for a selected card, poster, album, tile, product or artwork that expands into a focus view. The interaction should look like the same physical or editorial object leaving its origin, not a modal that materializes over a vanished thumbnail. Preserve the source slot's layout and input semantics; hide only the duplicate visual during the flight. Blur/dim the background progressively when a deliberate focus mode earns it, rather than blurring the whole scene at rest or applying heavy blur to the moving subject.

**Docking contract.** Define the source and destination in one coordinate system, including center, width, height, rotation, perspective, transform origin, border radius, content crop, padding, typography and visible artwork. A bounding rectangle alone does not describe a tilted or perspective-distorted object. If the origin is transformed in 3D, use its actual projected corners or a common world-space transform and camera; for a flat DOM source a measured rect is enough. Preserve the same artwork crop and aspect at the docking endpoint. Do not apply an independent rotate/translate on the source's parent that the flying object cannot reproduce.

Use a stable semantic source plus one moving presentation layer. For a poster that becomes a detail card, make the artwork the shared surface; introduce the showtime buttons and details as the object arrives. Where the compact and expanded faces have different typography/layout, use a registered inert compact visual or the same responsive artwork face; crossfade compact/expanded content while the object is already moving. The last moving frame must exactly match the compact artwork and crop, not a shrunken expanded UI. Visual clones must be inert, aria-hidden, pointer-events none, and not duplicate IDs or SVG resource IDs. Prefer a purpose-built shared visual component over copying a long list of computed styles; cloning is a bounded fallback, not a default architecture.

**Full revolutions require explicit phase.** A 360° turn ends at the same visual orientation as 0°, but it is not a 0° animation. Animate a scalar unwrapped angle (0 → 2π) or explicit matching transform functions/keyframes that pass through 180°; compose translation, depth, yaw and scale in consistent order with one transform origin and one perspective. Do not infer winding from a final CSS matrix or a shortest-path quaternion; both can erase the revolution. For a physical card, provide an authored back face and a believable thin edge when visible, with backface culling or tested face compositing. Do not show mirrored front text, two faces at once, a blank hole at edge-on or a sudden substitution of art. Keep controls readable and usable in the settled front view; during a flip, preserve a stable close/escape route and do not expose visually hidden buttons as hit targets.

**One timeline owns opening and closing.** Use a single normalized progress `p`: 0 = perfectly docked compact state; 1 = settled expanded state. Translation, depth, rotation, scale, artwork/crop handoff, backdrop strength and detail reveal are functions of `p` (or of the same keyframe time). For a requested full-turn opening, closing retraces `1 → 0` including the full inverse turn, not merely scaling a matrix back to the origin. For an interrupted opening, reverse from its current progress; never replay from either endpoint. If an intentional alternative closing choreography is requested, it still needs its own exact docking endpoint and interruption rules.

A small implementation pattern (the caller supplies scene-specific positions, sizes, visual and semantic handlers):
```js
const at = (a,b,t) => a+(b-a)*t;
const ease = t => t*t*(3-2*t);
function sharedPose(p, source, dest, turns=1) {
  p = Math.min(1, Math.max(0,p));
  const e = ease(p);
  return {
    x: at(source.x,dest.x,e), y: at(source.y,dest.y,e),
    scaleX: at(source.scaleX,dest.scaleX,e),
    scaleY: at(source.scaleY,dest.scaleY,e),
    depth: Math.sin(Math.PI*e)*dest.travelDepth,
    yaw: at(source.yaw,dest.yaw+turns*2*Math.PI,e),
    backdrop: e, compactAlpha: 1-ease(Math.min(1,p/.28))
  };
}
```
This is a normalized score, not a generic renderer: source and destination coordinates are expressed in the same parent, yaw is radians, and `turns=1` is an example for an explicitly requested revolution. For a compact rectangle with unchanged artwork use uniform scale if possible; otherwise manage outer layout separately to avoid stretching text. Sample a curve rather than force every motion to use the same easing. A persistent WAAPI animation with matching transform-function lists can also play/reverse the same keyframes; preserve its `currentTime` and playback direction or render an equivalent score. Do not replace it with a matrix-to-matrix close interpolation. A closed pose must have no residual depth, perspective offset, scale or rotated content.

**Commit the endpoint before swapping ownership.** Keep the origin visually hidden but layout-present until the moving visual has painted the matching final pose. Compare the four projected artwork corners, crop and visual dimensions; then switch visibility atomically and remove the clone/animation. No intermediate frame should show a blank slot, a double poster or a card with a slightly different perspective. Keep the source slot stable during animation; if resize, zoom, orientation change or scroll makes the geometry stale, remeasure and rebase from the current painted pose, or settle to a valid endpoint. Never dock to stale coordinates. Restore focus and scroll without an extra bounce. Reduced motion skips the flight and immediately updates visibility/focus; changing the preference mid-flight must settle the intended state and clean up.

**Useful timing, not a formula:** a compact UI response may take 120–240 ms; a large shared-object flight may deserve 550–1100 ms depending on distance, turn and readability. Synchronize background blur and UI reveal to the object rather than chaining separate delays. Verify actual first, side-on, back, front, pre-dock and post-dock frames; a successful `finished` promise proves time completion, not visual registration.

### 6. Pass through a surface into the next scene without a cut

If the destination actually displays the same artwork in another aspect, prefer the registered master/window-opening technique in RC.26 §8–9 over independent portrait/wide compositions and crossfades. It supplements, not replaces, the docking and readiness checks below.

A transition from event card to venue, product to configurator, exhibit to gallery or map to interior needs one visual continuation. If a real continuous camera path between spaces exists, use it. If the spaces are separate renderers or the card is a physical proxy, use a motivated portal-like compositing handoff: the selected artwork or opening grows toward the viewer, the destination appears behind it, and the surface clears the frame as the next scene settles. Do not claim a literal continuous world where there is only a registered compositing transition.

- Resolve the destination ID, data, camera, viewport, and visible controls before starting the handoff. Prepare the renderer or a valid fallback behind the outgoing surface, at its actual destination size. Draw at least one successful frame before revealing it when possible; a mounted canvas with zero dimensions is not ready. Keep a bounded fallback path on load failure. Never expose the renderer's clear color or a placeholder black frame while the outgoing surface has already disappeared.
- Sample the moving card's actual transform and opacity **before** canceling its animation, or finish the current shot intentionally if that is the designed handoff. Sampling after cancellation can silently reset it to the expanded pose. A click while the card is still spinning must either transition continuously from that pose or be explicitly unavailable until the front is ready, with close/escape still working.
- Choose a focal point on the shared artwork, not the center of a container that includes a footer, and compute the scale needed to cover the real viewport with margin. Keep image aspect, frame orientation, content and focal point continuous. A large card may occlude the scene as its edges leave the viewport; dissolve during that motivated occlusion rather than cutting to black. Do not scale an already clipped canvas past its bounds and mistake CSS background for architecture. Keep the destination's accepted ceiling, material and geometry framing intact.
- Drive outgoing plate, scrim, moving card, destination and interface reveal from one transition score. Overlap visible layers: keep the old surface opaque until the destination is ready, then reveal the new scene under the expanding surface. Stage title/controls with a subtle synchronized fade/translation rather than abrupt insertion. Avoid dual interactive layers; the old and visual-only surfaces are inert and the next state takes focus when it is usable. If a slow device cannot overlap expensive renderers, use the valid poster/map and a simple dissolve.
- Provide the reverse journey: preserve the parent position and originating selection; if the route is explicitly meant to retrace a portal, reverse its registered path. A calmer return dissolve is acceptable when no shared reverse surface was promised, but not a hard cut. Browser history, Escape, back and direct return should resolve the same logical exit. Cancel/ignore stale transitions, guard double clicks, and never lose a cart because a portal is canceled. A pending route must not mutate the wrong session on later completion.

### 7. Dense spatial targets: identity, contrast, restraint

For labels riding on scene entities and controlled reveal after camera travel, also apply RC.27 §2.

Define object type, availability, current preview, committed selection, hover and keyboard focus as distinct states. Maintain a small precedence table (e.g. unavailable cannot be committed; committed outranks available; preview is independent). The identity of an item is never a decorative status icon. In a numbered/lettered selector keep the number visible in available, special, previewed, occupied and selected states. Prefer a short persistent ID with an integrated color/tone shift and a subtle secondary cue. If a special type occupies a coherent zone, communicate the zone and legend rather than replacing every number with a motion/special icon. For individually mixed types, use a small redundant cue or explicit accessible text; do not require remembering a color. Avoid multi-icon clusters on every repeated item.

**Subtle does not mean invisible.** Occupied/disabled targets should recede in luminance/chroma while retaining recognizable identity and an unmistakable non-color cue, such as a fine strike-through, dimmed symbol or short status. A strike-through is not an obscuring slash; use controlled thickness and opacity at the actual rendered font size. Selected/committed targets must stand out more clearly than hovered, previewed or merely available targets. Compare all states side by side on the actual scene and compact map; test against light spill, shadow and the worst projected size. Distinguish available and occupied by more than hue. Keep sufficient contrast for active text/control cues and focus; inactive labels still need to be intelligible where they convey inventory. Expose full row/number, type, availability, price and preview/commit semantics to assistive technology at the point of use.

Use smaller projected visual indicators where they preserve the subject, but do not shrink their hit targets in the same proportion. Resolve overlap with projection and depth; if densely packed, keep a reliable map/semantic selector. Never hide selected state solely because a nearby marker won a collision test: maintain a material cue or persistent map indication. Provide a visible non-perimeter keyboard cue distinct from all material states. Test actual pointer hits, disabled items, selected neighbors, and mobile after camera movement.

**Integrated wayfinding, only if it earns its place.** For architectural labels (rows, aisle directions, floor/zone IDs), compare the legible map alone with an in-world label pass. If the world-space label is necessary, use one consistent system anchored to visible risers, signs or fixtures, with proper depth/occlusion, sufficient projected height and no z-fighting. A flat floor glyph at a steep grazing angle, tiny pixel-block geometry or uneven perspective can look worse than no label. Inspect every label in the main view at actual size, not just the nearest one. If labels are optional and the direct map plus preview already identify the location, remove failed labels and their geometry entirely, rather than adding more brightness or crude extrusions. If required, move them to a readable surface or accessible overlay. Preserve functional wayfinding; do not interpret this as a blanket ban on row labels.

**Legend and checkout trim.** Place a compact but readable legend near the selection map; use explicit swatches and plain names, prioritize the actual state distinction and keep it one horizontal row on widths where it fits. Increase sample/label contrast before adding decorative icons. Wrap deliberately or use a two-row compact layout at narrow widths rather than clipping or making type too small. In the order panel, one heading plus useful count/empty state is enough; avoid "0 items" and "nothing yet" saying the same thing. Keep actionable selection details, totals, remove/next actions and the simulated-transaction disclosure. Reapply the subtraction check to empty, one-item, multi-item, review and confirmation views, not only the opening.

### 8. Make the object's own material communicate selection

When an object is the dominant interactive surface, prefer a material-integrated state change over a larger floating badge, outline or halo. In the cinema case the selected upholstery becomes warm gold; the transferable rule is **the selected object itself carries the state**. This is appropriate for an explicit interactive visualization, not a reason to misrepresent a purchasable item's actual finish, a medical/anatomical color, or the appearance of a physical venue. When literal appearance matters, use a clearly distinct selection overlay or localized UI cue instead. Gold is a case-specific accent, not the default palette.

Keep stable object IDs and material slots. Define a reversible visual-state scalar per object, distinct from commitment and preview. Blend the relevant base/albedo or intentional state tint while preserving normals, texture modulation, lighting, roughness, shadows, contact and meaningful material differences. A gold-colored fabric should still read as fabric, not a shiny metal replacement. Use linear-light mixing in a color-managed renderer, with the intended display conversion applied once; distinguish color data from scalar maps. If the underlying light is baked into base color, do not tint a fully colored beauty map and claim physical relighting; use a valid separate lighting representation or a clearly labeled visualization approximation. Use per-object/instance uniforms or attributes, a palette/state texture, or isolated materials; never mutate a shared material and accidentally recolor every repeated object. For larger inventories avoid one new material or a giant uniform array per object without measuring hardware limits.

Illustrative reversible state interpolation (normalized scalar, the renderer owns the actual material color and color-space conversion):
```js
function stateAt(track, now) {
  const t = Math.min(1,Math.max(0,(now-track.start)/Math.max(1,track.duration)));
  return track.from+(track.to-track.from)*(t*t*(3-2*t));
}
function retarget(track, target, now, reduced=false) {
  const from = stateAt(track,now); // sample current state before replacing it
  return {from: reduced?target:from, to:target, start:now, duration:reduced?0:420};
}
```
Initialize tracks at the actual state; on a new session seed from that session's committed choices immediately rather than animating old choices into the new inventory. Retarget only changed IDs; independent objects need not restart each other's fades. Update the semantic map and cart immediately, while the rendered color catches up. Sample and draw until the exact endpoint, then stop invalidating. Removal reverses to the original per-object color, not a generic default. Rapid add/remove/add must settle to the latest command. Reduced motion snaps to the same final tint. Preserve a redundant textual/shape state indicator and accessible status; material color alone does not satisfy identification.

Test three affected objects and at least one unaffected neighbor in the same lighting, mid-transition, fully selected, deselected and reselected. Check the requested view scope: if a tint is meant only for overview, decide how it behaves in detail and do not accidentally imply a different physical finish. Revisit after switching context, renderer failure and return; map and material must resolve to the same commitment.

### 9. One first-delivery gate for the complete journey

Before shipping a substantial spatial or cinematic multi-state project, execute the smallest applicable matrix below on the **final packaged entry point**. These are conditional acceptance gates, not new visible interface features. Existing single-object or simple utility checks remain applicable; do not spend time manufacturing unrelated screens to satisfy this matrix.

| Gate | Evidence to inspect | Repair if it fails |
| --- | --- | --- |
| Establishing environment | Actual opening frame; architecture continues outside viewport; fixed plate registered at desktop and mobile pan extremes | Correct geometry/projection/crop before animation |
| Enclosure / overview | First and last target groups, actual ceiling and walls, baseline camera at equivalent aspect, no clear-color gap | Restore valid pose, fix frustum/geometry, keep direct map |
| Camera path | Near-corner, center, far/side sightlines; midpoint and arrival; retarget during travel; sampled clearance | Continuous collision-safe path, correct anchors and lens |
| Shared object | Origin, early detachment, edge-on, back, expanded, reverse, last moving frame and next stable frame | Match source/destination transforms and content, retain one reversible score |
| Dock registration | Compare all visible artwork corners and crop immediately before/after swapping visual ownership; focus returns to same source | Remeasure, rebase, remove inconsistent CSS/perspective; target subpixel or visually imperceptible error at the tested size |
| Destination handoff | Actual outgoing, maximum cover, first destination pixels and settled frame; test unready/failed renderer | Prepare/draw destination or valid fallback before clearing old layer |
| Dense targets | Available/occupied/preview/committed/focus in scene and map; visible IDs and legend; actual mouse and touch activation | Fix contrast/identity, geometry/hit region and optional label clutter |
| Surface state | Mid-tint, settled, removal, rapid reversal, neighboring object unchanged, restored session | Isolate IDs/materials; sample current state and stop at latest target |
| State & review | Two committed items, different preview, overview, parent return, switch contexts twice, review and simulated confirm | Separate state keys, revalidate, retain correct order and totals |
| Accessibility / cancellation | Keyboard-only, Escape, focus restoration, reduced motion including mid-flight preference change, failed graphics and rapid tap | Preserve direct workflow; settle/cancel correctly; no inaccessible duplicate controls |

Use actual input coordinates and a real browser when available. Capture intermediate frames around the failure-prone seams, not merely at rest or via scripted callback assertions. For a rendered plate/live hybrid, inspect the real plate and destination separately and during their handoff. Compare the first and last frames of a docking exchange at the same viewport and device pixel ratio. On desktop and a short phone, test resize or rotation during detail, closing at partial progress, choosing a destination during opening if allowed, fast return and reopen, and repeated material changes. Check reduced motion and fallback in the exact same order flow. Check real render performance if available; a mock GPU can validate logic but cannot establish shader correctness, visual continuity, collision-free rendered motion or frame rate.

**Prioritize the repair budget.** First ensure the complete journey can be completed and no state is lost; second fix spatial framing, surface/material legibility and correct picking; third fix trajectory, docking and handoffs; finally delete redundant chrome and tune polish. When a new feature is added upstream or downstream, replay the previously accepted downstream path at matched geometry and viewport. Preserve the strongest previous output; do not accept a new corridor at the price of a broken auditorium, or a new modal at the price of a worse return. Do not claim first-pass parity with a prior result until a fresh build is actually compared. Report untested gates rather than turning this checklist into a certificate.


### Case-derived learning record: NOCTURNE R1 → R5 (not a reusable layout)

This record documents the reason for the RC.25 gates. The cinema is a regression case, not a compulsory aesthetic or feature set. The observations below come from the successive HTML sources and the user's feedback; the visual outcomes of the earlier iterations were reported in their delivery notes, not independently reproduced during this Markdown revision.

| Iteration / observed change | General lesson / corresponding RC.25 gate |
| --- | --- |
| R1: enclosed auditorium, shared geometry for overview and seated eye anchors, stepped rows, screen, picking and direct map, preview separate from order, mock checkout and fallback. | Establish the invariant and minimum complete task before expanding scope (§1–3, §9). Preserve exact spatial correspondence and a functional non-3D path. |
| R1 → R2: elevated overview from 7.40 m to 7.78 m and adjusted target. | Tune height with aim, FOV, room clearance and target coverage, not a fixed height rule (§3). |
| R1 → R2: three independently eased lift/traverse/drop phases replaced by a common smootherstep time parameter, a small sinusoidal travel lift and distance-dependent duration. | Move all relevant camera channels on a continuous path; validate actual clearance, retargeting and velocity (§4). |
| R1 → R2: availability contrast increased; number retained instead of an occupied, selected or motion glyph replacing it; motion type indicated by grouping and visual treatment. | Identity is persistent; type and state are independent; use contrast plus a redundant cue (§7). |
| R1 → R2: compact legend enlarged and made a horizontal row; duplicate empty-order text removed; checkout dialog entrance and exit animated; mobile scroll brought controls into reach. | Design empty and transient states, not just hero; no clipped legend or abrupt exit; keep controls reachable without duplicate copy (§6–7, §9). |
| R1 → R2: separate motion demo button replaced on request with a bounded 2.6-second arrival motion, with cancellation/reduced-motion logic. | Avoid redundant triggers when a demo is explicitly requested on arrival; preserve predictability and motion accessibility (§4). |
| R2 → R3: added film/session selection before room inspection, compact posters with times, expanded cards, animated entry/return and per-session saved orders; retained previous room renderer. | Design connected states and composite inventory keys before adding new views; make a new upstream layer call the old downstream contract (§1, §5–6). |
| R2 → R3: more elevated camera at 8.04 m, smaller marker decorations and finer occupied strike-through; row glyphs added in center aisle; stronger requested selected contrast. | Inspect projected text and coverage without sacrificing the room; test every repeated label, avoid redundant or illegible decoration; separate selection priority from hover (§3, §7). |
| R3 → R4: user rejected miniature-like opening. Plan-style room graphics replaced by a corridor composition with a separately embedded JPEG architectural render, registered poster/door positions and horizontal navigation. | Select an inhabited establishing view when discovery is spatial; route fixed and freely navigable parts independently, register overlays to the plate (§2). |
| R3 → R4: user reported a black upper region in auditorium; original 7.78 m overview pose restored, row glyph size/position revised. | Preserve the accepted enclosure and camera baseline; investigate clipping/void rather than continually raising the camera; optional labels must pass at all distances (§3, §7). |
| R3 → R4: explicit 0° → 180° → 360° rotation and front/back faces, with a longer overlapping artwork zoom and destination reveal. | A revolution needs an unwrapped angle; a portal is a coordinated handoff, not independent cuts (§5–6). |
| R4 → R5: a full close after settled opening previously used a separate matrix-to-origin transition; R5 uses shared `filmFrames()` and reverse playback, with a registered compact dock face to match original typography and size. | Match both content and transforms at docking, preserve the same motion in reverse even after settling, not only during interrupted opening (§5). |
| R4 → R5: user rejected floor row labels after two attempts; geometry removed, map identification retained. | Subtract optional failed features rather than repeatedly exaggerating them; mandatory wayfinding still needs a readable alternative (§7). |
| R4 → R5: committed selection changes the actual upholstery to warm gold, using per-seat scalar interpolation, a vertex material tint and render invalidation until settled; original fabric returns on removal. | Put state on the subject when appropriate; separate logical selection from visual interpolation, preserve material detail and neighbor isolation (§8). |

**Do not freeze implementation compromises into the skill.** R5 is a user-approved visual direction, not a certified production implementation. Static source review exposes additional risks that the general gates are intended to prevent:

- The corridor is a fixed embedded raster with HTML hit surfaces, not a navigable 3D building. It is valid for its bounded interaction but must not be described as a continuous live model. The room layout is reused across sessions; distinct physical rooms would need distinct contracts.
- The camera arc primitive does not itself prove collision clearance, and retargeting from position without velocity can still produce a perceptible speed discontinuity. Validate the path before claiming physical continuity.
- `enterAuditorium()` in R4/R5 can call `stopFeature()` before reading the transform if the feature animation is running. This risks losing the actual in-flight pose. Sample first or gate destination input until the settled face is usable. The new portal gate explicitly addresses this order.
- The R5 compact docking copy captures computed styles and geometry at construction time; a resize, zoom or changed scroll position may invalidate them. Prefer a shared presentation component and remeasure/rebase on viewport changes; validate the final visual frame rather than treating animation completion as registration proof.
- The R5 tint uses a fixed `uGold[80]` vertex uniform array, material numbers tied to this layout and a shared interpolation clock. Generalize through stable IDs, independently retargeted state and a measured renderer capacity; do not blindly scale that array to arbitrary inventory or assume color-space fidelity.
- The user asked for stronger selected contrast and subtle cues, not arbitrary tiny targets, color-only semantics, a gold default theme or an always-on automatic camera effect. Keep logical preview, commitment and availability distinct and verify keyboard/touch/reduced motion.
- Prior delivery notes distinguished Mesa-rendered views and browser/mock state tests from live WebGL on the user's GPU. Keep that evidence distinction. This Markdown revision has not executed a fresh site benchmark, replayed the animations, or measured cross-device performance.

**Transfer test for the next fresh generation (do not ship as site content):** use the same brief and model for RC.24 versus RC.25 with no previous HTML, compare the full journey and test the docking/ceiling/selection regressions rather than only the opening. Then try at least two unlike cases: (1) an architectural gallery or showroom with spatially registered detail cards and a return; (2) a configurator with repeated selectable physical objects, independent appearance/commit states and no required full rotation. A third ordinary utility brief should remain simple and should not inherit cinematic overhead. Record task completion, visual defects, actual input/focus behavior and number of revision cycles, not merely a subjective score or word count. Claim improved first-pass quality only after observing those results.


## RC.26 | Integrated journeys, continuous scroll and registered artwork

Use this module for a site in which a browsable collection becomes a spatial scene, a scroll-driven environment has direct navigation, a floating index also inspects the current item, one artwork moves between differently shaped surfaces, or neighboring sections need a coordinated visual boundary. Apply only the relevant subsections. A conventional catalogue, editorial archive or operational queue should remain conventional when it is faster and clearer. A cinematic front end must not be a second, less convenient route to the real task. The RC.25 scene, state, reversibility and rendering contracts continue to apply.

### 1. Integrate the expressive experience into the useful journey

**The experience must earn its place in the primary task.** Before building, draw the shortest normal visitor path from discovery to a meaningful decision and completion. Identify the action a visitor is most likely to choose (a film, product, exhibit, date, available slot, etc.). Put the strongest useful interaction on that path. If a spatial scene is intended to be the catalogue, make it the catalogue: attach the actual item controls and metadata to it and provide a compact direct index. Do not build a conventional catalogue that accomplishes the same task and a separate decorative "Explore" route that most visitors can ignore, unless the brief explicitly wants both distinct routes or the alternative adds a measurable benefit. Do not force users through spectacle to get to availability or checkout. Conversely, do not delete a requested quick route or a necessary non-3D fallback simply to increase immersion. If a later brief changes the information architecture, preserve the original primary task through the new architecture and update the old navigation, not just its labels.

- Treat homepage, discovery, inspection, decision, downstream application, and return as one flow, with explicit entry/exit contracts. A working downstream inspector is a component, not something to rebuild when adding a homepage. Preserve the accepted scene, camera, picker, accessibility, prices, inventory, selection visualization, transaction semantics and fallback unless the change requires a specific revision. Validate the old path at matched geometry and viewport. Add only the integration adapter (e.g. contextual artwork, event key, return origin) that is necessary.
- A hero establishes the subject and a clear route to the collection. The collection should contain the actual decision; opening a card should not merely route to a different copy of the same collection. Keep additional time/variant and detail controls at the point of decision, with a direct alternative where appropriate. A spatial route and a quick route may share the same inspector, but neither should have a separate inventory or stale copy of the cart.
- Define navigation state, inspected item, committed choices, visual position, disclosure state and animation state separately. A date/filter change is not a new visual selection, scrolling is not an order, an auto-advancing hero is not a committed item, and hiding an island does not clear the cart. Use explicit allowed transitions (e.g. browse → inspect → entering → downstream → returning → browse). Let an animation completion change presentation only for its current transition token; never let it commit a stale business decision.
- Save the return origin as a semantic record, not just a pixel: `{originRoute, itemId, filterKey, anchorId, localProgress, scrollOffset, focusId, disclosureOpen}`. Store only relevant fields, capture before locking or replacing layout, and keep the source slot mounted where practical. On return restore filter and data first, then layout and anchored position, then focus with `preventScroll` after the destination is ready. If the original control no longer exists, choose the nearest valid logical item or section heading. Pixel offsets are a useful cache, not sufficient after resize, changed data or orientation. Keep return to parent distinct from return to overview inside an inspector. Handle Escape, explicit Back and browser navigation according to the site's actual route/history contract; do not create a history entry for every intermediate scroll frame. Avoid history changes for purely visual state unless needed.
- Keep one normalized collection: stable entity IDs, metadata, asset references, ordering, variant/availability records and dates. Derive hero, list, cards, inspector, active index, screen texture, accessibility labels and booking from that data, not independent hardcoded arrays or parsed display labels. A screening/appointment/variant needs an immutable unique key, scoped to the real availability context; store date-only values without accidental UTC-day shifts, show the relevant local date/time, sort and validate availability. If generating fictional schedules, check duplicate slot IDs, overlaps in a real shared room/resource, missing artwork and invalid options; do not infer a director from prose if an explicit field is needed. Save, restore and validate selection by context key. A renderer may reuse a shared physical layout for equivalent rooms; no false claim that it models every distinct venue.
- Avoid a beautiful but idle screen: the expected route must be discoverable on touch and keyboard without discovering a hidden gesture. Keep the selection index available alongside the scene, and offer an ordinary semantic list when sticky/3D is unsupported. No duplicate visible copy of the same grid merely to claim accessibility; the direct controls can be the real index. No deceptive real transaction in a fixture.

Private contract to write for a substantial journey (a few lines, not visitor copy): primary route and optional paths; state and inventory keys; one stable visual per transition; owning scroll container; direct alternative; preserved downstream contracts; focus/return target; worst phone state. If time is limited, complete that useful path and one strong motion interaction first.

### 2. One continuous world, not a slideshow of places

A corridor, showroom, gallery, route or other navigable collection should communicate travel through a persistent environment. Changing a row of image URLs at each index is a slideshow, even if the switch is crossfaded. For requested spatial travel define one world axis/path, stable world transforms for all item bays, consistent camera position and projection, and anchors for architecture, floor, ceiling, signage, fixtures, entrances and selection surfaces. A visitor should recognize the previous and next landmarks in a middle frame; they should move in the direction and at the relative speed implied by the camera. Keep geometry continuous before, during and after each group boundary. Never use unrelated scroll-replacement photographs to imply physically consistent translation.

Choose rendering per freedom as in RC.23/25. For actual arbitrary navigation use real 3D; for a constrained lateral journey a single registered hybrid (CSS perspective planes/geometry plus procedural floor/ceiling projection or bounded rendered plates) may be sufficient. In a hybrid, use the same camera axis, eye line, focal length, depth and viewport crop for every layer, including pick regions. Perspective rails/floor/ceiling and repeated bays should share their vanishing geometry, not move with an independent looping background. Do not call a hybrid an unrestricted real-time building. Fixed art may supply material/detail, not substitute for moving landmarks. Verify that first, middle, last and between-bay poses show no repeated seams, floating doors, perspective jumps, uncovered background or incorrect occlusion. If a proxy cannot support a plausible viewpoint, constrain that viewpoint or switch to a clear direct catalogue.

**Separate the opening from the discovery environment.** The homepage does not need the exact same architectural render repeated behind the headline and later behind the scene. Establish distinct art direction and a common palette/material/light language; let the second environment be a deliberate reveal. For a dark editorial opening, a restrained solid field with a few broad, positioned pools of light, gradient falloff and a subtle grounding shadow can let the actual object carry the composition. Aim light toward the hero subject rather than adding generic multicolor blobs, neon bloom or heavy particles. Inspect at actual contrast, especially bright light under text. Keep no-motion and mobile frames equally intentional. This is an option, not a requirement for all hero backgrounds.

For a repeated spatial collection, choose a useful viewing window and a scale at which art and controls can be read. Mount only a bounded number of complex active items if necessary, but pre-position adjacent geometry and preserve IDs/anchors so entering or leaving the window cannot pop. Explicit next/previous and direct item buttons should move the same world to the requested item, not trigger an independent scene switch. If a requested three-item viewport becomes too dense at narrow widths, keep one readable main item and the accessible index rather than shrinking all targets. Keep the accepted room framing from RC.25 when entering the downstream scene.

### 3. Native scroll as input, one owner, all the way to the end

For a required bidirectional scroll journey, preserve native document or named container scrolling. Do not intercept global wheel/touch to maintain a virtual scroll coordinate, disable page scroll for the entire experience, replace movement with next/previous clicks, or snap the page to arbitrary offsets while a visitor is still scrolling. A bounded sticky stage is an acceptable way to map native scroll to a camera path if it fits the viewport and releases at both boundaries. Do not add an empty runway after the final state merely to make progress reach 1. Measure actual track height, stage height, sticky inset, maximum reachable scroll and visible safe area (including fixed header, safe-area insets and mobile browser chrome). Sticky ancestors with overflow/containment/transforms can alter the containing scrollport; diagnose computed styles and actual scrollTop, not just the CSS intention.

Define one primary scroll owner for each axis and zone. For a document journey use live `scrollY`/scrollingElement plus measured track geometry; for a nested reader use its `scrollTop`. Use passive scroll observation and one animation scheduler. Compute a raw continuous progress from the actual owner (the RC.25 sticky formula remains valid). Let the actual physical position be continuous; the rounded active item is a derived UI signal, not the transform driver. Do not round world translation to whole item indices or reset the scene origin as the index changes. Handle zero travel or one item with a stable state, not division by zero. Use measured item anchors when spacing is irregular; do not assume all galleries or timelines use equal widths.

**Input ownership audit, before hiding any scrollbar.** For the page, sticky stage, floating rail, expanded reader, filter rail, dialogue and downstream panel, record axis, real overflow, wheel/touch action, intended owner, and behavior at both edges. A child whose content genuinely needs independent scrolling must be able to consume its own relevant-axis input and release to the parent at its boundary when that is the intended UX. Do not apply `overscroll-behavior: contain/none`, `touch-action: none`, `overflow: hidden`, or `preventDefault()` indiscriminately. A modal may intentionally lock its background, not the active content. If a vertical wheel over a non-independent desktop directory is explicitly supposed to move the page, prefer a layout without a competing vertical scroller; only use a narrowly scoped wheel-routing exception if real input tests show it is needed. In that exception normalize delta mode, respect cancelability, Ctrl/pinch, horizontal gestures, nested editors/reader controls and boundaries; cancel only an event you actually forward, exactly once, and never trap a gesture when no destination can move. Touch and keyboard remain native. Do not generalize NOCTURNE's desktop forwarding listener to every rail.

Diagnose a stalled journey from evidence: (1) check the native owner changes under real wheel/trackpad/touch and keyboard; (2) compare raw progress with reachable scroll range; (3) inspect overlays and inert/lock classes after dialog close; (4) inspect nested scroll, overscroll behavior, axis and passive/non-passive listeners at the pointer location; (5) verify the scheduler restarts after idle and that a canceled callback cannot hold a nonzero frame token; (6) inspect active navigation tokens or magnetic thresholds that may be writing stale coordinates. Fix the root cause and reproduce the original input path, including repeated gestures over the rail and reversing at the last item. Do not mask it by increasing sensitivity or adding another listener to every scrollable node.

**Direct controls share this coordinate.** In ordinary motion, next/previous or a direct item link computes the scroll coordinate of its world anchor and requests native movement there. Keep the logical requested item separate from the nearest *drawn* item during travel; don't present a booking action for the wrong entity. A user gesture supersedes pending programmatic navigation; cancel the pending target/deferred open rather than forcing the visitor to the old destination. Do not write a new smooth `scrollTo` every animation frame. When arrival is approximate, use a bounded positional tolerance and actual progress rather than relying exclusively on timers or `scrollend`. Restore the source position on return without replaying the entire scroll journey. Preserve normalized anchor plus local offset on resize; measure after layout before deriving the new coordinate. If a viewport does not fit, or reduced motion is requested, use normal flow and direct selection without extra sticky runway, inertial travel or surprise scroll jumps. Provide a useful static scene and ordinary direct selection at every breakpoint.

### 4. Magnetic attention without scroll resistance

Use this only when a discrete object or viewing station has a natural visual center and the brief asks for gentle settling. Native scroll is still authoritative. Magnetism should pull the *displayed scene* slightly toward a nearby landmark, not consume the visitor's scroll deltas, capture them in a snap zone or prevent leaving the current item. It is a visual alignment aid, not a navigation requirement. Avoid hard rounding, `scroll-snap-type: mandatory` for a continuous cinematic passage, and independent per-index ease-in/ease-out camera segments. Fast scrolling should pass multiple items; slow scrolling should show every intermediate position; reversing must immediately change the direction of intent. Active selection hysteresis can avoid metadata chatter at the midpoint, but must not hold physical geometry at the old position.

Separate three values: actual raw scroll coordinate, target visual coordinate, painted coordinate. Use a monotone, bounded position mapping with modest strength while input is active. Near an anchor, optionally increase attraction after a short input-idle period, ramp its strength in and out smoothly rather than toggling between raw and rounded targets. Use a narrow smoothly tapered capture radius that reaches zero before the neighboring anchor; on new input cancel or quickly release any stale resting attraction. Use frame-rate-independent damping or a bounded critically damped spring and ensure the painted pose catches up exactly at stable endpoints. Time-based damping deliberately lags the raw position a little; don't claim deterministic equality of intermediate painted frames until settled. For a mechanically exact scrub where every input coordinate must map to an exact frame, do not add damping or magnetism unless requested.

Illustrative primitive for equally spaced anchors (units: one interval per item; elapsed time in ms). Values are gentle starting points, not mandatory style numbers. The caller supplies the actual scroll position, detects intentional input, computes a finite maximum, schedules while unsettled, and manages resize/reduced-motion/focus; this is not a full scroll controller.

```js
const unit26 = x => Math.max(0, Math.min(1, x));
const smooth26 = x => { const t = unit26(x); return t*t*(3-2*t); };
const follow26 = (from,to,dt,tau) => from+(to-from)*(1-Math.exp(-dt/tau));
function magneticStep(raw, current, idleAmount, idle, dt, max) {
  raw = Math.max(0,Math.min(max,raw));
  dt = Math.max(0,Math.min(50,dt));
  const a = 0.12; // |a| < 1 keeps the base mapping monotone
  const nearest = Math.round(raw);
  const proximity = smooth26((0.23-Math.abs(raw-nearest))/0.20);
  const goal = idle ? 1 : 0;
  let rest = follow26(idleAmount,goal,dt,idle ? 470 : 100);
  if (Math.abs(rest-goal)<0.003) rest=goal;
  const base = raw-a*Math.sin(2*Math.PI*raw)/(2*Math.PI);
  const target = Math.max(0,Math.min(max,base+(nearest-base)*proximity*rest*0.55));
  let value = follow26(current,target,dt,155);
  if(Math.abs(value-target)<0.0015) value=target;
  return {value,target,rest};
}
```

For this example the maximum is a nonnegative integer, with anchors at integer intervals. Base derivative is `1 - a cos(2πraw)` (strictly positive for `0 ≤ a < 1`); verify the complete blended mapping remains monotone for the chosen parameters and that no idle discontinuity or excessive lag is introduced. For uneven spacing normalize within adjacent anchors and map back to measured world coordinates. Avoid tuning toward a mathematically flat dead zone: a large strength such as 0.82 makes response near centers very weak. Compare a gentle version and an unmagnetized baseline, test slow input, fast input, small reverse steps and long idle near/between anchors. Measure catch-up and inspect real frames. Damping should not make direct navigation feel delayed; tune for the input method and physical span rather than simply increasing duration. An exact end anchor, not the timer, decides when the visible target is ready.

### 5. Floating collection index and expanding contextual island

Use a persistent compact index when a spatial scene hides much of a collection outside the current frame. The index is a navigation surface, not a decorative duplicate of the full catalogue. Keep stable item identities, readable titles and, when the visual asset helps identify the item, small registered thumbnails from the shared data. Use a short highlight that follows the actual active state without changing hit region. On mobile a bottom island or native horizontal rail can preserve the scene and thumb access; avoid covering the first useful target, primary controls, or all available height. Design collapsed, expanded, long-content, narrow-landscape and reduced-motion states together.

**Expand without losing the navigation.** The rail remains visible and operable while the adjacent/detail region expands. Keep an outer footprint or a deliberate anchored edge; animate the actual panel dimensions (e.g. grid-track disclosure / measured height), not the scale of text, and reveal inner content in the same score with a quiet translation/opacity. Avoid a sudden resize of the entire stage that changes the sticky range and causes a feedback loop. Reserve enough room, or isolate the overlay from track geometry; if it genuinely changes layout, remeasure and preserve the world anchor before repainting. Keep icon/rail hit areas stable. When changing items inside an open island, replace only the detail content, not the rail, date filter, active focus, or event handlers. Crossfade/translate an inert outgoing visual if needed; retain focus on the actual triggering control, not a newly mounted duplicate. Do not queue a long animation for every passing item during a fast scroll.

Detail hierarchy should be useful and concise: shared image, title, relevant author/director/maker, short actual description, meaningful availability/specification and the next action. Do not impose all fields on every object, fabricate ratings or add an unnecessary new CTA to every item. A visible action from an island must resolve the exact currently inspected entity and filter/context. If a direct item selection is still moving the scene, either open the selected semantic detail immediately and label/disable only a spatial action that requires arrival, or wait for the requested spatial origin before launching its registered card. Do not disable unrelated navigation until a decorative animation finishes.

**Synchronize automatic inspection with intentional navigation.** Maintain a `visualIndex` derived from painted position with hysteresis (or a clear nearest-anchor rule), a separate `requestedIndex` for a direct jump, and a `detailId` bound to the displayed metadata. Use a single arbiter to decide which owns detail at a given time: active direct request, ordinary scroll, or deliberate inspector. When scroll exploration is the actual purpose, reveal/update the details automatically when a new meaningful item is reached. Keep the user's rail selection immediately visible; scroll the rail minimally to keep the active item in view without moving the entire document (`scrollIntoView` may affect ancestors; prefer measuring and scrolling only the rail). Do not auto-focus changing cards during scroll or announce every item in an ARIA live region. For screen-reader use announce only intentional selection or a settled, user-relevant result. A deliberate dismissal suppresses automatic reopening for the same anchor until a real new selection/entry; do not close and reopen on each animation frame.

**Lifecycle at section boundaries.** Tie disclosure visibility to meaningful section entry/exit and not to a hardcoded page pixel. When returning from the browsing section to the hero, collapse contextual detail smoothly and clear only transient auto-open/request state. Retain the semantic selection, filter, carts and any intended scroll return record. On reentry use the correct current anchor and reopen only when it earns the interaction. Distinguish an automatic section exit from a modal return: do not close/restore the wrong state if a film/product inspector temporarily hides the document. If focus is inside content being collapsed, move it to a valid visible control or section heading before making it inert; do not auto-scroll the user back into the section. If focus is already elsewhere, leave it alone. Implement this lifecycle before any early return in the reduced-motion branch so the same logical behavior works without scroll animation. Honor `aria-expanded`, `aria-controls`, inert/hidden state, Escape where applicable, and avoid a modal focus trap for a non-modal island.

### 6. Invisible scrollbar styling and spatial edge compression

For a brief that explicitly requests hidden scrollbar chrome, or a tightly composed cinematic rail where visible bars distract and a clear equivalent cue exists, hide the *chrome*, not overflow. Native scrolling, tab traversal, keyboard arrows/Page keys as appropriate, wheel, trackpad and touch must remain functional. Do not set `overflow: hidden` to remove a bar from a region that needs scrolling; scope the style to intended ports (`scrollbar-width: none` and a local `::-webkit-scrollbar` fallback where needed). Preserve a perceivable means of discovering and reaching offscreen content: visible neighboring items, arrows, a lightweight progress cue, or natural cut-off edges. In long text, operational tables, forms, forced-colors environments or when users depend on dragging the scrollbar, favor native affordances unless an equally accessible alternative exists. Never strip the scrollbar from every site because one cinematic brief requests it. Do not invent extra overflow regions just to apply an effect.

A continuous edge treatment can combine a shallow mask/fade with progressive scale, axis compression and blur of the visual layer near the top/bottom (left/right for horizontal rails). It should look as if content continues beyond the surface; not like a hard wall or several items disappearing at once. Use live clipping geometry and true overflow, not item index, hover, fixed gradients regardless of scroll position, or global blur of the whole panel. The edge on a reached boundary should lose its fade; only the edge with additional content beyond it should show the cue. For a port without overflow, remove the entire effect. Do not obscure the selected item, readable text, focus or a purchase control. An aesthetic vignette alone does not establish scroll continuity.

Implementation contract:
- Define a stable untransformed measurement/hit wrapper per item and an independent visual child. Measure the wrapper relative to the clipping viewport, including client border/padding and the actual scroll axis; do not measure the scaled child and feed its changed rect back into the next scale (self-referential oscillation). Animate only the child, with pointer-events none for decorative copies. Preserve layout, scroll extent and actual target area. Avoid applying edge scale to a projected transform or shared motion transform that needs independent composition. Separate wrappers or combine via CSS variables.
- Calculate the leading/trailing available travel from actual `scrollTop/Left`, `scrollHeight/Width` and client size. Derive a smooth falloff from distance to the relevant edge. Use a band proportional to the viewport but cap it in pixels; e.g. 20–36 CSS px is a starting point for compact rails, not a rule for all content. Scale more along the scroll axis than across it for a compacting feel; keep blur subtle and opacity readable. Choose axis-appropriate transform origin near the edge. Keep static interior items unmodified, reset variables when no longer relevant. Do not use extreme perspective, a heavy blur or literal shrinking of hit targets.
- Keep selected/focused controls crisp and visible, including focus that moves into the edge band. A parent mask still fades descendants even when their local blur is disabled: reserve focus-safe insets or adapt/disable that mask near a focused control; do not rely only on an exception to child scaling. Keyboard-focused content must scroll fully into the visible safe region. Keep essential labels/price/checkout/status outside the effect or exempt their entire interactive surface. For paragraphs use a mild fade at most; do not compress the only readable text. On reduced motion or high contrast omit scale/blur and use stable, clearly visible scroll affordances; ensure neither masks nor transparency hide necessary information.
- Coalesce scroll, resize, focus, data/DOM changes, opening and panel-size updates into one frame; batch geometry reads before style writes, update only visible/near-visible items where practical, and stop at rest. Re-measure after filters, disclosures and dynamic content. Handle nested ports independently and avoid double applying an edge treatment on the same visual. On disposal remove observers/listeners and pending frames.

Example pure falloff (one axis, all quantities in CSS pixels; use a stable wrapper center, not a transformed child):

```js
function edgeWeight(center, start, extent, offset, max, band) {
  if (!(max > 1 && extent > 0 && band > 0)) return 0;
  const lead = Math.min(1,Math.max(0,offset)/band);
  const trail = Math.min(1,Math.max(0,max-offset)/band);
  const falloff = d => smooth26(1-d/band);
  return Math.max(lead*falloff(center-start),
                  trail*falloff(start+extent-center));
}
```

The caller can map this weight to modest inner-child values such as axis scale `1 - .22*k`, cross-axis scale `1 - .08*k`, blur `1.5*k` px and opacity `1 - .25*k`; start from the no-effect frame and tune to the actual material and text. Use a different extent/offset for horizontal and vertical ports; handle RTL logical offset if supported. Override to zero for an active/focused or essential visual. Use separate masks with lead/trail lengths derived from real travel if a mask is useful. This example intentionally does not force fading at the first/last boundary.

### 7. Make the boundary between sections a real shared surface

For coordinated opening/footer materials, curve-aligned texture and optional visible-only phase motion, also apply RC.27 §4.

When the brief calls for a fluid/nonlinear division between sections, design a genuine visible transition at their actual junction, not an animated decorative wave elsewhere on the page. Use the neighboring sections' palette, layers and lighting so one appears to open into or flow over the other. This is an art direction decision, not a default wavy-divider motif for every website. A simple cut, gradient, folded edge or architectural aperture is better when it fits the subject.

- Start with the actual semantic document flow. Locate the seam at the bottom edge of the first surface and top of the next; account for sticky start, padding, headers, viewport and clipping. Reserve only the space required by the visible geometry; do not create a blank stripe or dead scroll area. A noninteractive SVG with a filled path (and optional subtle light along the edge), CSS mask or authored shape should connect the colors/surfaces completely; a stroke by itself is not a divider. Extend its fill beyond the overlap so fractional pixels and narrow layouts cannot expose a gap. Keep it behind content and pointer-events none, aria-hidden. Ensure z-index/stacking contexts, overflow and clipping do not hide the shape under its own hero or the next sticky section. Do not position it against an unrelated wrapper.
- Define one consistent path topology across progress (same commands and corresponding control points). Deform a few amplitude/phase/height parameters continuously from the real boundary's position relative to the viewport, not an unrelated global scroll percentage or perpetual noise. For a requested fluid effect, use continuous Bézier tangent changes and modest nonuniform curvature; one straight line moving vertically is insufficient. The same scroll position should give the same settled shape in either direction. Clamp at both ends; on rapid reverse recalculate from the current boundary progress. Use SVG viewBox with intentional scaling and sufficient bleed; if preserving aspect ratio leaves gaps, choose a fill geometry that covers actual width. Respect light consistency with the surfaces, and avoid large decorative drop shadows that look like another floating card.
- Inspect the initial bottom of hero, seam entering the viewport, midpoint, fully into the next section and the same positions in reverse. Compare screenshots with the effect disabled to ensure it actually alters the visible boundary. A path that updates in source but is offscreen, occluded, too small, or fills the same color as both neighbors is not a pass. Check short phone, landscape and resized viewport. Confirm the seam cannot cover day filter, cards, focus or intercept scrolling. Reduced motion gets an intentional static shaped junction, not an empty gap or animated warp.

### 8. One master asset, many registered windows

Use this whenever the same visual becomes a portrait card, thumbnail, wide hero, environmental screen, projected texture or product detail and continuity matters. The strongest handoff is often not morphing two separately designed pictures; it is revealing more of the *same* source. Author the largest relevant aspect and resolution first, then derive smaller views as deliberate windows onto it. When a wide destination is part of the design, compose the full landscape artwork with real background/scene extending to every edge and the important identity, text and focal subject inside the intersection of the expected compact crops. Do not paste a portrait poster in the middle of a wide canvas with black bars or a generic blurred duplicate as the default. Avoid deforming text or stretching a compact composition to fill the destination.

- Establish a per-asset master contract: stable ID/revision, aspect, pixel dimensions, focal point/normalized safe area, important text bounds, color/alpha encoding, permitted crop positions, and destination surface transform/UVs. Choose source aspect from the destination (not an arbitrary 1920×830, which was the cinema example), resolution from target density and budget. Derive thumbnail, hero, expanded card, environmental texture and fallback from that master or identically registered lossless/source-consistent derivatives. Use a shared asset cache and explicit authoring origin; do not regenerate the same object separately with AI at each size or draw different typography after the transition. Independent compositions may be necessary for radically different legibility requirements; if so, disclose that they are alternate art and use a motivated text/visual handoff instead of claiming one registered image.
- Compute the common visible safe area. For centered cover crops from master `M=W/H` to aperture `A=w/h`, visible width fraction is `min(1,A/M)`, visible height fraction `min(1,M/A)`. Insets are half the invisible fraction on each respective axis. For a common focal point other than center, compute and clamp a single registered source window consistently; don't let each component choose a different `object-position`. Check every important glyph and subject landmark against the smallest required crop. If it cannot fit, recompose the master, reduce/split typography or render a semantic caption outside the artwork; do not make critical interface text unreadably tiny just to preserve an image.
- Use fixed aspect/size for each viewport, `object-fit: cover` with the same focal registration, or equivalent UV/canvas crop. Use `contain` only if letterboxing is intentional. A scene screen's physical aspect and the master's aspect must agree, or use an explicit registered crop; do not stretch by setting width/height to fill two inconsistent aspects. Match image decoding, color conversion, texture flip/UV orientation and grading across DOM and renderer; lighting should not suddenly change the perceived art. On an emissive screen use a justified screen material/exposure with optional room spill that matches, not a diffuse texture darkened by accident. An image on a screen must stay fixed to its plane when camera moves to an off-axis seat; a viewport HUD pretending to be a physical screen is a failure.
- Keep shared art as image content independent of cards' semantic titles, date/time/price controls and buttons. Embedded artwork text is not the sole accessible source of information. Distinct card sizes can share image identity even if their surrounding UI differs. Keep the same source visible on both faces where appropriate; authored back faces remain subject to RC.25 full-rotation rules. Cache decoded assets sensibly; the renderer and overlay should use the same revision. Async image/texture loads carry an entity/generation token, cannot display the last selected item while the next loads, and have a coherent fallback. Release old surfaces when no longer used; don't eagerly decode all high-resolution textures or keep one full canvas per repeated thumbnail without a measured budget.

### 9. Window-opening portal: dock the artwork on the destination

This extends RC.25 §5–6 when there is an actual destination surface that should display the selected artwork (screen, frame, product display, page, monitor, gallery wall). The card remains the same visual through the move. It is not enough to zoom a portrait and crossfade to a differently laid-out landscape. Open the image's clipping window as the card travels to the destination plane; reveal the full art's previously hidden sides (or top/bottom for a different aspect). On return, close that same window while the same image travels back. Keep typography and image landmarks fixed in the master coordinate system, not independently resized or reflowed. When the content is not actually shared, a truthful dissolve is preferable to a counterfeit portal.

**One progress score and real registration.** At `p=0` the full master plane and its clipped source window must reproduce the actual compact/expanded artwork pixel-for-pixel within a visually imperceptible tolerance; use the artwork rect/quad, not the whole modal including schedule/footer. At `p=1` the full master fits the actual destination's projected four corners/UV crop. Between them, animate pose/scale/perspective and the source window together from a common score. A full master may be larger than the source aperture; that is intentional. For a centered cover with aperture ratio `A` and master `M`, set `visibleX=min(1,A/M)`, `visibleY=min(1,M/A)`, and use symmetric `clip-path: inset()` percentages `(1-visibleY)/2` vertically and `(1-visibleX)/2` horizontally. At the initial pose the *unclipped* master is scaled by the same cover scale as the source, centered at the source center; then reduce the insets to the destination crop (zero if aspect matches). Do not animate the master by stretching its width from the portrait's width while also animating the aperture. For transformed source/destination, map the correct local aperture into the projected plane. For noncentral crop, use its four actual insets. Use the same score in reverse; no separate final snap to fit.

Useful pure geometry for a flat, centered source aperture and master of size `mw,mh` (caller provides finite positive dimensions; actual perspective/viewport, destination crop and DOM/render ownership remain separate):

```js
function coverWindow(rect,mw,mh) {
  const scale=Math.max(rect.width/mw,rect.height/mh);
  const width=mw*scale, height=mh*scale;
  return {
    full:{left:rect.left+(rect.width-width)/2,
          top:rect.top+(rect.height-height)/2,width,height},
    insetX:Math.max(0,(1-rect.width/width)/2),
    insetY:Math.max(0,(1-rect.height/height)/2)
  };
}
```

Use this with a correct 2D transform or a projective mapping if the destination is oblique. A four-corner homography or a real scene surface transform can place the image in the actual target quadrilateral; a bounding-box interpolation cannot reproduce a trapezoidal screen. Require ordered, finite corners, positive visible area, convex/non-self-intersecting quad, correct near-plane/depth visibility, and a well-conditioned mapping (including no projective denominator crossing zero over the image). Check intermediate interpolated quads as well as endpoints. If the camera is looking away or the target is clipped, occluded or outside a safe viewport, do not fly the poster to invented corners. Use a simpler honest synchronized dissolve, or deliberately recenter only if that move is expected and safe. In a fallback rendered image, use its actual fitted image rectangle and registered corners with the same crop offsets as the visual. Never put a full-width HUD on top of a 3D scene and call it projection.

**Handoff the backgrounds as one scene change.** The next scene should be mounted and measurable at its final size, with the correct data, texture or valid fallback rendered behind the outgoing one. Keep the destination opaque under the outgoing layer when using a layered dissolve to avoid both fading toward black. Drive outgoing blur/dim, source chrome retreat, master plane/clip, destination reveal/sharpness, and final UI availability with one progress score. Use background blur to guide focus, not to hide mismatched art or bad projection. The actual shared moving image should remain sharp enough to read. Hold the destination texture at the correct plane before the overlay transfers visual ownership; avoid a last-frame color or crop snap. Inspect compositing order/stacking and fallback, not just style properties. If overlap is too expensive, simplify the background blur or use a brief registered dissolve, not an empty screen. A decoded image is not proof of an uploaded GPU texture or successful presented destination frame.

**Reverse and cancellation.** On return restore the original section/filter/scroll and expanded card source behind the destination, then reverse the same crop/transform score, then perform the RC.25 shared-card docking back to the compact slot. Distinguish the artwork→screen handoff from the compact→expanded physical spin; do not combine them into an accidental hard cut. If the source origin has changed or the camera no longer sees the destination screen, remeasure/rebase or take the honest fallback. Use a generation token for async texture and transition readiness; sample the current visual before cancellation, keep close/escape valid, hide only the original duplicate visual, and ensure exactly one real interactive owner. On resize or orientation during a transition, either recompute the source/destination from the actual live layout and current progress, or explicitly settle to the latest valid state without stale coordinates. Respect reduced motion immediately and keep the same logical outcome. Clean all temporary opacity, blur, clip, visibility, transform, scroll locks, inert state and overlay nodes at finish/cancel/failure. Repeated entry/return, a different item and a failed texture must not reveal an old image or permanently hide the original card.

Inspect the source crop, first moving frame, partially opened window, full master in transit, projected near-landing and first actual destination frame, then equivalent reverse frames. Compare the same art landmarks and the visible four corners against the source and target. A visually plausible midpoint does not prove exact docking. Test the actual renderer and the actual fallback separately; a mock shader/graphics context cannot prove the final frame aligns, or the physical illumination matches.

### 10. Autonomous depth carousel, separate from the scroll timeline

For continuous per-card trajectories and a verified draw-order change, apply RC.27 §5.

Use only when the brief requests a rotating featured collection or there is a clear reason to surface several visual subjects in the opening without a large grid. Do not turn a utility hero, critical instruction or single-message page into an autoplay banner. If a hero changes automatically, its state is presentation only: it must not change the selected item, filter, cart, scroll position, or the visitor's current inspection. Keep the main action and headline stable. Use the same collection/art master as the destination; do not create a second editorial data source.

Compose an actual depth hierarchy: a central legible face, receding adjacent objects at coherent perspective, authored rotations around the relevant axis, varied depth/scale/lighting and a grounded silhouette. For a poster stack or carousel, animate previous → center → next through consistent slots with simultaneous translation/depth/yaw and a quieter lighting response. Keep the foremost card's text readable; use controlled occlusion, not a flat crossfade with arbitrary z-index jumps or a fake rotateZ. Use a single perspective origin and predictable layering; test the overlap and the back/edge if visible. Keep offscreen cards inert or decorative; if the slides are genuine controls, provide semantic names, visible navigation and only reachable interactive targets. Avoid forcing interaction with a moving target; freeze or supply a stable equivalent. Static art with a subtle movement is acceptable if depth does not serve the subject.

A time-based CSS keyframe loop or a JavaScript clock with slot transitions may drive this independent of scroll. Do not reset the cycle on each scroll event or change frame timing because a separate scroll scene paints. Define dwell, transition, pause and wrap behavior. At last→first, the outgoing/incoming slots must follow the same visual direction; avoid modulo reassigning a visible card across the whole screen or teleporting an edge card before it exits. Cancel/rebase on data changes, avoid simultaneous CSS and JS ownership of the same transform, and use independent wrappers if the hero also has a subtle entrance. Test at least two regular advances and a complete loop seam; inspect intermediate positions, not just captions. If all cards are mounted, bound decoded assets, compositor layers and animated elements; recycle a small pool where beneficial without changing visible identities or crop.

Provide a visible accessible pause/resume control for continuing automatic motion, especially beyond five seconds; keep the pause choice across leaving/reentering. Pause or stop autoplay when hero is offscreen, document hidden, dialog/inspection active, or keyboard focus/hover is interacting with the carousel where applicable. Do not resume a deliberately paused carousel merely because the viewport changes. Respect a live reduced-motion change: settle to a readable static current image, keep a direct way to choose if selection is part of the carousel, and stop the timer/animation; don't just accelerate or slow the loop. A decorative carousel may show one static image and a direct collection link. Use an observer or explicit visibility/lifecycle and clear/reschedule the clock to avoid hidden work and duplicate intervals. The accessible label, caption and visible central image must agree after transition; avoid continuous live announcements for autoplay. Test the shortest mobile crop, pause, leave/reenter, wrap, resize and reduced-motion change mid-transition. The signature visual must not postpone the first usable action.

### 11. Pure icon controls: no visible container chrome in any ordinary state

RC.24 already prohibits state perimeter rings; this extends the rule to the **filled background itself** of close (X), small arrows or similarly bare utility icons when designed as pure icon controls. Do not show a visible rectangle, circle, filled chip, button background, border, outline, box-shadow or pseudo-element frame around the icon at rest, hover, pressed, pointer focus or ordinary keyboard focus merely to indicate it is a control. Keep the icon visually on the parent surface; use a restrained stroke/color/opacity change, a small internal icon transform, or a visible local non-enclosing keyboard cue. The click/touch target remains stable, transparent and large enough (aim for 44 CSS px where space permits), with accessible name and normal button semantics. A quiet control is not an invisible hit target. Do not remove the usable background of a substantive filled CTA, a genuine segmented selection indicator, an editable input boundary or a physically meaningful frame. If contrast on the underlying image is poor, place the icon over a safe tonal area, improve the underlying scrim locally, or use an intentionally necessary high-contrast control rather than make it inaccessible.

Audit computed styles for all states, including generic rules such as `button:hover`, `button:active`, `button:focus-visible`, framework styles with `!important`, native tap highlighting, pseudo-elements and inherited background. Scope overrides to the pure icon component; do not globally remove focus or press feedback. Use inline SVG where appropriate, visually check icon in ordinary and keyboard focus, and provide a local non-perimeter focus indication (e.g. a short contrasting underline within the target that does not resemble a container). In forced colors retain a perceivable system or authored focus indicator even when the ordinary palette suppresses chrome. Do not trap focus on a hidden/recreated X; keep close/escape and focus restoration from RC.25. Test mouse hover, hold/release, touch, keyboard Tab and Enter/Space on the actual topmost hit region. An icon that looks correct at rest but acquires a rectangular hover/focus background fails this gate.

### 12. First-delivery integration and regression matrix

Apply the relevant rows in addition to RC.25 §9. This is the acceptance plan for the *final packaged site*, not a request to produce all of these features. Prefer a small observed repair over adding new features. Record which checks were executed with real input/rendering, which were static inspection only, which failed/downgraded, and which could not be tested. Keep previous accepted visuals as comparison references. Do not report first-pass superiority based on the length of this module or a passing JavaScript syntax check.

| Gate | Required evidence for the applicable experience | Fix before adding polish |
| --- | --- | --- |
| Primary route | From landing, choose a real non-default entity, complete its useful decision without a redundant explore detour; direct/fallback route if promised | Integrate the useful scene into discovery; preserve downstream adapter and short path |
| Shared data | Same ID/art/metadata/context from hero, index, card, destination and transaction; date/filter change; two sessions and independent choices | Normalize records, validate dates/keys, isolate preview/cart and asset generation |
| World continuity | First, between-stations, middle, last and reversed shots; fixed architecture and coherent perspective; actual spatial picking | One continuous world/camera and registered layers; downgrade honestly if freedom unsupported |
| Native scroll | Actual mouse wheel over stage, directory and blank area; repeated slow and fast gestures, full end-to-end and back; trackpad/touch/keyboard where available; release at boundaries | Fix real owner, scroll range, overlay/overscroll locks or scheduler before tuning magnetism |
| Scroll + direct selection | Direct item click during travel, reverse input while programmatic scroll runs, rapid different jumps, next/prev endpoints, resize | One source of truth, latest intent wins; no hard snap or stale auto-open |
| Magnetic behavior | Slow small deltas near centers, continuous midpoints, fast pass, idle near/between anchors, reverse; compare with no magnet | Reduce strength, use bounded smooth falloff and damping, never fight native input |
| Context island | Collapsed and expanded; persistent index; automatic detail changes; explicit dismissal; scroll back above section; reenter; long detail on short mobile | Keep navigation stable, semantic focus and state separate; suppress same-anchor reopening; remove geometry feedback |
| Scroll edge treatment | Start/middle/end of each actual overflow port; no-overflow state; mouse/touch/keyboard; selected and focused items crisp and fully reachable | Fix native overflow and stable hit wrappers; adapt/remove mask or compression that obscures a task |
| Section boundary | Actual visible curve at junction, mid-scroll deformation and reverse; no gap, no clipped layer, no blocked controls on desktop/phone | Correct seam placement, fill, overlap and stacking; simplify shape if not visibly connected |
| Shared master | Compare compact, expanded, hero and destination art; no clipped central identity, bars, skewed text or divergent artwork; test all asset IDs | Compose from master and common safe zone, correct crop/UV/decoding and fallback |
| Portal docking | Real frames before launch, partly opened, full master, projected landing, first native frame, reverse and final compact dock; scene readiness, texture failure, resize | Register actual quadrilaterals and crop, synchronize backdrop, keep opaque destination ready; use honest dissolve if invalid |
| Autonomous hero | Observable 3D motion and wrap, stable main action, pause/visibility/reduced motion, no change to transaction or scroll | One independent clock, bounded pool/lifecycle, correct wrap and accessibility |
| Icon states | X/arrows at rest, hover, held press, release, focus and forced colors; real hit target | Remove both ordinary container fill and ring, preserve local focus and target size |
| Downstream regression | Accepted overview, seat-level or equivalent close view, spatial/material selection, two committed items and review, failure and return | Restore accepted camera, state and renderer contracts; don't trade existing quality for new entry |
| Complete return | Restore actual date/filter, anchored scroll and focus after direct or spatial path; switch context twice; reduced motion and failure | Save semantic origin; clear temporary layers and locks; correct stale callbacks |

For scroll journeys, include sustained real input, not just setting `scrollY` by script. Check actual native scroll displacement, painted position, visible item ID, detail ID, hit result and the committed key at meaningful points; these can be private logs, not UI. Test 390 and 320 CSS px, short landscape, desktop and at least one adverse input scenario. A browser touch emulation is evidence of emulated input, not actual phone hardware. If browser GPU is unavailable, test the full fallback, and distinguish CPU-rendered frames from live WebGL, mock logic from real pixels, and a geometry projection calculation from a visually inspected portal. For motion, a complete route that eventually works is not evidence that it is fluid. Sample intermediate and boundary frames and watch actual playback if available. Document any consciously skipped expensive renderer work (a valid product priority), without claiming it has passed.

### Case-derived learning record: NOCTURNE R5 → R11 (not a template)

The lessons below are derived from the R5 baseline and R6–R11 HTML source comparison, the user's successive revision requests, and the prior delivery notes. Those notes are historical reports, not new runtime evidence from this Markdown update. No cinema-specific palette, count, route, shader, exact timing or viewport constants are mandatory for other projects.

| Iteration / change | Transferable lesson / RC.26 gate |
| --- | --- |
| R5 → R6: expanded the working auditorium into a homepage, 12-film programme, date filter and showtimes; a shared film/screening dataset drives grid and corridor; direct showtime route and optional immersive route; room renderer retained. | Integrate a full site around a proven component, normalize entities/availability and share a single inspector (§1). A useful alternative route is valid only if requested or distinct. Counts/dates are fictional fixtures. |
| R5 → R6: featured artwork flight into its corridor frame; groups of three films; stored programme position/filter/focus; separate session orders. | Register a shared source and destination, preserve return context and inventory scope, window a collection without losing identity (§1–2, §9). |
| R6 → R7: user rejected the optional Explore detour and detached card grid, requested motion as the actual Now Showing section. Replaced separate programme/grid with continuous corridor and direct film directory. | The main task should contain the signature experience, not bypass it. Retain a practical semantic direct index and downstream booking (§1). Do not universalize the removal of a requested quick route. |
| R6 → R7: fixed poster swapping replaced by a world-space lateral model of repeated bays/doors, perspective planes and a Canvas floor/ceiling projection linked to continuous position. Native page scroll and arrows/index use a common navigation coordinate. | Travel must reveal persistent architecture, not a slideshow; shared projection and scroll owner (§2–3). Hybrid rendering remains bounded. |
| R6 → R7: selected film art added to the actual auditorium screen via renderer texture plus registered fallback art. | Visual identity follows the selected entity into the next environment; use surface UV/projected coordinates and generation-aware asset loads (§8–9). |
| R7 → R8: continuous bidirectional native scroll with magnetic attraction, direct navigation to any film, thumbnails, expandable director/title/synopsis island with list retained, horizontal mobile rail. | Separate raw/painted progress, use gentle alignment, make a persistent index serve inspection and navigation, preserve small viewport access (§3–5). |
| R7 → R8: screen artwork enlarged to a panoramic surface, with separate portrait-derived crop and title composition. | Full destination coverage is necessary but independently designed art still creates a transition mismatch; master-first composition solves the later regression (§8). |
| R8 → R9: user reported scroll stopped after some movement; native overflow/containment and directory wheel routing adjusted; actual overflow-dependent edge masks, per-visual compression, blur, opacity; automatic detail while scrolling; detail content transition. | Diagnose input ownership and release at boundaries; hide chrome, not overflow; measure stable wrappers, keep current/focused content clear; sync contextual detail from the actual journey (§3, §5–6). |
| R9 → R10: hero no longer repeats the corridor; ambient light pools; requested scroll-deformed seam; softer magnet with idle ramp; source poster moved toward projected auditorium screen using a quadrilateral transform and background blur. | Distinct but related art direction; actual boundary rather than decorative animation; gentle visual damping; match physical destination geometry and source artwork (§2, §4, §7, §9). |
| R9 → R10: close X requested to have no visible box/fill including hover. | Bare icon chrome is a separate rule from perimeter rings; preserve a stable transparent hit area and local accessible feedback (§11). |
| R10 → R11: user reported divider was not visibly applied; reworked SVG position/overlap/path and lighting, added independent depth carousel with pause. | Verify the actual visible seam in scroll frames; don't count source code as an effect; autonomous time score with bounded lifecycle, not another scroll dependency (§7, §10). |
| R10 → R11: master panoramic artwork for each film, centered safe typography; smaller views crop the exact same source; portal uses full master with opening/closing clip window, projected destination and synchronized backdrop, reverse through expanded card into compact slot. | Preserve image coordinates instead of morphing unrelated art; use one window score and correct visual ownership/docking in both directions (§8–9). |
| R10 → R11: still softer continuous magnet; return to hero collapses detail, clears transient target/auto-open state, retains context. | Never let magnetic settling trap input; contextual panels have a section lifecycle independent of the business state (§4–5). |

**Source-level caveats and prevention (do not copy these compromises as a universal implementation):**

- R6's programme and optional Explore route were valid for the original brief but the later feedback explicitly changed the primary route. R11 is not evidence that ordinary grids, quick showtime routes, or optional tours are always inferior. Choose the route by visitor task, and preserve a direct accessible equivalent.
- R7–R11 corridor geometry is a constrained CSS/Canvas hybrid, not the same unrestricted WebGL model as the room. Shared bay/floor projection can make lateral travel coherent, but it does not establish free movement, physical lighting or collision correctness. The room's reused layout and fictional schedule also do not prove real multiplex resource planning. A real system needs stable backend session keys, live inventory and resource conflict validation.
- `magnetic()` evolves from strength `.82` in R8 to `.27` in R10 and `.12` in R11; the base response near integer anchors would be `1-a`. R11 uses a smooth idle attraction ramp and frame-time damping. These are design choices, not measured optimal coefficients or evidence that all device inputs now feel ideal. Do not use large magnet strength to compensate for a blocked scroll owner.
- The R9–R11 desktop directory has a non-passive wheel listener that forwards vertical deltas to `window.scrollBy`. That is a case-specific routing workaround; it could intercept an independently useful list scroll, mishandle trackpad intent, or behave differently at a boundary. Prefer natural native ownership and test nested ports explicitly. On touch and in reduced mode the path must remain useful without that listener.
- `updateEdges()` uses stable item rects for the rail/day buttons, but some detail/panel visual rects are measured on the transformed child itself. That can create feedback across frames; generalize with a stable measurement wrapper and batch reads/writes. Its focus/active exceptions protect local scale/blur but do not by themselves exempt a descendant from an ancestor's fade mask. Test the real focused control and adapt the mask.
- R11's `scrollFrame()` collapses the island above the track even before its reduced-motion early return, which is the correct logical ordering. The automatic collapse uses `collapseIsland(false)` and does not explicitly move focus if it happens to be inside the detail. A general component must relocate focus only when it would otherwise be made inert. Its pixel offset threshold should be replaced by a measured section lifecycle when content or viewport changes.
- The R11 master artwork is generated SVG with an intended 1920×830 surface and a 924×400 viewBox; all consumers use `coverURI(f)`. This is consistent art direction, not evidence of photographic quality or a universal aspect. Audit text safe area, SVG rasterization and screen UVs for each asset. A shared data URI does not prove all consumers decode, crop or color-manage identically.
- The R11 `runScreenPortal()` assumes a narrower centered source window, a case-specific fixed screen quad and a fixed panoramic ratio. Generalize to both clipping axes, real surface landmarks/UV crop, ordered convex quad and validated projective denominator. Its fallback corners are constants registered to a particular background. A changed camera/render/image cannot reuse them blindly. The overlay can use a dissolve if the seated screen is offscreen; do not invent a landing. The source's `handoffSurface` is a decoded Canvas surface, not independent proof that the GPU rendered it. Verify the exact first native frame and matching exposure/crop. R11 settles transitions on resize; a smoother rebase is possible but must be verified, not claimed.
- R11 hero uses slot transforms and an interval (~4.1 s) independent of scroll. It checks hidden/flow/scroll/reduced flags and has a pause control, but the interval remains scheduled while inactive; it is not an observer-driven teardown. It also does not establish pause-on-focus/hover or prove wrap/overlap continuity solely from slot indices. Use a visibility-aware lifecycle, clear/reschedule timers, honor explicit pause and inspect last→first in actual playback. Do not require autoplay if the subject does not earn it.
- Source checks expose fixed layout constants, global selectors and repeated per-frame DOM/Canvas work. They are workable prototype choices but not a tested performance budget for larger datasets or real devices. Preserve the standalone contract, use bounded rendering work, measure actual bottlenecks and do not assume more blur/layers mean higher quality.
- Prior delivery reports used Chromium with the 2D fallback for many booking flows and separately rendered or mocked graphics for some checks; the user's live WebGL performance and exact portal docking were still unverified. This skill revision is a source/logic consolidation, not a new execution of R6–R11 or a certified browser/render test.

**Transfer benchmark for RC.26 (private, not visitor copy):** compare RC.25 and RC.26 with the same model, mode, brief, resource budget and no prior implementation attached. Evaluate at least one immersive collection (gallery/showroom with native spatial scroll, index and shared artwork destination); one non-cinema product configurator (registered compact/wide asset, variant selection, no forced spatial route); one content-heavy archive or operational utility (native scroll, clear controls, no unnecessary carousel/3D/hidden scroll chrome). A separate revision test starts from an accepted downstream component and adds a new discovery layer; compare preserved frames and full task state. Use a blinded first-pass review, count functional defects and revision cycles, compare desktop/phone/motion/fallback evidence, and time completion of the ordinary route. A feature that the brief did not ask for and does not improve the task counts as complexity, not success. Report genuine transfer only after testing; remove or narrow any rule that harms a simpler case.

## RC.27 | Production finish for immersive spaces and continuous motion

Identify the applicable contracts before implementation and verify them on the first working route. Preserve accepted scene composition, identity, inputs and return behavior as independently testable contracts. For a new project, use these gates in the first implementation. For a refinement, take matched before/after views and isolate the requested change. The examples describe transferable methods; dimensions, colors, durations and effects depend on the subject.

### 1. Build believable assemblies, then light them

- **Architecture.** Establish continuous floor, walls, ceiling and rear enclosure before adding props. Give the viewer readable depth cues at near, middle and far distances: repeated bays with perspective compression, changes in plane, contact shadows, material scale and light falloff. In a walkable route test the starts, turns, thresholds and both extremes, including the peripheral view during motion. Resolve the junction of a wall with its rear platform, lining or deck in geometry or a registered render. Give each plane a clear edge and thickness where visible. Avoid coplanar decals and duplicate surfaces; solve z-fighting with layer separation, sensible depth range or an appropriate depth bias. Cover the view behind an opened door with an actual room/vestibule or an intentionally scoped fallback.
- **Fixtures and fitted parts.** Give a door frame a jamb, head and reveal. Tie the sign or number above it to the same bay and verify its identity during travel. Give posters a defined aperture, mat/rebate and shallow inset. Fit the art to the inner window using its registered crop, with the same margins and orientation in every state. Distinguish housing, trim, diffuser and emitter on wall sconces, recessed ceiling lights and LED channels. An emissive stripe does not light adjacent material by itself. Use coherent spill, contact shadows and gradients, justified by where each source sits and what it can illuminate. A fine light line can use antialiasing or analytic edge coverage instead of a blurred overlay.
- **Materials at the delivered scale.** Anchor carpet weave, acoustic fabric, wood grain and relief to the surface. Combine restrained broad variation with stable fine detail; asphalt-like flat noise, excessively obvious tiling and camera-space grain flatten the view. Check texture resolution, mipmaps, anisotropic sampling where supported, device-pixel ratio and geometry/edge coverage separately. Compare still and moving oblique frames at near/far distances and on narrow screens. Correct crawl, moiré, pixelation and jagged edges at their source. Use a measured resolution/quality ceiling and reduced cost tier instead of unbounded supersampling.
- **Interior overview.** Frame from a plausible location within the room. Tune eye height, lens and aim together, accounting for the actual view after UI takes its space. Fill the composition with the intended subject, while showing enough ceiling and side-wall structure to explain enclosure. Remove gratuitous black headroom by fixing the pose, room shell or lighting, not by cropping away a useful row or exposing an exterior cutaway. Recessed fixtures, acoustic bays and side sconces should visibly belong to the architecture. Check the overview, the nearest/farthest close views and responsive panel positions. Preserve accurate picking/projection after recropping.

### 2. Dock, open, cross, settle

When the destination is entered through a physical doorway, use the existing detach/dock and portal contracts (RC.25 §4–6, RC.26 §8–9) to choreograph one journey. Choose the destination and latch the action once. Reverse the actual card opening path to its mounted pose; adjust reverse timing independently if a close feels sluggish. Use the card's current pose if selection occurs during opening. Avoid launching a second overlay or transferring focus into an unavailable scene. Keep the destination ready with the right content before camera travel.

Sequence cues on one score: release the card and begin the door movement; clear the opening before the camera crosses the threshold; travel through the opening from eye level or another plausible height; ease into the approved overview pose. Overlap cues where it helps, without moving the camera through the leaf, frame, walls or rows. Use continuous positions and orientations across segments; use continuous velocity at path joins or ease only where a deliberate pause is intended. Avoid a last-frame camera, artwork, tint, modal or focus snap. Account for near-plane clearance and visible wall/door thickness on reverse. Speed up the bottleneck without speeding up every beat. A reduced-motion or graphics fallback reaches the same logical room and selected context with a stable view.

**World-linked overlays are derived from world state.** Keep a stable entity ID and a local anchor on each chair, exhibit or other target. Resolve the world transform then project through the current view/projection into the actual scene viewport in CSS pixels. Update on pose, lens, viewport or layout changes. Guard near plane, invalid/offscreen anchors and real occlusion where available; suppress or cluster visual overlaps while retaining every usable target in a stable semantic map/list. When overlays are for decisions made after a reveal, defer their display, hit testing and focusability until the camera has settled and the projection is valid. Hide or resample them for subsequent moves. A fade alone cannot fix detached labels. Verify at least three distinct targets visually and with actual inputs, including selection after a resize and return to the same context.

### 3. Glass is an optical surface with a defined silhouette

Adopt a provided glass implementation by reading its source, license, compatibility and actual rendering behavior. Distinguish refracted background (for example, displacement and an edge mask) from conventional backdrop blur. Keep third-party attribution and the offline/one-file contract when requested. A CSS-only fallback can retain tint, diffusion and edge light without claiming equivalent refraction. Verify whether the background really refracts in the target browser; syntax support alone does not validate an SVG backdrop filter. An A/B check over a patterned or moving background should show the intended change and no visual leakage.

- One outer silhouette controls tint, inner diffusion, refraction and highlights. Clip the *painted layers* and derive masks from the real responsive shape including corner radii. A rounded element does not guarantee rounded filter output. For a rounded rect, conceptually use `insideCoverage × rimWeight` for the refraction and `insideCoverage × (1 − rimWeight)` for the complementary layer. Inverting a rim mask alone makes the transparent outside opaque and creates a faint blurred rectangle. Keep the lens aperture separate from the hit target and keyboard cue. Inspect ancestor backgrounds, transforms, masks, shadows and stacked pseudo-elements. Disable individual layers when isolating the leak. Test at fractional sizing and with a contrasting background crossing each corner.
- Start on one representative island or panel, test body text and small labels across both bright and dark backgrounds, then extend the visual material family to the requested navigation capsule, dates, controls and footer. Keep text/icons crisp above the optics. Use an integrated tint, contrast or illumination change for selected dates/views, with semantic selected state and a usable focus cue. Pure icon controls keep their chrome-free treatment (RC.26 §11).
- Budget by visible surface count, pixel area, overlap and update frequency. Share a lens across a grouped panel and give dense repeated controls a lightweight tint/highlight treatment. Avoid dozens of individually filtered buttons, full-screen stacked blurs or regenerating distortion maps on every frame. Cache by actual size/shape/optical parameters, debounce resize, bound the cache, and clear obsolete resources. Check legibility with refraction disabled and with reduced transparency, high contrast or forced colors. Test the final file with upstream network blocked if standalone delivery is required.

### 4. Continue the material through the opening, seams and ending

Carry lighting temperature, material scale, trim finish and contrast through the opening, main experience and footer. Establish a small hierarchy of reusable values. Choose where the warm cast lands and preserve sufficient neutral separation so posters, copy and interactive states retain their identity. Give the footer a real closing composition with its useful content; keep the final action clear and test it after the last stop of the journey.

At a shaped junction, use the **same curve** for the visible line, decorative offset band/shadow and the clip or fill revealing the incoming surface. Extend the actual textured surface across the overlap and clip it to the curve; a solid fill above a texture that starts later creates a visible untextured stripe. Remove inherited parallel borders, straight ceiling/trim accents or background lines that read as unintended competing dividers. Match shape and clipping coordinates to the rendered viewBox or actual CSS dimensions, and recompute on responsive changes. Inspect the footer after reaching the last scene and after leaving and returning from a detail. Check the full width, fractional-pixel edges and the bottom of the page.

For a scroll-deformed seam, derive a deterministic base shape from boundary position so the base is identical on reversal. If ambient movement is requested, add a separate bounded slow phase to that base while the seam is visible, stop offscreen work, and freeze it under reduced motion. Keep fill and stroke registered in every frame. Use transform/parallax for optional scenic layers only if their displacement and stacking maintain the scene's legibility. Keep such decoration independently removable. An accepted revised brief that removes an opening effect must also remove its markup, styling and scheduler writes while retaining independent improvements and avoiding empty wrappers or space.

### 5. Choreograph deck motion as a continuous exchange

Extend RC.26 §10 when a carousel is warranted. Featured works can be a static composition and do not imply autoplay. Start from stable center and flank poses. Model the exchange with explicit leaving, relocating and entering participants for just this advance. Keep unique item identities; wrap last→first with the same choreography. Hide the others and keep them out of pointer and keyboard interaction, including offstage cards whose modulo slot might otherwise cross the front. Avoid driving these transforms with both CSS transitions and a JS timeline.

- Define one progress clock and one overall easing. Advance the outgoing center and incoming flank concurrently, along smooth position/depth/yaw/scale trajectories, while outer cards recede and join. Use intermediate waypoints only for spacing or geometry; avoid consecutive identical poses or restarting ease at every waypoint. Inspect velocity on each side of a waypoint. If a change of tangent still looks parcelled, use an interpolant with matched tangents or shift the waypoint, amplitude and velocity together. Dwell belongs between completed advances. Shorten or lengthen the complete exchange after seeing actual playback at normal speed.
- Keep initial stacking faithful to the still. If layering must change, move the two projected silhouettes clear of one another before changing draw order, then let them overlap intentionally in the final fan if desired. Compare actual projected quads or conservative browser bounds near the crossover at wide and narrow sizes. Synchronize stacking and pose with the same eased time; an independent wall-clock timeout is unreliable. At the final frame commit the new logical slots and caption together, remove transient transforms/layers, and keep the first post-commit frame visually identical. Prevent overlapping advances. Stop automatic travel or settle coherently on pause, exit and live reduced-motion change. Keep a stable direct action to the collection.
- Inspect ordinary advances and wrap, with samples near takeoff, just before and after draw-order change, and at landing. Confirm no duplicate card, collision pop, empty dead beat, caption mismatch, or layout shift. Do not infer continuous motion from endpoint screenshots. Where you cannot watch real playback, report the sampled-frame evidence separately.

### 6. First-delivery proofs for the new gates

Use only the rows relevant to the brief. Apply RC.25 §9 and RC.26 §12 to the retained route. Finish these checks against the actual packaged entry point.

| Gate | Observe | Typical repair |
| --- | --- | --- |
| Architectural finish | Paired views at rest and in travel, including oblique trim, opened threshold, ceiling and rear enclosure | Refit parts, restore contact, remove coplanar overlap, tune texture sampling |
| Cue timing and projection | Card reverse, door clearance, entrance, overview, stable per-target labels and subsequent close view | Retiming within one score, fix camera continuity or render/projection registration |
| Optical hygiene | Contrast stress at each corner, focus/touch, selected state, plain fallback and resize | Clip the paint layers, fix mask complement, move text above optics and share costly effects |
| Section fit | Actual opening seam and last scene into footer, both directions, phone and desktop | Reuse path for the real material clip, remove redundant lines, fix stacking |
| Deck exchange | Frames on both sides of draw-order change and final commit, normal advance and wrap, reduced motion | Adjust continuous trajectories/shared easing and clip or retire offstage cards |
| State and cost | Reenter with a different item/session, failed renderer/texture, keyboard and resizing; record performance evidence on available hardware | Remove stale callbacks and layers, maintain a stable fallback, scope animation and filters |

**Case record and transfer.** Nocturne R12 established the baseline. R13–R14 preserved the spatial route while refining fitted architecture, warm lighting, the room overview, quicker card docking, settled seat labels, shared glass and coordinated opening/footer. R15 clipped the optical layers and removed the rectangular blur leak while strengthening the opening divider. R16 isolated participating carousel covers and experimented with an opening curtain; R17 aligned the footer material to the same path as the gold line. R18 removed the opening curtain by request while retaining the footer seam and carousel. R19 made the carousel exchange concurrent and moved the draw-order change into a verified gap. These are case observations, not a mandated look or prescribed numbers. Evidence included browser checks at desktop/mobile viewport sizes, intermediate-frame geometry, fallback checks and software-rendered visuals; this does not establish phone hardware performance or a universal visual benchmark.

For a controlled RC.26/RC.27 comparison, use identical model, time/resource budget, assets and acceptance criteria. Use an immersive non-cinema brief with fitted displays and an entered room; a separate layered glass UI over busy content; and a collection opening with a wraparound deck and textured final boundary. Record observed frames and failed gates. A static utility brief is a useful control for unwanted animation, glass or ornament. This is a release benchmark, not extra work imposed on everyday builds.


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

For an experiential interior, the wide establishing shot must establish presence, not demonstrate that a mesh exists. Treat the environment itself as the stage: favor a credible in-world vantage, foreground scale references, depth and real light over an isolated render surrounded by page background. Inspect a wide and a narrow crop with the interface hidden briefly; the place should still read as continuous beyond the frame. Keep the action readable with the interface restored. Use model-view composition only for briefs that actually ask to inspect a model.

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

## Palette direction: use the golden angle to explore, not to decide

Use this for a new visual identity or when asked to derive supporting colors from a supplied anchor. Never recolor an existing product or an approved brand palette by default. If the anchor is neutral or near-neutral, its hue is not a reliable starting point; choose the accent from the subject's materials, existing assets or intended mood instead.

1. **Assign jobs before choosing colors.** For a dense spatial selector distinguish availability, type, preview, commitment and keyboard focus; where appropriate apply selection to the object’s own material without making it a false product finish (RC.25 §7–8). Keep one authorial brand anchor, restrained surface and ink roles, and an obvious color for the primary action. Add a secondary hue only if it earns a job: for example, an editorial caption or the badge for a seat type. Define interaction states and semantics separately; do not derive error or success colors blindly from a brand rotation. Do not use color alone for state, meaning, or status.
2. **Compare two directions on the same frame.** A: derive supporting tones from the anchor (adjust lightness and chroma, usually without rotating hue), and leave unused roles uncolored. B: keep the same anchor and try at most one supporting hue from the golden-angle candidates. Use the same typography, artwork and layout. Prefer the direction with a clearer focal point and a better relationship to the subject. It's fine if A wins or no second hue survives.
3. **Rotate hue in OKLCH.** Convert the anchor to OKLCH; don't reuse its HSL/HSV angle. Use `h(n) = wrap(h0 + n * 137.507764)`, with degrees wrapped to [0,360), testing `n = 1, -1, 2, -2` only as candidates. Mathematically, the step is `360 / phi**2`, where `phi = (1 + sqrt(5))/2`. It's a way to spread sample hues, not an aesthetic law or a rule for screen area.
4. **Tune the selected tones to the job.** Choose perceptual lightness and chroma separately from hue. If a color is outside the targeted sRGB gamut, reduce chroma at the chosen lightness and hue before exporting, rather than clipping RGB channels independently. Keep the approved brand value intact. If the environment cannot convert or measure colors, do not invent hex codes or claim verified contrast; keep a simpler palette or report the missing check.
5. **Check the implemented pairs.** In WCAG 2.2 AA, aim for at least 4.5:1 for normal text and 3:1 for large text, and at least 3:1 for required non-text cues against the adjacent color where the criterion applies. Test the actual label on the button fill, focus and selection states, and the worst background under text over any moving scene or translucent surface. Use a stable backing if the scene cannot guarantee legibility. Preserve the RC.24 non-perimeter keyboard focus treatment: verify the actual integrated cue, not an added ring. Recheck shipped fallbacks and do not equate differences in OKLCH lightness with a contrast measurement.

```js
const phi = (1 + Math.sqrt(5)) / 2;
const goldenAngle = 360 / phi ** 2;
const wrapHue = degrees => ((degrees % 360) + 360) % 360;
const supportingHues = hue => [1, -1, 2, -2].map(n => wrapHue(hue + n * goldenAngle));
```

**Worked example, not a template.** A fictional movie theater starts with blue at OKLCH hue 260°. The first candidate is 37.51°, a warm copper at lower chroma. On an opaque graphite seat-picker panel, use blue `#82B2FF` for selection and CTA, copper `#D3846C` only for the motion-seat badge, and shape plus text for state and seat type. Light ink `#E7EBF3` on surface `#19202A` measures 13.72:1. The same light ink on the blue CTA fails at 1.80:1; dark ink `#090D15` passes at 9.04:1. The copper cue against the surface measures 5.69:1. These values apply to those opaque pairs only, not to the rendered scene or every state.

**A/B acceptance.** In Chat or Work, keep the same model, effort, brief, anchor, assets and interaction. Compare a monochrome/tonal pass and the golden-angle candidate on the same phone and desktop frames; review the first action, selection, focus and any over-scene UI. Keep the better one even if it rejects the rotation. Never describe this check as proof of universal color harmony.

Method references: [Ankerl's hue sampling experiment](https://martin.ankerl.com/2009/12/09/how-to-create-random-colors-programmatically/), [W3C CSS Color 4](https://www.w3.org/TR/css-color-4/), [WCAG contrast for text](https://www.w3.org/WAI/WCAG22/Understanding/contrast-minimum.html), and [WCAG non-text contrast](https://www.w3.org/WAI/WCAG22/Understanding/non-text-contrast.html).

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

**Choreograph before coding.** Give the eye a stable landmark: a chassis, hinge, horizon, alignment line, or other part of the scene that remains fixed. Keep visual light and projection coherent across states. Build at least one intermediate state that deliberately teaches something an endpoint cannot: expose a mounting surface before moving its mating part, or leave the same facade visible while the shadow crosses it. Separate parts in meaningful local phases; don't globally ease native scrolling or interpolate between unrelated pictures. A deliberately requested magnetic visual response may use a bounded monotone mapping and mild time-based damping while native input stays authoritative (RC.26 §4); exact mechanical scrubbing stays deterministic. In the final comparison all necessary pieces must remain visible and readable together. Use spacing, a small annotation or an accent to distinguish a part. Reserve heavy dimming or a tighter crop for an explicit inspection view, not the default comparison.

**Label the comparison on the object.** In the separated comparison, put short part names beside the parts they identify, not only in a distant control row. Anchor to projected object coordinates or known sprite landmarks, outside the silhouette. Delay label entry until the part clears its neighbor; group labels by column or along the long axis on mobile to avoid collisions. Use a short leader if identity could be ambiguous. Provide the same information in semantic text and keep diagram labels out of the tab order unless they really open an inspector. Reserve room for labels in the camera framing. Never make the text tiny just to fit: shorten the label, move it or pair the full-size diagram with readable numbered callouts.

**Use one renderer, two inputs.** For a continuous collection journey, also apply RC.26 §3–5: native scroll ownership, optional visual-only magnetism, and a synchronized direct index; do not introduce another scroll controller. For a bounded sticky track, derive progress from its live geometry: clamp `(stickyTop - trackRect.top) / (trackRect.height - stageHeight)` to [0,1]. Use the same measured frame and inset as CSS, account for resize, and don't create a sticky track if the stage cannot fit the viewport. Map input to visual state with a pure function; paint position and any live measurements in that same frame. Destination labels must not impersonate a measurement in transit. Do not infer measurements from fake perspective. Keep finishes, selected objects and previous-choice history separate from motion progress. If the brief requests history, implement the promised behavior explicitly instead of accidentally toggling two states.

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

Use live scroll for the tour and keep explicit inspection state separate. A requested non-modal collection island may instead follow the current item automatically (RC.26 §5); distinguish it from a modal inspector that intentionally freezes the tour. For an in-place inspector, save the current tour progress on entry, show the chosen part immediately and ignore scroll updates to that view. On close, restore the same context and focus the trigger; don't reset to the start. An explicit jump to a scroll milestone is a different control and should be labeled as such. Announce only intentional selection changes or settled results. Do not drive the same element with a CSS transition plus competing scroll writes. For time-based button animation, cancel the pending frame and restart from the last painted value, not the last destination. Announce settled choices, not every frame. Include the stage start/end and a normal link past an optional tour.

**Make reduced motion genuinely direct.** Keep the normal document flow. A part-selection button sets an explicit state, calls the renderer once, and leaves the scroll position unchanged. Do not scroll to a milestone to select it in reduced mode, even with an instant jump. Remove the extra scroll runway; retain the same information, a visible selected state and keyboard focus. If the preference changes mid-session, retain the chosen part or nearest useful view. Without JS, show the information in static form and omit controls that cannot work. Respect the output constraints; no external dependencies for an offline single HTML brief.

## End when the task is complete

For a single interaction or product study, the opening and the working scene may be the whole site. Put a part's one useful explanation next to its control or inside its inspection state. A section below the scene earns its place only if it answers a new question the brief requires and cannot be answered more clearly in the current view. Do not append generic specs, a feature grid, a duplicate construction guide, a manifesto or calls to action just to make the page feel complete. Treat production directions as instructions, not page copy. “Use fictional details” is not a request for a fictional-studio footer; “deliver a single HTML file” is not a tagline. Omit the footer if it has no job. Keep disclosures that prevent a real misunderstanding, such as a sample checkout that places no order; put them beside the relevant action. Give a sticky scene a natural exit without adding empty scroll distance, fabricated material or a verbose section to prop it up.

## Put the scene on a score

**Stage in depth when depth is the point.** For shared poster/card expansion and a requested full revolution, apply the explicit winding, front/back and exact docking rules in RC.25 §5; ordinary camera shortest-path interpolation is not a substitute for authored winding. Use real axis rotation (reveals side, back or top through changing perspective) rather than simply banking a 2D asset in screen space. Keep an object's thickness, surfaces and attachment landmarks consistent. For continuous viewpoint changes use original geometry, a suitable licensed model, or a small procedural renderer; for a fixed axis or camera, use properly registered authored frames or a lightweight layered scene. An isolated poster cannot reveal a surface it doesn't contain. If a high-quality video or image sequence is available, scrub it deterministically rather than autoplaying it on scroll. If not, build a smaller, coherent geometry-led shot and keep it functional. Do not require paid media, external assets or the user's prior examples.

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

**Hard visual rule — no perimeter-state chrome.** Do not draw a rectangle, rounded rectangle, circle, ring, double border, outline-offset halo, perimeter pseudo-element or spread-shadow ring around a control, card, icon, thumbnail, marker or selected object merely because it is hovered, pressed, focused or selected. This includes browser-default click/tap focus outlines, native tap highlights, library defaults and custom CSS/SVG/Canvas/WebGL selection strokes. A selection is a designed state, not a bounding box. Prefer a surface fill, tonal change, inset label emphasis, an inline check, a short underline or a local non-enclosing indicator, with a non-color cue wherever state matters. A shared moving highlight must be a filled surface, not a traveling outline. Actual construction edges, input boundaries, meaningful diagrams and dividers are not state rings; preserve them where they communicate content.

**Keep keyboard access without the ring.** Do not apply a global `outline: none` or remove focusability to hide a visual defect. For each authored interactive component, replace the ordinary focus outline only when a clearly visible, contrasting `:focus-visible` alternative is implemented on the same control (for example a short solid underline or a dedicated inset focus glyph). Keep keyboard focus distinguishable from selected, hover and pressed states, even when they coincide. Avoid geometric shifts and clipping; test focus on icon-only controls, dense selectors, canvas controls and dialog return targets. Handle pointer-only focus and native tap highlight locally after verifying equivalent feedback. Retain a perceivable system focus indicator in forced-colors/high-contrast modes if an authored non-perimeter cue cannot be reliably rendered there; accessibility overrides cosmetic suppression in that mode only.

**Hard interaction rule — the pointer target stays put.** A hover, press, focus or selected-state animation must not translate, shrink, rotate, reflow, replace, disable, hide or reorder the hit region that receives the gesture. Keep the semantic button/anchor and its positioning transform stable; animate an inner visual layer with `pointer-events: none` or an independent decorative sibling instead. Use color, opacity or a local inner response for feedback without moving the target. Never apply a blanket `button:active { transform: ... }` (including more-specific variants) to controls whose transform establishes placement; CSS transform declarations replace rather than automatically compose. The same warning applies to animated SVG/CSS transforms, absolute/projected markers, scaled cards and animated selectors. Inspect inherited styles, specificity and computed geometry, not just component rules. A decorative highlight, tooltip or outgoing layer must not intercept or redirect input. An action requiring a moving target must keep a stable semantic alternative; resolve the original target by ID at pointer-down, preserve normal release/cancellation semantics, and never activate a different target on release. Separate tap from drag/scroll with an appropriate threshold and cancellation; do not rely on hover, repeated taps, arbitrary timeouts or blanket `preventDefault()` as a repair. Keep the last valid selection and handle pointer cancellation without unintended activation.

- **Tabs and views.** Keep navigation anchored. Move the shared selection indicator as the new panel enters; subtly fade or move the outgoing view away from the direction of travel. Keep the panel's footprint steady if possible. A visual outgoing copy must be inert, hidden from assistive tech, and removed after the transition. Real selection and access update immediately; no duplicate focus targets, stale asynchronous callbacks or artificial loading state. For true tabs use the tablist, tab, tabpanel relationship and arrow keys; use ordinary buttons when the action isn't a tab. Rapid A → B → A must land in the correct state without leaving a ghost. Prefer a brief reveal over a full-screen slide on a dense interface.
- **Capsules and segmented controls.** Keep text and hit targets still. Move one shared filled highlight (no enclosing outline) in position and size from its current rendered state, not a fade-only swap between independently colored buttons. If decorative motion is disabled, show the final highlight immediately. Test a rapid reversal and verify a visibly intermediate position; correct selected semantics alone are not a pass.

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
- **Close icon.** Give it a 44 px or larger touch area and a descriptive accessible name. The SVG X has no ring, filled chip, visible container background or border in any ordinary state, including hover/press/focus (RC.26 §11); use feedback on the icon and a visible local keyboard cue. In a read-only dialog, put initial focus on its visible title (`tabindex="-1" autofocus`); don't autofocus or forcibly focus the X. When a keyboard user tabs to it, show a clear cue, for example a contrasting underline, not a circle. Scope that cue so an inherited global button outline doesn't draw another ring. Capture the opener from the activation handler, keep the native dialog and focus trap during exit, then restore focus to that real opener without scrolling. Never remove focus indicators globally. Test tap and keyboard separately; Chromium touch emulation is not iPhone Safari.

**Remove decorative perimeter chrome before adding effects.** If a border only announces that something is a box, try separation by spacing, alignment, tone or typography. Avoid a border on the parent surface plus another on each child, blanket input-like outlines on unrelated elements, and default rectangular rings on tiny utility icons at rest. Keep borders that communicate an editable field, a genuine divider or an actual material edge, not borders introduced by selection or ordinary keyboard focus. Use the non-perimeter state and focus cues above. Test the page in its resting state and after interaction: hierarchy should remain clear without outlining every surface. Do not compensate with a large shadow around everything.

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

**Verify motion state by state, including the reverse.** For a shared visual, compare the final moving and first docked frames; for a scene-to-scene handoff, verify the destination is ready behind the outgoing surface (RC.25 §5–6). For controls actually present, walk A → B → A; open, partly close and reopen an accordion; open a selector, choose and close; and open then dismiss a detail with both X and Escape. Verify one intermediate rendered frame for each real entrance and exit in ordinary motion. The absence of an overlay on close is functional, not evidence of an exit transition. Keep the native dialog and animated surface present until the exit finishes, unless a tested discrete transition preserves the frame; use the same close pathway for X and Escape. On rapid retarget, start from the current drawn state and cancel stale completion callbacks. Keep the existing keyboard focus behavior, chosen state and return path. Reduced motion can skip animation; never make content or controls disappear. Use inline SVG for icon-only affordances, even arrows or crosses that happen to look monochrome in your desktop browser; verify the rendered appearance on iOS if available.

For a substantial expressive site, inventory the transitions present in the brief (RC.26 additionally covers actual section seams, scroll/rail interactions, autonomous hero loops and shared artwork windows): page entry, hero to later section, changing a view, expanding details, opening an overlay, closing it and returning. Assign each important handoff one visible continuation: the same image or subject stays anchored, the selection marker moves, or a surface or background tone continues across the seam. Use a quiet entry for the title and next surface rather than hiding the entire page until a load animation finishes. For full page or client-side route changes, do not leave people staring at a frozen or empty screen; let the outgoing and incoming states overlap briefly when supported and keep navigation native if the browser cannot animate it. Preserve URL, history and focus as needed. For local tab changes or two sections of one page, prefer a synchronized CSS or JavaScript handoff, not navigation workarounds.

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

**Check transfer without attachments.** Compare the same brief and model with only this Markdown across unlike jobs. For a release comparison, use RC.26's transfer benchmark and isolate model/mode/resource differences; do not run extra benchmarks during ordinary site delivery unless requested. In a product study, check art and response together; in an archive, check whether the collection does the explaining and filtering restores position; in an architectural comparison, check fixed landmarks, useful details and the last choice after rapid switches. A visually clean screenshot alone is not a pass. Compare a reachable action and at least one actual state change. No visual reference or external dependency is a required input.

When a browser is available, open the real entry point. Inspect actual frames at desktop, 390 px and 320 px; inspect the shortest target height as well. Use the main path with keyboard and direct controls; verify no horizontal overflow, missing assets, clipped focus, or label overlap. Inspect the opening without the brand color: does the layout still make the subject and main action obvious?

**Mandatory state and hit-target regression.** For a multi-scale spatial journey, also apply the applicable RC.25 §9 and RC.26 §12 gates; check both the new opening and previously accepted downstream views. A newly added upstream state must not hide a downstream regression. Capture or inspect rest, hover, held pointer-down, release/click, selected, keyboard focus, selected + keyboard focus, and focus restoration after an overlay closes. Reject any ordinary perimeter ring that appears only during or after interaction; trace computed outline, border changes, spread shadows, pseudo-elements, native tap/focus defaults and renderer strokes. Check the non-perimeter cue under keyboard-only navigation and forced colors separately. On touch, do not count emulated hover as an interaction pass.

For dense selectors, moving controls or spatial targets, test actual mouse movement/down/up at the visible target center and exposed edges, then a neighboring target, rapid alternation and a tap on a narrow viewport. Include a target near the stage boundary, a crowded/overlapping region and a target after resize, camera movement or return when applicable. At a settled pose, compare the semantic hit region before hover, during pointer-down and after release; it must not jump due to feedback. During an intentional scene move, verify hit geometry tracks the visible frame, or clearly suspend only the unavailable targets while retaining direct alternatives. Use actual input coordinates and event delivery (`elementFromPoint`/computed bounds for DOM, the renderer's actual pick result for 3D); do not force clicks, call handlers directly or select DOM elements programmatically as proof of pointer reliability. For each intended activation assert the exact object ID and one resulting action, not just that some view changed. Verify drag-away/cancel, keyboard activation, and rapid retargeting without unintended or duplicate selection. Fix mismatched IDs, overlapping hit regions, CSS transform overrides or intercepting layers before shipping. If browser or real touch testing is unavailable, report the missing evidence rather than claiming these gates passed.

For scroll scenes, record the start, a useful intermediate frame, end and the same intermediate point on reversal. For a continuous collection, additionally check native sustained wheel/touch across nested regions, both end boundaries, direct navigation during travel, automatic detail and any requested magnetic settling. If hidden scroll chrome, edge compression or a fluid section boundary is present, inspect its actual visible geometry and focused controls at both extremes (RC.26 §3–7, §12). Check that the landmark stays stable and that neither the framing nor the highlight hides something needed to compare. At the shortest test viewport, verify the primary controls fit as designed; then check the same task after enabling reduced motion and that choosing an item does not change scroll position. Try fast reversal, exit or skip the tour, and test offline when required. For other interfaces, verify one non-default choice, an edit and a return without lost state.

For authored motion, verify separate things rather than one “feels smooth” check: stop mid-scroll and watch only the title blur settle; reverse from the middle and check the same geometry and control visibility; switch options twice before the capsule settles and check it travels from where it was. Confirm the finish survives direct inspection and return. Check the actual visible copy without giving points for a clean source: remove notes about building, filler claims, and any labels that merely restate the neighboring text.

Before delivery, look at **the worst frame**, not the prettiest: the busiest phone crop, the pose with the most overlap, and the action immediately after closing detail. For an expressive scene, inspect the opening, a working midpoint, the end and the same midpoint in reverse. Mark a pass only if the subject is readable, the action is available and the transition teaches something specific. When something fails, fix in this order: access or state loss; clarity of the subject; continuity of motion; cosmetic polish. Re-render and retest the failing width and one adjacent width. If polish is the remaining weakness, make a focused second pass on one distinction you can see, such as a legible silhouette, better light, or less competing chrome. Stop when the checks pass, or report the remaining compromise. Remove any final section that merely restates the interaction, but verify the scene still reaches its end and releases cleanly.

Do one concrete repair from evidence before calling the page done when a defect is visible: e.g., remove a duplicate caption that pushes a control below the fold, preserve contrast at the end of a comparison, or correct a jump on return. Repeat the affected check. Do not invent a failure to satisfy this step. Without a browser, review the state transitions, CSS and geometry and name the missing evidence.

**Mandatory information and control subtraction.** In repeated spatial labels, inspect every projected label; remove optional failed world-space markings if the direct selector already provides their meaning. In order summaries and legends, test both empty and populated states (RC.25 §7). In every main state, temporarily remove each doubtful readout, caption, badge, mode switch and secondary action from the actual interface. Retain it only if the visitor loses a required fact, a meaningful decision, an accessible path or a distinct useful action. A renderer diagnostic or internal test value is not a visitor benefit. If an alternative selector already completes the task, verify that it remains usable while the main scene is visible and after simulated rendering failure; do not ship an unnecessary toggle just to reach that same selector. Reinspect the resulting desktop and phone compositions without filling the freed space, and verify the complete primary workflow again.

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
