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

Compare before, mid-transition and after in the actual browser. Test fast
scroll or direct anchor navigation if relevant. Give reduced motion an
equivalent still, cut, shorter fade or static outline. Do not infer real
device smoothness from a desktop software render. See
[Materials on the web](materials-web.md) and [Web engineering](web-engineering.md).

On a review, link every motion recommendation to a reproducible moment and distinguish measured work from hypotheses.

For generated or filmed assets, use [Cinematic media production](cinematic-media.md) before implementing the final timeline.
