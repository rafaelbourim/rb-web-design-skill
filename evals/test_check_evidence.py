import importlib.util
from pathlib import Path
import struct
import tempfile
import unittest
import zlib

ROOT=Path(__file__).resolve().parents[1]
spec=importlib.util.spec_from_file_location("check_evidence",ROOT/"rb-web-design/scripts/check_evidence.py")
module=importlib.util.module_from_spec(spec)
spec.loader.exec_module(module)

def png_chunk(kind, body):
    data = kind + body
    return struct.pack(">I", len(body)) + data + struct.pack(">I", zlib.crc32(data))


def image(path, width):
    rows = bytes((1 + 3 * width) * 2)
    chunks = (
        png_chunk(b"IHDR", struct.pack(">IIBBBBB", width, 2, 8, 2, 0, 0, 0)),
        png_chunk(b"IDAT", zlib.compress(rows)),
        png_chunk(b"IEND", b""),
    )
    path.write_bytes(module.PNG_SIGNATURE + b"".join(chunks))

class ReviewTests(unittest.TestCase):
    def setUp(self):
        temp=tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.root=Path(temp.name)
        self.data={"mode":"refine","baseline":"approved A","task":"Reuse config", "entrypoint":"lab.html",
                   "responsive":True,"checks":[{"id":"primary-path","status":"passed","observation":"Saved and restored 8,000 particles"}]}
        for w in (390,740,1280):
            name=str(w)+".png"
            image(self.root/name,w)
            self.data["checks"].append({"id":name,"kind":"viewport",
                                        "status":"passed","observation":"No visual cutoff",
                                        "width":w,"artifact":name})

    def test_consistent_receipt(self):
        self.assertEqual(module.check(self.data,self.root),([],[]))

    def test_missing_evidence_is_not_a_pass(self):
        self.data["checks"].pop()
        errors,pending=module.check(self.data,self.root)
        self.assertFalse(errors)
        self.assertTrue(pending)

    def test_outside_path_rejected(self):
        self.data["checks"][-1]["artifact"]="../private.png"
        errors,_=module.check(self.data,self.root)
        self.assertIn("escapes",errors[0])

    def test_wrong_image_size_rejected(self):
        self.data["checks"][-1]["width"]=1024
        errors,_=module.check(self.data,self.root)
        self.assertIn("image width",errors[0])

    def test_existing_project_needs_baseline(self):
        self.data.pop("baseline")
        errors,_=module.check(self.data,self.root)
        self.assertIn("baseline",errors[0])

    def test_a_not_run_path_is_not_a_pass(self):
        self.data["checks"][0]["status"]="not-run"
        errors,pending=module.check(self.data,self.root)
        self.assertFalse(errors)
        self.assertTrue(any("primary-path" in p for p in pending))

    def test_truncated_png_is_rejected(self):
        sample = self.root / "390.png"
        sample.write_bytes(sample.read_bytes()[:33])
        errors, _ = module.check(self.data, self.root)
        self.assertTrue(any("end marker" in error for error in errors))

    def test_wrong_responsive_type_is_rejected(self):
        self.data["responsive"] = "true"
        errors, _ = module.check(self.data, self.root)
        self.assertIn("responsive must be boolean", errors)

    def test_non_string_observation_cannot_substitute_for_proof(self):
        self.data["checks"][0]["observation"] = {"guess": "probably works"}
        errors, pending = module.check(self.data, self.root)
        self.assertTrue(errors)
        self.assertTrue(any("primary-path" in message for message in pending))

    def test_malformed_choice_is_reported(self):
        self.data["mode"] = []
        errors, _ = module.check(self.data, self.root)
        self.assertTrue(errors)
