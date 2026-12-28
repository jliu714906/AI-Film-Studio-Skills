"""Local production tools. Input manifests and existing outputs are never overwritten."""
import argparse
import html
import json
import sys
from pathlib import Path
from string import Template

# Keep managed installations clean when this CLI imports the adjacent validator.
if __name__ == "__main__":
    sys.dont_write_bytecode = True
from check_manifest import check, load_manifest, parse_fps

ROOT = Path(__file__).resolve().parents[1]
STATUS = {"draft": "草稿", "ready": "待审", "blocked": "受阻",
          "unverified": "待核实", "approved": "已批"}
STAGES = ["立项", "剧本", "资产", "镜头策划", "小样", "批量", "后期", "总验收", "宣发"]


def validate(data):
    errors = check(data)
    if errors:
        raise ValueError("\n".join(errors))
    return data


def draft(args):
    fps = int(args.fps) if args.fps.isascii() and args.fps.isdecimal() else args.fps
    shots = []
    cursor = 0
    for i, length in enumerate(args.frames, 1):
        shots.append({
            "id": f"{args.episode}-S{i:03}", "version": "v1", "status": "draft",
            "start_frame": cursor, "end_frame": cursor + length,
            "asset_ids": ["L01"], "asset_versions": {"L01": "v1"},
            "title": "", "dramatic_goal": "", "camera": "", "initial_state": "",
            "action_beats": "", "end_state": "", "sound": "", "risk": "",
            "generation_prompt": "",
        })
        cursor += length
    return validate({
        "project_id": args.project, "episode_id": args.episode,
        "title": args.title, "brief": "", "stage": "G0", "fps": fps,
        "target_frames": cursor,
        "assets": [{"id": "L01", "name": "场景待填写", "version": "v1", "approved": False}],
        "shots": shots, "captions": [], "issues": [], "approval_evidence": {},
    })


def clock(frame, rate):
    # Round the absolute frame position once. Never accumulate rounded durations.
    minutes, rem = divmod(round(frame * 1000 / rate), 60000)
    hours, minutes = divmod(minutes, 60)
    secs, ms = divmod(rem, 1000)
    return f"{hours:02}:{minutes:02}:{secs:02}.{ms:03}"


def captions(data, fmt):
    cues = data.get("captions")
    if not isinstance(cues, list) or not cues:
        raise ValueError("captions must be a nonempty list of timed cues")
    rate = parse_fps(data["fps"])
    blocks = ["WEBVTT"] if fmt == ".vtt" else []
    for idx, cue in enumerate(cues, 1):
        a, b = cue["start_frame"], cue["end_frame"]
        lines = cue["text"].strip().splitlines()
        start, end = clock(a, rate), clock(b, rate)
        if start == end:
            raise ValueError(f"cue {idx}: duration below timestamp precision")
        timing = f"{start} --> {end}"
        payload = "\n".join(lines)
        if fmt == ".vtt":
            payload = html.escape(payload, quote=False)
        if fmt == ".srt":
            timing = str(idx) + "\n" + timing.replace(".", ",")
        blocks.append(timing + "\n" + payload)
    return "\n\n".join(blocks) + "\n\n"


def esc(value):
    return html.escape(str(value), quote=True)


def field(record, key, default="待填写"):
    return esc(record.get(key) or default)


def shot_card(shot, idx, rate, issues):
    a, b = shot["start_frame"], shot["end_frame"]
    status = shot["status"]
    rows = "".join(f"<dt>{label}</dt><dd>{field(shot, key)}</dd>"
                   for label, key in (("意图", "dramatic_goal"), ("机位", "camera"),
                                      ("入镜", "initial_state"), ("动作", "action_beats"),
                                      ("出镜", "end_state"), ("声音", "sound"), ("复核", "risk")))
    for key, label in (("media_path", "素材"), ("evidence", "证据")):
        if shot.get(key):
            rows += f"<dt>{label}</dt><dd>{field(shot, key)}</dd>"
    pins = shot.get("asset_versions", {})
    refs = " · ".join(f'{esc(ref)} / {esc(pins.get(ref, "未锁版"))}' for ref in shot["asset_ids"])
    alerts = ""
    for item in issues:
        alerts += (f'<p class="issue">{field(item, "severity")} · {field(item, "id")}　'
                   f'{field(item, "observed", "待补观察")}　{field(item, "owner", "待分派")}'
                   f'　{field(item, "repair", "待定修复")}</p>')
    prompt = ""
    if shot.get("generation_prompt"):
        prompt = (f'<details><summary>单镜提示词</summary><p>{field(shot, "generation_prompt")}</p>'
                  '<button type="button" hidden>复制提示词</button></details>')
    return f"""
    <article id="shot-{idx}">
      <div class="slate">
        <div class="number">{idx:02}</div><strong>{field(shot, "id")}</strong>
        <span>{field(shot, "version")} · {STATUS[status]}</span>
        <div>{a} → {b} f</div><div>{clock(a, rate)} → <br>{clock(b, rate)}</div>
      </div>
      <div class="card"><h2>{field(shot, 'title', shot['id'])}</h2>{alerts}
      <dl>{rows}</dl><p class="refs">{refs}</p>{prompt}</div>
    </article>"""


