"""Build the skill archive, plug-in package and ordinary chat formats."""
import argparse
import hashlib
import json
from pathlib import Path
import re
from zipfile import ZIP_DEFLATED, ZipFile, ZipInfo

ROOT = Path(__file__).resolve().parents[1]
SKILL = ROOT / "rb-web-design"
VERSION = "0.10.0"


def skill_files():
    for directory in (SKILL,):
        for path in sorted(directory.rglob("*")):
            relative = path.relative_to(SKILL)
            if path.is_file() and not path.is_symlink() and not any(
                part.startswith(".") or part == "__pycache__" for part in relative.parts
            ) and path.suffix in {".md", ".py", ".mjs"}:
                yield relative.as_posix(), path.read_bytes()


def zip_files(path, files):
    with ZipFile(path, "w") as archive:
        for name, data in files:
            info = ZipInfo(name)
            info.external_attr = 0o100644 << 16
            archive.writestr(info, data, compress_type=ZIP_DEFLATED)
    with ZipFile(path) as archive:
        if archive.testzip() is not None:
            raise RuntimeError(f"Bad ZIP: {path.name}")


def manifest():
    return {
        "$schema": "https://agent-plugins.org/schemas/1.0.0/plugin.schema.json",
        "name": SKILL.name,
        "version": VERSION,
        "description": "Design, refine, and verify real web interfaces.",
        "author": {"name": "Rafael Bourim"},
        "extensions": {"com.openai": {"interface": {
            "displayName": "RB Web Design",
            "shortDescription": "Web design and UX",
            "longDescription": "Plan, refine and verify web interfaces. Covers visual direction, responsive interactions, motion and evidence. Ships instructions and optional local helpers, not a hosted service.",
            "developerName": "Rafael Bourim",
            "category": "Developer Tools",
            "logo": "assets/rb.svg",
            "composerIcon": "assets/rb.svg",
            "defaultPrompt": "Improve this interface while preserving approved visual details, then test the primary task."
        }}},
    }


def chat_guide():
    def labels(markdown):
        # Relative cross-references become named sections in the same attachment.
        return re.sub(r"\[([^\]]+)\]\((?:references/)?[a-z-]+\.md\)", r"\1", markdown)

    core = (SKILL / "SKILL.md").read_text(encoding="utf-8").split("---", 2)[2].strip()
    refs = sorted((SKILL / "references").glob("*.md"))
    body = "\n\n---\n\n".join(labels(p.read_text(encoding="utf-8").strip()) for p in refs)
    intro = (f"# RB Web Design {VERSION} | Chat guide\n\n"
             "Attach this guide with the brief and approved references. It applies to the "
             "named task only. The installable package includes optional helpers. In an ordinary chat, "
             "do not say you opened files, ran browser checks or published unless you actually did.\n\n")
    return (intro + labels(core) + "\n\n---\n\n" + body + "\n").encode()


def build(output):
    output.mkdir(parents=True, exist_ok=True)
    files = list(skill_files())
    name = f"RB-Web-Design-for-Chat-{VERSION}.md"
    data = chat_guide()
    (output / name).write_bytes(data)
    zip_files(output / f"RB-Web-Design-Chat-{VERSION}.zip", [
        ("START-HERE.txt", f"Extract and attach {name} with your brief. This ZIP does not install anything.\n"),
        (name, data),
    ])
    zip_files(output / f"RB-Web-Design-Skill-{VERSION}.zip",
              ((f"{SKILL.name}/{name}", data) for name, data in files))
    zip_files(output / f"RB-Web-Design-Plugin-{VERSION}.zip", [
        ("plugin.json", json.dumps(manifest(), ensure_ascii=False, indent=2) + "\n"),
        ("assets/rb.svg", (ROOT / "brand" / "rb.svg").read_bytes()),
        *((f"skills/{SKILL.name}/{name}", data) for name, data in files),
    ])
    outputs = sorted(output.glob(f"RB-Web-Design-*-{VERSION}.*"))
    checksums = "".join(f"{hashlib.sha256(p.read_bytes()).hexdigest()}  {p.name}\n" for p in outputs)
    (output / "SHA256SUMS").write_text(checksums, encoding="utf-8", newline="\n")
    print(checksums, end="")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("output", type=Path)
    build(parser.parse_args().output)
