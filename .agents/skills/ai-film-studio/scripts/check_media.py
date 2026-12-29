"""Compare one local video with a manifest. Requires ffprobe on PATH."""

import json
import re
import subprocess
import sys
from pathlib import Path

if __name__ == "__main__":
    sys.dont_write_bytecode = True  # Leave the installed skills unchanged.
from check_manifest import check, load_manifest, parse_fps


TIMEOUT = 120
FORMATS = "mov,mp4,m4a,3gp,3g2,mj2,matroska,webm,avi,mxf,mpegts,mpeg,flv"
SCOPE = ("Technical comparison only. Constant frame rate, display rotation, audio "
         "content, sync, creative quality and release approval remain unverified.")


def local_file(name):
    if str(name).startswith(("//", "\\\\")) or "://" in str(name):
        raise ValueError("Use a local file path")
    path = Path(name).expanduser().resolve()
    if not path.is_file():
        raise ValueError(f"Not a local file: {path}")
    return path


def probe(path):
    # Avoid network protocols and playlist demuxers, even for misleading extensions.
    command = [
        "ffprobe", "-v", "error", "-protocol_whitelist", "file",
        "-format_whitelist", FORMATS, "-count_frames", "-show_entries",
        "stream=codec_type,avg_frame_rate,width,height,nb_read_frames:"
        "stream_disposition=attached_pic", "-of", "json", "-i", str(path),
    ]
    result = subprocess.run(command, stdin=subprocess.DEVNULL, capture_output=True,
                            timeout=TIMEOUT, encoding="utf-8", errors="replace")
    # A decoder error can be reported on stderr even with a zero exit code.
    if result.returncode or result.stderr.strip():
        raise ValueError(f"ffprobe error ({result.returncode}): {result.stderr.strip()[:400]}")
    data = json.loads(result.stdout)
    streams = data.get("streams") if isinstance(data, dict) else None
    if not isinstance(streams, list) or not all(
            isinstance(s, dict) and isinstance(s.get("codec_type"), str) for s in streams):
        raise ValueError("Missing or invalid ffprobe stream information")
    return streams


def compare(manifest, streams):
    videos = []
    for stream in streams:
        if stream["codec_type"] == "video":
            flags = stream.get("disposition")
            if not isinstance(flags, dict) or flags.get("attached_pic") not in (0, 1):
                raise ValueError("Cannot distinguish a video stream from cover art")
            if not flags["attached_pic"]:
                videos.append(stream)
    if len(videos) > 1:
        raise ValueError(f"Ambiguous input: {len(videos)} video streams excluding cover art")
    actual = {"audio_tracks": sum(s["codec_type"] == "audio" for s in streams)}
    if not videos:
        return actual, ["No video stream excluding cover art"]
    video = videos[0]
    frames = str(video.get("nb_read_frames"))
    if not re.fullmatch(r"[1-9][0-9]*", frames):
        raise ValueError("ffprobe did not report a positive nb_read_frames")
    for key in ("width", "height"):
        if type(video.get(key)) is not int or video[key] <= 0:
            raise ValueError(f"Unknown video {key}")
        actual[key] = video[key]
    actual["frames"] = int(frames)
    actual["avg_fps"] = str(parse_fps(video.get("avg_frame_rate")))
    expected = {"frames": manifest["target_frames"], "avg_fps": str(parse_fps(manifest["fps"]))}
    for key in ("width", "height"):
        if key in manifest:
            expected[key] = manifest[key]
    issues = [f"{key}: expected {value}, got {actual[key]}"
              for key, value in expected.items() if actual[key] != value]
    if manifest.get("audio_required") and not actual["audio_tracks"]:
        issues.append("audio_tracks: required but missing")
    return actual, issues


def main(argv):
    report = {"scope": SCOPE, "status": "unverified"}
    code = 2
    try:
        if len(argv) != 2:
            raise ValueError("Usage: python check_media.py manifest.json video.mp4")
        manifest = load_manifest(local_file(argv[0]))
        errors = check(manifest)
        if errors:
            raise ValueError("Invalid manifest: " + " | ".join(errors[:5]))
        path = local_file(argv[1])
        report["file"] = path.name
        actual, issues = compare(manifest, probe(path))
        report.update(actual=actual, issues=issues, status="mismatch" if issues else "match")
        code = 1 if issues else 0
    except subprocess.TimeoutExpired:
        report["issues"] = [f"ffprobe timed out after {TIMEOUT}s"]
    except (OSError, ValueError, RuntimeError) as exc:
        report["issues"] = [str(exc)]
    print(json.dumps(report, indent=2, ensure_ascii=False))
    return code


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8", errors="backslashreplace")
    sys.exit(main(sys.argv[1:]))
