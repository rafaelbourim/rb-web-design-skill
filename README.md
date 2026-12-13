# RB Web Design

[Português](README.pt-BR.md) · [Release notes](docs/release.md) · [Sources](docs/references.md)

**Current approved standalone chat guide: [RC26](https://github.com/rafaelbourim/rb-web-design-skill/blob/preview/0.11.0/previews/0.11.0/RB-Web-Design-for-Chat-0.11.0-rc.26.md).** Attach the Markdown to a regular chat alongside your brief. See the [RC1–RC26 timeline](https://github.com/rafaelbourim/rb-web-design-skill/tree/preview/0.11.0/previews/0.11.0) for earlier snapshots. The installable 0.10.0 release remains available separately.

RB Web Design is a set of instructions for building and reviewing web interfaces. Start with the visitor's task, follow the project's visual references, and finish by testing the path in a browser.

## What it does

- **New pages:** choose what the visitor should see and do first before setting type, color, imagery or motion.
- **Refinements:** compare with the approved version at the same size and state. Keep working details and discard changes that make the design or the task worse.
- **Interactive products:** design real states for selection, review, editing and recovery. Recheck the task on a narrow screen and with a keyboard.
- **Motion and media:** define what a scene should reveal, then test framing, interruption, reverse movement, reduced motion and a fallback.
- **Release review:** record what was verified, what remains uncertain and which revision is ready. The skill doesn't publish or access accounts.

## Choose how to use it

Download the format you need from [Releases](../../releases). No service account or API key is required by the skill itself.

| Where | How |
| --- | --- |
| **ChatGPT or another regular chat** | Attach `RB-Web-Design-for-Chat-0.10.0.md` with your brief and approved references. If you only have the chat ZIP, extract it and attach the Markdown file. If the chat can read ZIP contents, you can also ask it to open and follow that file inside the archive. This provides context for the conversation; it does not install anything. |
| **Codex on your computer** | Extract the skill ZIP, then copy the full `rb-web-design/` folder to `.agents/skills/rb-web-design/` inside your project. Invoke `$rb-web-design` or mention it by name. Start a new task if the skill doesn't appear. |
| **Codex Cloud** | Commit that same `.agents/skills/rb-web-design/` directory to the repo and branch used by the task. Start the task there and mention the skill. The files on your own computer do not sync automatically. Browser checks need a browser in the task environment. |
| **Claude Code** | Copy the complete skill folder to `.claude/skills/rb-web-design/` and invoke `/rb-web-design`. |
| **Gemini CLI** | Copy the complete skill folder to `.agents/skills/rb-web-design/` or `.gemini/skills/rb-web-design/`. Check discovery with `/skills list`, then name the skill in your request. |
| **A host with portable plugin import** | Use the skills-only plugin ZIP where custom package import is available. A ZIP in a regular chat does not install a plugin. This project is not listed in a plugin catalog. |

Documentation: [ChatGPT file uploads](https://help.openai.com/en/articles/8555545-uploading-files-and-audio-to-chatgpt), [Codex skills](https://learn.chatgpt.com/docs/build-skills), [Claude Code](https://code.claude.com/docs/en/skills), [Gemini CLI](https://geminicli.com/docs/cli/skills/), and [portable plugin packaging](https://developers.openai.com/plugins/build/plugins).

Example prompt:

> Use RB Web Design on this booking flow. Keep the approved header and typography. Make the user able to choose, review and change an appointment. Test a non-default selection on a phone width and by keyboard. Tell me what you could not verify.

## Example and checks

See the [fictional library pickup demo](examples/library-pickup/README.md) for a complete flow and documented browser checks. The [visual review rubric](evals/visual-craft-rubric.md) is a separate tool for assessing the output, not a published comparison of models.

The installable source lives in [`rb-web-design/`](rb-web-design/). To build and check the packages, use Python 3.10+ and Node.js 20+:

```sh
python -m unittest discover -s evals -v
node --test evals/scene-seek.test.mjs
python scripts/package.py out
```

The optional helpers check receipts and manage video seeking. They do not run automatically on installation and cannot certify visual quality or accessibility.

## Credits and licensing

RB Web Design by Rafael Bourim. Reading sources are listed separately; their files are not included. This release is public on GitHub; it does not carry an open-source redistribution license.
