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
