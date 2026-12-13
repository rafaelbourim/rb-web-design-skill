from importlib.util import module_from_spec, spec_from_file_location
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest

spec = spec_from_file_location("check_scene", Path(__file__).resolve().parents[1] / "rb-web-design/scripts/check_scene.py")
module = module_from_spec(spec)
spec.loader.exec_module(module)


def receipt():
    return dict(scene="pour-pilsen", visitor_job="recognize pour", revision="test",
                **{kind: {key: {"status": "pass", "observation": f"fixture {key}"} for key in keys}
                   for kind, keys in module.NEEDED.items()})


class SceneReceiptTest(unittest.TestCase):
    def test_complete_receipt(self):
        self.assertEqual(module.check(receipt(), Path.cwd()), ([], []))

    def test_first_and_last_alone_never_pass(self):
        data = receipt()
        del data["clip"]["middle"]
        data["clip"]["playback"]["status"] = "not-run"
        self.assertEqual(module.check(data, Path.cwd()), ([], ["clip.middle: missing", "clip.playback: not-run"]))

    def test_mobile_cut_is_incomplete(self):
        data = receipt()
        data["site"]["mobile"] = {"status": "fail", "observation": "Glass foot was clipped."}
        self.assertEqual(module.check(data, Path.cwd()), ([], ["site.mobile: fail"]))

    def test_artifact_path_and_empty_evidence(self):
        data = receipt()
        with TemporaryDirectory() as tmp:
            root = Path(tmp).resolve()
            data["site"]["mobile"]["artifact"] = "mobile.png"
            (root / "mobile.png").write_bytes(b"fixture")
            self.assertEqual(module.check(data, root), ([], []))
            data["site"]["mobile"]["artifact"] = "../not-a-project-file"
            data["site"]["mobile"]["observation"] = ""
            errors, _ = module.check(data, root)
            self.assertEqual(len(errors), 2)
