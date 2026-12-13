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
