# Review and release

## Make feedback reproducible

A screenshot, voice note or annotated clip should become a bounded fix: **entry point + viewport/state + observed problem + expected result + what must remain unchanged**. For example: “At 390 px, in the pour scene at mid-scroll, keep the glass and spout fully visible; keep the approved header and order flow.” Verify the original failure, compare before and after at matching sizes and retest neighbors. Treat “fill the image area” as a composition request, not permission to cover the subject or reduce text contrast. Test the most crowded state and verify the real destination of the final action.

Keep polish distinct from proof. A finished-looking graphic cannot imply verified product effects. A button linking away is a handoff; do not describe it as your own checkout or reservation integration. A visual draft stays labeled as such wherever it could be mistaken for live functionality.

## Retain work that already wins

Use this gate when refining an existing design, particularly when the feedback targets one screen, component or transition. Work in a reversible preview based on the named approved revision. Start with a **keep/change list**: identify two or three existing outcomes that must survive and the precise fault a change is meant to fix. A requirement is locked until the user changes it; an unlocked detail can still be better in the original.

Compare the same entry point, viewport, content and component state. For scroll-driven media, compare equivalent points, the return path and the edge between the asset and its backdrop. For a task, keep the same inputs and verify the same outcome. Do not judge a comparison by its prettiest still or change the brief to make a candidate look better.

Decide separately for each candidate change:

| Decision | Evidence |
|---|---|
| Keep the original | The candidate adds decoration, changes a locked trait, or loses a useful behavior or stronger composition. |
| Keep the revision | It fixes the named problem; neighboring states still work and the retained qualities survive. |
| Defer | A needed state, timing or device could not be verified. Mark it as untested and keep the known-good version. |

Discard a losing change without throwing away a separate improvement. Keep a narrow change if it is the only improvement. When nothing improves, leave the design unchanged.

**Example:** On a restaurant site with an approved scroll scene, keep the frame direction, black backdrop and product silhouette. Compare the same order with the same extras at phone and desktop sizes. Reject a new scene background if it exposes the video edges, even if the cart styling also improved. Keep an isolated cart legibility fix if the item, extras, subtotal, focus and close behavior still work. Capture the scene and the populated cart, not the empty shell.

## Separate preview, approval and maintenance

- Make the actual testable entry point portable. An offline review bundle can be opened locally; shared preview may require an access-controlled link. Keep the preview, approved revision and production deploy distinct.
- Choose hosting for the actual stack, domains, access model, handoff and ongoing costs, not for a tutorial sponsor. Scope credentials to one project; use the platform's secrets store or scoped deployment connection. Never store host credentials in repository files, project prompts, or artifacts delivered for review. Keep normal permission boundaries.
- Before an authorized publication, check final URLs, domain/HTTPS, expected indexing/visibility, mobile and desktop action paths, network failures and the previous known-good revision for rollback. The deployment candidate must be identifiable, independently of the conversation that made it.
- Treat maintenance as small versioned changes with regression checks and a repeatable handoff. A follow-up message is not release permission, and an update to a live site must not silently ship every unreviewed change.

See [Evidence and release](evidence.md) for the existing RB verification receipt.
