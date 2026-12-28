import json
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

MAIN = Path(__file__).resolve().parents[1] / ".agents/skills/ai-film-studio"
EXAMPLE = MAIN/"references/rain-noodles.json"


class Studio(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)
        self.source = self.root/"雨夜 稿件.json"
        self.data = json.loads(EXAMPLE.read_text(encoding="utf-8"))

    def run_tool(self, *args, code=0):
        result = subprocess.run([sys.executable, str(MAIN/"scripts/studio.py"), *args],
                                encoding="utf-8", errors="replace", capture_output=True,
                                cwd=self.root, timeout=15)
        self.assertEqual(result.returncode, code, result.stderr)
        self.assertNotIn("Traceback", result.stderr)
        return result

    def save(self):
        self.source.write_text(json.dumps(self.data), encoding="utf-8")

    def test_create_and_render(self):
        self.run_tool("init", "--project", "unit", "--episode", "E02", "--fps",
                      "24000/1001", "--frames", "24", "48", "-o", self.source)
        data = json.loads(self.source.read_text(encoding="utf-8"))
        self.assertEqual(data["fps"], "24000/1001")
        self.assertEqual(data["stage"], "G0")
        self.assertFalse(data["assets"][0]["approved"])
        self.assertEqual(data["shots"][1]["id"], "E02-S002")
        self.assertEqual(data["shots"][1]["start_frame"], 24)
        self.run_tool("board", self.source, "-o", "board.html")
        self.assertIn("00:00:03.003", (self.root/"board.html").read_text(encoding="utf-8"))

    def test_refuse_overwrite(self):
        shutil.copyfile(EXAMPLE, self.source)
        self.run_tool("init", "--project", "new", "--fps", "24", "--frames", "10",
                      "-o", self.source, code=1)
        self.assertEqual(self.source.read_bytes(), EXAMPLE.read_bytes())

    def test_no_invalid_output(self):
        for fps, length in (("0", "24"), ("29.97", "10"), ("24", "-1")):
            self.run_tool("init", "--project", "x", "--fps", fps, "--frames", length,
                          "-o", self.source, code=1)
            self.assertFalse(self.source.exists())
        self.data["shots"][0]["end_frame"] = 0
        self.save()
        self.run_tool("board", self.source, "-o", "bad.html", code=1)
        self.assertFalse((self.root/"bad.html").exists())

    def test_escaped_board_and_open_issue(self):
        self.data.update(title="<img onerror=bad>", issues=[
            dict(id="Q01", shot_id="E01-S002", severity="P1", status="open",
                 observed="</p><script>bad()</script>")])
        self.save()
        self.run_tool("board", self.source, "-o", "board.html")
        doc = (self.root/"board.html").read_text(encoding="utf-8")
        self.assertIn("&lt;img onerror=bad&gt;", doc)
        self.assertNotIn("<script>bad", doc)
        self.assertIn("P0 / P1 共 1 项", doc)
        self.assertIn("00:00:15.000", doc)
        self.assertEqual(doc.count("<article "), 3)
        self.assertEqual(doc.count("<summary>单镜提示词"), 3)

    def test_subtitles(self):
        self.run_tool("captions", EXAMPLE, "-o", "out.srt")
        srt = (self.root/"out.srt").read_text(encoding="utf-8")
        self.assertIn("2\n00:00:02,083 --> 00:00:03,667\n[伞扣轻响]", srt)
        self.data["captions"][0]["text"] = "A & B\n<未完>"
        self.save()
        self.run_tool("captions", self.source, "-o", "out.vtt")
        vtt = (self.root/"out.vtt").read_text(encoding="utf-8")
        self.assertTrue(vtt.startswith("WEBVTT\n\n00:00:00.000 --> 00:00:01.750"))
        self.assertIn("A &amp; B\n&lt;未完&gt;", vtt)

    def test_empty_or_submillisecond(self):
        self.data["fps"] = 5000
        for cues in ([], [{"start_frame": 0, "end_frame": 1, "text": "x"}]):
            self.data["captions"] = cues
            self.save()
            self.run_tool("captions", self.source, "-o", "bad.srt", code=1)
            self.assertFalse((self.root/"bad.srt").exists())