def board(data):
    rate = parse_fps(data["fps"])
    total = data["target_frames"]
    assets = data["assets"]
    shots = data["shots"]
    open_items = {shot["id"]: [] for shot in shots}
    for issue in data["issues"]:
        if issue["status"] == "open":
            open_items[issue["shot_id"]].append(issue)
    blockers = sum(i["status"] == "open" and i["severity"] in ("P0", "P1")
                   for i in data["issues"])
    timeline, cards = [], []
    for idx, shot in enumerate(shots, 1):
        length = shot["end_frame"] - shot["start_frame"]
        timeline.append(f'<a href="#shot-{idx}" style="flex-grow:{length}">'
                        f'<b>{idx:02}</b> {field(shot, "id")} · <span>{length}&nbsp;f</span></a>')
        cards.append(shot_card(shot, idx, rate, open_items[shot["id"]]))
    register = "".join(f'<li><strong>{field(a, "id")} / {field(a, "version")}</strong>'
                       f'<span>{field(a, "name", "未命名")}</span>'
                       f'<small>{"已冻结" if a["approved"] else "待确认"}</small></li>'
                       for a in assets)
    approvals = " · ".join(esc(g) for g in sorted(data.get("approval_evidence", {}))) or "暂无"
    template = Template((ROOT / "assets/board.html").read_text(encoding="utf-8"))
    return template.substitute(
        title=field(data, "title", data["project_id"]), project=field(data, "project_id"),
        episode=field(data, "episode_id"), brief=field(data, "brief", "待补创作意图"),
        stage=data["stage"] + " " + STAGES[int(data["stage"][1])],
        duration=clock(total, rate), fps=esc(rate), frames=total, count=len(shots),
        approvals=approvals, approved=sum(s["status"] == "approved" for s in shots),
        blockers=blockers, timeline="".join(timeline), cards="".join(cards), register=register)


def main():
    cli = argparse.ArgumentParser(description=__doc__)
    commands = cli.add_subparsers(required=True, dest="command")
    init = commands.add_parser("init", help="create a G0 draft with explicit shot lengths")
    init.add_argument("--project", required=True)
    init.add_argument("--title", default="")
    init.add_argument("--episode", default="E01")
    init.add_argument("--fps", required=True)
    init.add_argument("--frames", type=int, nargs="+", required=True, help="one length per shot")
    init.add_argument("-o", type=Path, required=True)
    for name, help_text in (("board", "render offline HTML"), ("captions", "export .srt / .vtt")):
        parser = commands.add_parser(name, help=help_text)
        parser.add_argument("manifest", type=Path)
        parser.add_argument("-o", type=Path, required=True)
    args = cli.parse_args()
    suffixes = {"init": (".json",), "board": (".html",), "captions": (".srt", ".vtt")}
    try:
        fmt = args.o.suffix.lower()
        if fmt not in suffixes[args.command]:
            raise ValueError(f"expected output extension {suffixes[args.command]}")
        if args.command == "init":
            result = json.dumps(draft(args), ensure_ascii=False, indent=2) + "\n"
        else:
            data = validate(load_manifest(args.manifest))
            result = board(data) if args.command == "board" else captions(data, fmt)
        encoded = result.encode("utf-8")
        with args.o.open("xb") as f:
            f.write(encoded)
    except (ValueError, OSError) as exc:
        cli.exit(1, f"Stopped: {exc}\n")
    print(f"Created {args.o} · planning only, no approval or media verification")


if __name__ == "__main__":
    main()
