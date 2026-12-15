# RB Web Design

[Português](README.pt-BR.md) · [Releases](../../releases) · [Sources](docs/references.md)

**A web-design skill for AI agents that refuses generic pages.**

RB Web Design starts with the visitor's decision, gives the page a visual point of view, keeps the main action impossible to miss, and proves the whole task in a browser — including on a narrow phone screen.

I built it through 32 iterations so far because I kept seeing the same split: pages that looked polished but buried the action, and pages that worked but could belong to any business. This skill is my attempt to make an agent care about both at once.

It is under constant refinement. Every real website, critique and polish pass feeds the next version. The goal is to keep improving it until no meaningful improvement is left — and until then, no version is treated as final.

![Desktop opening of the fictional Juniper Public Library pickup example](examples/library-pickup/opening-1440.png)

<p align="center">
  <img src="examples/library-pickup/changed-320.png" alt="The same fictional library pickup flow at 320 pixels wide, after changing branch and time" width="320">
</p>

*Fictional example, built to test the flow. It is not a client site and nothing is reserved or sent.*

## Try it in one minute

### In a regular chat

Download the latest standalone Markdown guide from [Releases](../../releases), attach it to the chat, and add your brief. Nothing is installed.

> Use RB Web Design for a short page for a dental clinic. Put the treatment choice and WhatsApp request where they are easy to see and tap. Keep it to three or four screens. Test a non-default choice at phone width and tell me what you could not verify.

### In an agent that supports skills

Download the installable skill ZIP from [Releases](../../releases), extract it, and copy the complete `rb-web-design/` folder into the skills directory used by your host:

| Host | Project location | Invoke |
| --- | --- | --- |
| Codex | `.agents/skills/rb-web-design/` | `$rb-web-design` |
| Claude Code | `.claude/skills/rb-web-design/` | `/rb-web-design` |
| Gemini CLI | `.agents/skills/rb-web-design/` or `.gemini/skills/rb-web-design/` | Name the skill in your request |

For cloud tasks, commit the skill folder to the repository and branch the task uses. Files on your computer do not sync automatically. Browser checks require a browser in the task environment.

No API key or service account is required by the skill itself.

## The three gates

### 1. The transplant test

Swap the name, image and accent color for an unrelated business. If the first screen still works in exactly the same way, it is still generic. Change the subject, framing or interaction until the page depends on the real business.

### 2. The decision is not a footnote

When a page asks someone to choose, book, request a quote or send a message, that choice belongs where it can be seen and used. Large, labelled and easy to tap. Repeated at decision points. Never packed into the footer and left for the visitor to hunt down.

### 3. Proof, not a pretty screenshot

Finish the visitor's task in the real entry point. Test a non-default choice, editing, confirmation, keyboard focus, reduced motion and horizontal overflow at 320px, 390px and desktop widths when applicable. Say plainly what could not be verified.

## What it helps with

- **New pages:** choose what the visitor sees and does first before type, color, imagery or motion.
- **Short commercial sites:** start with three to five screens and cut anything that does not help someone decide or act.
- **Refinements:** compare against the approved version at the same size and state; keep what already works.
- **Interactive flows:** design selection, review, editing, error and recovery as real states.
- **Motion and media:** make movement explain order, position, state or evidence, then return attention to the decision.
- **Reference-led work:** transfer judgment from a reference without copying its identity, layout, images or code.

## How it works

1. **Contract.** Name the visitor, their decision, the real facts behind the offer and the observable result.
2. **Compete on structure.** Compare the obvious route with an alternative that changes what appears first or how state moves through the flow.
3. **Direct the first frame.** Build one rendered slice for desktop and phone before spreading the language across the page.
4. **Put the decision to work.** Keep the choice alive through review, editing and confirmation.
5. **Finish separately.** After the layout works, repair type, grouping, optical alignment, edges and visible states.
6. **Prove it.** Run the task, measure overflow and label missing evidence honestly.

The installable source lives in [`rb-web-design/`](rb-web-design/). Its main file is intentionally short; detailed guidance loads from [`rb-web-design/references/`](rb-web-design/references/) only when the task needs it.

## Example and checks

The [Juniper Public Library pickup example](examples/library-pickup/README.md) is fictional and runs offline. Its browser checks cover branch and time changes, unavailable choices, review, focus, a no-JavaScript fallback and widths from 320px to 1440px. Touch was emulated; Safari, Firefox, screen readers and physical phones were not tested for that example.

The [visual review rubric](evals/visual-craft-rubric.md) is a tool for assessing output. It is not a published ranking of models.

To run the repository checks:

```sh
python -m unittest discover -s evals -v
node --test evals/scene-seek.test.mjs
python scripts/package.py out
```

Python 3.10+ and Node.js 20+ are used for packaging and checks. The optional helpers do not run automatically on installation and cannot certify visual quality or accessibility.

## Versions

RB Web Design currently has two tracks:

- **Standalone chat guide:** the latest release candidate is RC32. It is one Markdown file for a regular chat.
- **Installable skill:** version 0.10.0 is the separate packaged skill for agent hosts.

Release candidates are for testing. They are not presented as stable releases or as measured improvements across models. See [Releases](../../releases) and the [release notes](docs/release.md).

## References

The workflow was informed by public writing, talks and standards listed in [Sources](docs/references.md). No third-party source code, presets, photos, course files or media are bundled.

When you bring a reference, template or component into a project, check its license and record what you are transferring: composition, rhythm, material or behavior. Do not copy protected identity, layout, imagery, text or code.

## Roadmap

- More small, reproducible examples in different kinds of businesses.
- Public before-and-after tests using the same brief and viewport.
- Clearer installation paths as skill hosts mature.
- Community examples with permission, context and comparable captures.

## Contributing

Issues with a concrete brief, a failing viewport, a confusing instruction or a reproducible example are especially useful. Please do not submit client material, private data or third-party assets without permission.

## License

RB Web Design is by Rafael Bourim and is released under the [MIT License](LICENSE). You may use, copy, modify and redistribute it, including commercially, as long as the copyright and license notices are kept.
