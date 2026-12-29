import copy
import importlib.util
import json
import subprocess
import sys
import tempfile
import unittest
from fractions import Fraction
from pathlib import Path

studio = Path(__file__).resolve().parents[1] / ".agents/skills/ai-film-studio"
script = studio / "scripts/check_manifest.py"
spec = importlib.util.spec_from_file_location("checker", script)
mod = importlib.util.module_from_spec(spec)
spec.loader.exec_module(mod)
base = json.loads((studio / "references/example-manifest.json").read_text(encoding="utf-8"))


def case(stage=3):
    """Example draft or a synthetic project that has entered a later stage."""
    m = copy.deepcopy(base)
    m["stage"] = f"G{stage}"
    if stage >= 4:
        m["approval_evidence"] = {f"G{i}": f"record-{i}" for i in range(stage)}
        for asset in m["assets"]:
            asset["approved"] = True
    if stage >= 6:
        for shot in m["shots"]:
            shot.update(status="approved", evidence="review")
    return m


def defect(status="open", severity="P1"):
    return dict(id="x", shot_id="E01-S001", severity=severity, status=status)


class TestManifest(unittest.TestCase):
    def test_good(self):
        self.assertEqual(mod.check(case()), [])

    def test_overlap(self):
        m = case()
        m["shots"][1]["start_frame"] = 110
        self.assertTrue(mod.check(m))

    def test_unknown_asset(self):
        m = case()
        m["shots"][0]["asset_ids"] = ["missing"]
        self.assertTrue(mod.check(m))

    def test_approved_without_evidence(self):
        m = case()
        m["shots"][0]["status"] = "approved"
        self.assertTrue(mod.check(m))

    def test_bypass(self):
        m = case()
        m["stage"] = "G5"
        self.assertTrue(mod.check(m))

    def test_closed_without_retest(self):
        m = case()
        m["issues"] = [defect("closed")]
        self.assertTrue(mod.check(m))

    def test_blocking_defect(self):
        m = case(8)
        m["issues"] = [defect(severity="P0")]
        self.assertIn("unclosed blocking defects", mod.check(m))

    def test_bad_shapes(self):
        self.assertTrue(mod.check({"shots": [42]}))

    def test_frame_rate(self):
        m = case()
        m["fps"] = "24000/1001"
        self.assertEqual(mod.parse_fps(m["fps"]) * 1001, 24000)
        self.assertEqual(mod.check(m), [])
        self.assertEqual(mod.parse_fps(24), Fraction(24))
        for value in (True, 0, -1, 23.976, "23.976", "24", "24/0", "0/1", "-2/1", [], {}):
            with self.subTest(value=value):
                m["fps"] = value
                self.assertTrue(mod.check(m))

    def test_no_type_confusion(self):
        for field, value in (("start_frame", False), ("end_frame", 120.0), ("status", {}),
                             ("asset_ids", [{}]), ("id", []), ("version", "  ")):
            with self.subTest(field=field):
                m = case()
                m["shots"][0][field] = value
                self.assertTrue(mod.check(m))
        m = case()
        m["assets"][0]["approved"] = 1
        self.assertTrue(mod.check(m))

    def test_output_specs(self):
        m = case()
        m.update(width=1080, height=1920, audio_required=False)
        self.assertEqual(mod.check(m), [])
        for update in ({"width": 1080}, {"height": 1920}, {"width": True, "height": 12},
                       {"width": 10, "height": 0}, {"audio_required": 1}):
            with self.subTest(update=update):
                self.assertTrue(mod.check(dict(case(), **update)))

    def test_caption_overlap(self):
        m = case()
        m["captions"] = []
        self.assertEqual(mod.check(m), [])
        m["captions"] = [dict(start_frame=0, end_frame=20, text="雨声"),
                         dict(start_frame=0, end_frame=13, text="等等！"),
                         dict(start_frame=8, end_frame=240, text="你\n回来了？")]
        self.assertEqual(mod.check(m), [])
        m["captions"].reverse()
        self.assertTrue(mod.check(m))

    def test_bad_caption(self):
        m = case()
        cue = dict(start_frame=12, end_frame=17, text="雨声")
        for captions in (None, {}, [True], [{}], [dict(cue, start_frame=False)],
                         [dict(cue, end_frame=241)], [dict(cue, start_frame=17)],
                         [dict(cue, text="a\0b")], [dict(cue, text="  ")],
                         [dict(cue, text="a\r\n  \r\nb")], [dict(cue, text=["a"])]):
            with self.subTest(captions=captions):
                self.assertTrue(mod.check(dict(m, captions=captions)))

    def test_asset_versions(self):
        m = case(8)
        shot = m["shots"][0]
        shot["asset_versions"] = {"C01": "v1", "S01": "v1"}
        self.assertEqual(mod.check(m), [])
        m["assets"][0]["version"] = "v2"
        self.assertIn("E01-S001: asset version mismatch for C01", mod.check(m))
        for pins in (None, [], {"C01": "v2"}, {"C01": "v2", "S01": "v1", "extra": "v1"}):
            with self.subTest(pins=pins):
                shot["asset_versions"] = pins
                self.assertTrue(mod.check(m))

    def test_duplicates(self):
        for field in ("assets", "shots", "issues"):
            with self.subTest(field=field):
                m = case()
                m["issues"] = [defect()]
                m[field].append(m[field][0])
                self.assertTrue(mod.check(m))
        m = case()
        m["shots"][0]["asset_ids"].append("C01")
        self.assertTrue(mod.check(m))

    def test_nonempty_evidence(self):
        for value in (True, ["xx"], {"path": "xx"}, "   ", "待核实", "UNVERIFIED"):
            with self.subTest(value=value):
                m = case(8)
                m["shots"][0]["evidence"] = value
                m["approval_evidence"]["G3"] = value
                m["issues"] = [dict(defect("closed"), retest_evidence=value)]
                self.assertEqual(len(mod.check(m)), 3)

    def test_every_gate(self):
        for stage in range(9):
            with self.subTest(stage=stage):
                m = case(stage)
                self.assertEqual(mod.check(m), [])
                if stage >= 4:
                    del m["approval_evidence"][f"G{stage - 1}"]
                    self.assertTrue(mod.check(m))

    def test_partial_and_out_of_order_approvals(self):
        m = case()
        m["approval_evidence"] = {"G0": "brief"}
        self.assertEqual(mod.check(m), [])
        for gate in ("G2", "G4", "G9"):
            with self.subTest(gate=gate):
                m["approval_evidence"] = {"G0": "brief", gate: "record"}
                self.assertTrue(mod.check(m))

    def test_promised_asset_freeze(self):
        m = case(4)
        m["assets"][0]["approved"] = False
        self.assertIn("assets not frozen", mod.check(m))
        m["stage"] = "G3"
        del m["approval_evidence"]["G3"]
        self.assertIn("assets not frozen", mod.check(m))

    def test_shot_approval_gate(self):
        m = case(5)
        self.assertEqual(mod.check(m), [])
        m["approval_evidence"]["G5"] = "signed"
        self.assertTrue(mod.check(m))
        for stage in (6, 7, 8):
            with self.subTest(stage=stage):
                m = case(stage)
                m["shots"][0]["status"] = "draft"
                self.assertTrue(mod.check(m))

    def test_issue_during_work_blocks_signoff(self):
        for stage in (3, 4, 5, 6, 7):
            with self.subTest(stage=stage):
                m = case(stage)
                m["shots"][0]["status"] = "blocked"
                m["issues"] = [dict(defect(), detected_stage=m["stage"])]
                self.assertEqual(mod.check(m), [])
                m["approval_evidence"][m["stage"]] = "signed"
                self.assertIn("unclosed blocking defects", mod.check(m))

    def test_issue_cannot_carry_over(self):
        m = case(5)
        m["issues"] = [dict(defect(), detected_stage="G4")]
        self.assertTrue(mod.check(m))
        m["issues"][0].update(status="closed", retest_evidence="review-2")
        self.assertEqual(mod.check(m), [])
        m["issues"][0].update(status="open", detected_stage="G5")
        m["shots"][0].update(status="approved", evidence="review")
        self.assertTrue(mod.check(m))

    def test_optional_issue(self):
        m = case(8)
        m["issues"] = [defect(severity="P2")]
        self.assertEqual(mod.check(m), [])


class TestCLI(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.path = Path(temp.name) / "台账.json"

    def run_cli(self, data, code):
        self.path.write_text(data, encoding="utf-8-sig")
        result = subprocess.run([sys.executable, "-B", str(script), str(self.path)],
                                text=True, capture_output=True)
        self.assertEqual(result.returncode, code, result.stdout + result.stderr)
        self.assertNotIn("Traceback", result.stderr)
        return result.stdout

    def test_json_reader(self):
        self.assertIn("PASS", self.run_cli(json.dumps(case()), 0))
        self.assertIn("FAIL", self.run_cli("{}", 1))
        self.assertIn("duplicate JSON key", self.run_cli('{"shot":{"id":"a","id":"b"}}', 2))
        for token in ("NaN", "Infinity", "-Infinity", "1e999", "{"):
            with self.subTest(token=token):
                self.assertIn("ERROR", self.run_cli(token, 2))

    def test_draft_warning(self):
        m = case()
        m["issues"] = [defect()]
        self.assertIn("BLOCKED: x E01-S001 P1", self.run_cli(json.dumps(m), 0))


if __name__ == "__main__":
    unittest.main()
