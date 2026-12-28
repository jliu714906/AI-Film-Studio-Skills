import io
import json
import shutil
import subprocess
import sys
import tempfile
import unittest
from contextlib import redirect_stdout
from pathlib import Path
from unittest.mock import patch


studio = Path(__file__).resolve().parents[1] / ".agents/skills/ai-film-studio"
scripts = studio / "scripts"
example = studio / "references/example-manifest.json"
with patch.object(sys, "path", [str(scripts), *sys.path]):
    import check_media as media


def video(**overrides):
    return dict({"codec_type": "video", "width": 160, "height": 90, "avg_frame_rate": "24/1",
                 "nb_read_frames": "240", "disposition": {"attached_pic": 0}}, **overrides)


class Media(unittest.TestCase):
    def setUp(self):
        self.m = media.load_manifest(example)

    def test_exact_rate_and_optional_fields(self):
        self.m["fps"] = "24000/1001"
        actual, issues = media.compare(self.m, [video(avg_frame_rate="48000/2002")])
        self.assertEqual(actual["avg_fps"], "24000/1001")
        self.assertEqual(issues, [])
        # 23.976 is close but does not equal 24000/1001.
        self.assertTrue(media.compare(self.m, [video(avg_frame_rate="2997/125")])[1])
        self.m["audio_required"] = False
        self.assertFalse(media.compare(self.m, [video(avg_frame_rate="24000/1001"),
                                               {"codec_type": "audio"}])[1])

    def test_mismatches(self):
        self.m.update(width=90, height=160, audio_required=True)
        actual, issues = media.compare(self.m, [video(nb_read_frames="239", nb_frames="240")])
        self.assertEqual(actual["frames"], 239)
        self.assertEqual(len(issues), 4)

    def test_cover_and_ambiguity(self):
        cover = video(disposition={"attached_pic": 1})
        self.assertTrue(media.compare(self.m, [cover])[1])
        self.assertFalse(media.compare(self.m, [cover, video()])[1])
        with self.assertRaisesRegex(ValueError, "Ambiguous"):
            media.compare(self.m, [video(), video()])

    def test_missing_measurements(self):
        for stream in (video(disposition=None), video(avg_frame_rate="0/0"),
                       video(nb_read_frames="N/A", nb_frames="240"), video(height=0)):
            with self.subTest(stream=stream), self.assertRaises(ValueError):
                media.compare(self.m, [stream])

    def test_only_valid_local_inputs_are_probed(self):
        with patch.object(media.subprocess, "run") as run:
            for args in ([], [example, "https://example.invalid/a.mp4"],
                         [example, "//server/a.mp4"], [example, studio],
                         [scripts/"check_media.py", example]):
                with self.subTest(args=args), redirect_stdout(io.StringIO()):
                    self.assertEqual(media.main(args), 2)
            run.assert_not_called()

    def test_probe_errors(self):
        for result in (FileNotFoundError("ffprobe"), subprocess.TimeoutExpired("ffprobe", 120),
                       subprocess.CompletedProcess([], 0, "{}", "decode error"),
                       subprocess.CompletedProcess([], 0, "broken", ""),
                       subprocess.CompletedProcess([], 0, '{"streams":[{}]}', ""),
                       subprocess.CompletedProcess([], 1, "", "error")):
            output = io.StringIO()
            with self.subTest(result=result), patch.object(media.subprocess, "run",
                    side_effect=[result]) as run, redirect_stdout(output):
                self.assertEqual(media.main([example, example]), 2)
                self.assertEqual(json.loads(output.getvalue())["status"], "unverified")
                self.assertEqual(run.call_args.kwargs["timeout"], 120)
                args = run.call_args.args[0]
                self.assertEqual(args[args.index("-protocol_whitelist") + 1], "file")
                self.assertIn("-count_frames", args)

    @unittest.skipUnless(shutil.which("ffmpeg") and shutil.which("ffprobe"),
                         "requires ffmpeg and ffprobe")
    def test_local_mp4(self):
        with tempfile.TemporaryDirectory() as tmp:
            folder = Path(tmp)
            clip = folder/"测试 clip.mp4"
            manifest = folder/"input.json"
            # Copy CLI entry points so cache checks do not depend on the repo state.
            for name in ("check_media.py", "check_manifest.py"):
                shutil.copyfile(scripts/name, folder/name)
            subprocess.run([
                "ffmpeg", "-v", "error", "-f", "lavfi", "-i", "color=s=160x90:r=24000/1001:d=1",
                "-f", "lavfi", "-i", "anullsrc=r=48000:cl=mono:d=1",
                "-c:v", "mpeg4", "-c:a", "aac", str(clip)
            ], check=True, timeout=30)
            self.m.update(width=160, height=90, audio_required=True, target_frames=24,
                          fps="24000/1001")
            self.m["shots"][0]["end_frame"] = self.m["shots"][1]["start_frame"] = 12
            self.m["shots"][1]["end_frame"] = 24

            def run():
                manifest.write_text(json.dumps(self.m), encoding="utf-8")
                result = subprocess.run([sys.executable, str(folder/"check_media.py"),
                                         str(manifest), str(clip)], encoding="utf-8",
                                        capture_output=True, timeout=30)
                self.assertEqual(result.stderr, "")
                self.assertFalse((folder/"__pycache__").exists())
                return result.returncode, json.loads(result.stdout)

            code, report = run()
            self.assertEqual((code, report["status"]), (0, "match"))
            self.assertEqual(report["actual"], {"avg_fps": "24000/1001", "frames": 24,
                                               "width": 160, "height": 90, "audio_tracks": 1})
            self.m["fps"] = 24
            code, report = run()
            self.assertEqual((code, report["status"]), (1, "mismatch"))
            self.assertEqual(report["issues"], ["avg_fps: expected 24, got 24000/1001"])
            clip.write_bytes(b"not a movie")
            code, report = run()
            self.assertEqual((code, report["status"]), (2, "unverified"))


if __name__ == "__main__":
    unittest.main()
