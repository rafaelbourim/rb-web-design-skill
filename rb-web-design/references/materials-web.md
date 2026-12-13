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
