# UI finishing

Use this pass when a page works but feels unrefined, and before delivering any new visible interface. Structure and art direction set the idea. Finishing carries it through every visible detail. Preserve useful behavior and approved identity: an awkward control does not justify moving the whole flow. On a refinement, keep only the changes that win the matched comparison in [Review and release](review-and-release.md).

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
