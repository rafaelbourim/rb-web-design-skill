# Task, UI and states

A control needs a verb, a state and evidence. “Glass” becomes “Set refraction, see a changed ray path, export the setting, restore it from the file.” State includes a default and the effects of errors. Separate a visual switch from real transactional behavior.

For each important path, write:
1. **Entry and expectation:** what the user sees and expects to happen.
2. **Inputs:** defaults, range, meaningful minimum/maximum, valid but extreme text, empty or unavailable data.
3. **Action and evidence:** the visible before/after and, when relevant, persistence or a usable output.
4. **Recovery:** back, undo, retry, cancel, reload or invalid import without losing good state.
5. **Alternative input:** keyboard, touch and pointer, including external keyboard on narrow screens.

Implement navigation and forms with native controls unless the product genuinely requires custom interaction. A custom widget must define focus entry, order, keyboard handling, dismissal and focus restoration. Error messages should name a correction next to the field; async work must not mask a stale or duplicate operation as success. A disabled control should not be the only explanation of what is missing.

For a lab or configurable product, test each engine control with an observable input pair, not just a changed number beside a slider. Test preset round-trip at non-default values; validate schema/version and reject unknown or invalid values without partially mutating the scene. A glass effect whose fallback only approximates the material must be labeled, not presented as pixel-identical.

Apply an exported configuration in a second, newly mounted instance if reuse is claimed. Restore the first instance independently; shared state can make reloading there pass by accident.

When a new intent interrupts a transition or operation, test what happens on
the first interruption and the next interaction, including Escape and focus
return where relevant. When typing can race async results, confirm that an old
response cannot replace a newer one. For nested scrollable controls, test that
operating a control keeps the surrounding page predictable.

## Keep transactional choices connected

If a service, product or time is presented as selectable, using that choice must
enter the next step with the exact selection shown. If a card is information
only, do not style its whole surface like an action. Avoid two visually
equivalent paths backed by separate form state.

Define dependencies before editing: when a service change invalidates a slot,
clear only the dependent slot, explain the change, and leave unrelated valid
inputs intact. When the changed value is still valid, preserve it. From a review
screen, an edit returns to the relevant control and then rejoins review. Keep
keyboard focus on the acted-on control when it remains, or move it to the
meaningful heading/control in the new step when it disappears. Do not let focus
fall to the document body. Confirmation must show the final selection, not a
stale copy of the first attempt. A simulated form must not send anything.

For overlay placement, use the viewport and the real clipping container.
Specify when it flips, shrinks or switches to a sheet. A modal must trap
focus deliberately and restore it to an appropriate target. A nonmodal
popover should not steal focus back from an outside control the visitor chose.
For tabs, separate focus from selection if following focus would start
expensive work; arrow keys explore, Enter/Space commits. Color and the moving
underline must not be the only selected-state cue.

## Make a dependent choice discoverable

Immediately after the longest upstream choice, test the smallest supported
phone viewport in its new state. If the next control has appeared below the
fold, put a short continuation cue beside the upstream group. Move focus or
scroll only when the person explicitly activates the cue; arrow navigation
must not eject them from their choice. A page with no horizontal overflow
can still fail this check.

## Browser history and volatile information

When a multi-step or routed task promises continuity, return from review or
detail using the browser Back button, then go forward again. Restore valid
choices and orient the person after navigation without sending a second
request that mutates data. Recheck anything that may have expired, such as a
pickup slot or price. If it changed, explain which choice needs attention and
retain the rest. Restoration can return the old document rather than mount a
new one; report whether that specific cache behavior was tested.

## Feedback without moving focus

For a result count, saved state or recoverable error, show a visible message
next to the action. When the message needs an announcement, verify the final
result after fast consecutive actions without moving focus or announcing an
outdated result. A live region observed in the DOM is not proof that assistive
technology spoke it. Record the reader and browser used, or mark speech as
untested.

## Prove what the interface says happened

For each consequential action, record **action → visible response → actual
effect → what stays intact on failure or edit**. Keep it to one line per
action. Verify the destination or domain state, not just an animation,
banner or success message. For example: change an order option → updated
total in the order summary → the new option and its price appear at review
→ an unavailable option leaves the last valid selection and unrelated
items intact. Check a rapid repeat where it could duplicate a change.

If the site offers choices about optional storage or tracking, check the
behavior they control. In a fresh browser context, inspect relevant
requests and storage before choosing, after refusal and, if supported, after
changing the choice. A dismissed banner is not evidence that optional
requests stopped. Do not add tracking, a consent banner or a vendor merely
to run this check, and do not present this test as legal certification.

## Ordering as a scene, operational argument

- The final act is ordering: allergy or restriction flagged immediately, an
  extra suggested before sending without insistence (contained upsell), and a
  memorable completion scene with an estimated time. People remember the
  peak and the ending, so an important action always earns a closing scene
  that shows it was completed.
- Present the project by its operational result — orders without phone
  calls, the kitchen receiving them directly, a higher ticket — not by
  "beautiful website". This applies to portfolio and outreach alike.
