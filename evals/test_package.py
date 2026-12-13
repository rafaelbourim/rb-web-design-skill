"""Prove archive boundaries and byte-for-byte rebuilds."""
import hashlib
import importlib.util
import json
from pathlib import Path
import tempfile
import unittest
from zipfile import ZipFile

ROOT = Path(__file__).resolve().parents[1]
SPEC = importlib.util.spec_from_file_location("rb_package", ROOT / "scripts/package.py")
PACKAGE = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(PACKAGE)


class PackageTests(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.output = Path(temp.name)
        PACKAGE.build(self.output)

    def test_chat_archive_contains_identical_markdown_and_nothing_executable(self):
        with ZipFile(self.output / f"RB-Web-Design-Chat-{PACKAGE.VERSION}.zip") as zip_file:
            md = f"RB-Web-Design-for-Chat-{PACKAGE.VERSION}.md"
            self.assertEqual(set(zip_file.namelist()), {"START-HERE.txt", md})
            self.assertEqual(zip_file.read(md), (self.output / md).read_bytes())
            for reference in (ROOT / "rb-web-design/references").glob("*.md"):
                heading = reference.read_text(encoding="utf-8").splitlines()[0]
                self.assertIn(heading, zip_file.read(md).decode())

    def test_platform_metadata_and_payload(self):
        with ZipFile(self.output / f"RB-Web-Design-Plugin-{PACKAGE.VERSION}.zip") as plugin, ZipFile(
            self.output / f"RB-Web-Design-Skill-{PACKAGE.VERSION}.zip"
        ) as skill:
            data = json.loads(plugin.read("plugin.json"))
            self.assertEqual(data["name"], "rb-web-design")
            artwork = data["extensions"]["com.openai"]["interface"]["logo"]
            self.assertIn(artwork, plugin.namelist())
            for path in skill.namelist():
                self.assertEqual(skill.read(path), plugin.read("skills/" + path))
                self.assertTrue(path.startswith("rb-web-design/"))
            self.assertEqual(set(plugin.namelist()), {
                "plugin.json", artwork, *("skills/" + name for name in skill.namelist())
            })

    def test_rebuild_is_identical(self):
        with tempfile.TemporaryDirectory() as folder:
            other = Path(folder)
            PACKAGE.build(other)
            for path in self.output.iterdir():
                a = hashlib.sha256(path.read_bytes()).digest()
                b = hashlib.sha256((other / path.name).read_bytes()).digest()
                self.assertEqual(a, b)
