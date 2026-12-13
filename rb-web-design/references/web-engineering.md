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
