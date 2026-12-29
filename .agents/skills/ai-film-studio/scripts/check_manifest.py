"""Check one film-studio manifest. No media, files named as evidence or approvals are verified."""
import json
import math
import re
import sys
from fractions import Fraction
from pathlib import Path


STAGES = tuple(f"G{i}" for i in range(9))
SHOT_STATES = ("draft", "ready", "blocked", "unverified", "approved")


def parse_fps(value):
    """Return an exact frame rate. Reject bool, float and ambiguous decimal strings."""
    if type(value) is int and value > 0:
        return Fraction(value)
    if isinstance(value, str) and re.fullmatch(r"[1-9][0-9]*/[1-9][0-9]*", value):
        return Fraction(value)
    raise ValueError("fps must be a positive integer or a ratio such as 24000/1001")


def _unique_object(pairs):
    obj = {}
    for key, value in pairs:
        if key in obj:
            raise ValueError(f"duplicate JSON key: {key!r}")
        obj[key] = value
    return obj


def _finite_number(token):
    number = float(token)
    if not math.isfinite(number):
        raise ValueError(f"non-finite JSON value: {token}")
    return number


def load_manifest(path):
    """Read a UTF-8 JSON document without silently overwriting repeated keys."""
    try:
        return json.loads(Path(path).read_text(encoding="utf-8-sig"),
                          object_pairs_hook=_unique_object, parse_float=_finite_number,
                          parse_constant=_finite_number)
    except RecursionError as exc:
        raise ValueError("JSON nesting is too deep") from exc


def _text(value):
    return isinstance(value, str) and bool(value.strip())


def _evidence(value):
    return _text(value) and value.strip().lower() not in (
        "unverified", "pending", "tbd", "待核实", "待确认", "未核实"
    )


def _index(records, kind, errors):
    by_id = {}
    for index, record in enumerate(records):
        key = record.get("id")
        if not _text(key) or key in by_id:
            errors.append(f"{kind}s[{index}]: invalid/duplicate {kind} id {key!r}")
        else:
            by_id[key] = record
    return by_id


def _check_shots(shots, assets, total, errors):
    cursor = 0
    for key, shot in shots.items():
        start, end = shot.get("start_frame"), shot.get("end_frame")
        if type(start) is int and type(end) is int:
            if start != cursor or end <= start:
                errors.append(f"{key}: gap, overlap or invalid duration (expected start {cursor})")
            cursor = end
        else:
            errors.append(f"{key}: frame positions must be integers")

        status = shot.get("status")
        if status not in SHOT_STATES:
            errors.append(f"{key}: invalid status")
        if not _text(shot.get("version")):
            errors.append(f"{key}: missing version")
        if status == "approved" and not _evidence(shot.get("evidence")):
            errors.append(f"{key}: approved without evidence")

        refs = shot.get("asset_ids")
        if not isinstance(refs, list) or not refs or not all(_text(r) and r in assets for r in refs):
            errors.append(f"{key}: missing/unknown assets")
            continue
        if len(refs) != len(set(refs)):
            errors.append(f"{key}: duplicate asset reference")
        if status == "approved" and any(assets[r].get("approved") is not True for r in refs):
            errors.append(f"{key}: approved with unfrozen asset")
        if "asset_versions" in shot:
            versions = shot["asset_versions"]
            if not isinstance(versions, dict) or versions.keys() != set(refs):
                errors.append(f"{key}: asset_versions keys must match asset_ids")
            else:
                for ref in refs:
                    if versions[ref] != assets[ref].get("version"):
                        errors.append(f"{key}: asset version mismatch for {ref}")
    if cursor != total:
        errors.append("shot durations do not match target_frames")


def _check_output(m, errors):
    if "width" in m or "height" in m:
        if not all(type(m.get(k)) is int and m[k] > 0 for k in ("width", "height")):
            errors.append("width and height must both be positive integers")
    if "audio_required" in m and type(m["audio_required"]) is not bool:
        errors.append("audio_required must be boolean")

    cues = m.get("captions", [])
    if not isinstance(cues, list):
        errors.append("captions must be a list")
        return
    # Overlap is valid for simultaneous speakers. Order by start, not end.
    previous = 0
    for idx, cue in enumerate(cues, 1):
        if not isinstance(cue, dict):
            errors.append(f"cue {idx}: expected an object")
            continue
        a, b, text = (cue.get(k) for k in ("start_frame", "end_frame", "text"))
        if not (type(a) is int and type(b) is int and previous <= a < b <= m["target_frames"]):
            errors.append(f"cue {idx}: out of order, outside timeline or invalid duration")
        else:
            previous = a
        if not _text(text) or "\0" in text:
            errors.append(f"cue {idx}: missing or invalid text")
        elif not all(line.strip() for line in text.strip().splitlines()):
            errors.append(f"cue {idx}: empty line in cue")


def _check_issues(issues, shots, stage, errors):
    blocked = set()
    for key, issue in issues.items():
        shot_id = issue.get("shot_id")
        severity, status = issue.get("severity"), issue.get("status")
        if severity not in ("P0", "P1", "P2"):
            errors.append(f"{key}: invalid severity")
        if status not in ("open", "closed"):
            errors.append(f"{key}: invalid status")
        if "detected_stage" in issue and issue["detected_stage"] not in STAGES:
            errors.append(f"{key}: invalid detected_stage")
        if status == "closed" and not _evidence(issue.get("retest_evidence")):
            errors.append(f"{key}: closed without retest evidence")
        if not _text(shot_id) or shot_id not in shots:
            errors.append(f"{key}: unknown shot")
            continue
        if status == "open" and severity in ("P0", "P1"):
            blocked.add(shot_id)
            if shots[shot_id].get("status") == "approved":
                errors.append(f"{key}: {shot_id} still approved with an open {severity}")
            if stage in ("G5", "G6", "G7") and issue.get("detected_stage") != stage:
                errors.append(f"{key}: open {severity} must be newly detected at {stage}")
    return blocked


def _check_gates(stage, approvals, assets, shots, blocked, errors):
    if not isinstance(approvals, dict):
        errors.append("approval_evidence must be object")
        return
    index = STAGES.index(stage)
    for gate, evidence in approvals.items():
        if gate not in STAGES[:index + 1]:
            errors.append(f"unknown/future approval: {gate}")
        elif not _evidence(evidence):
            errors.append(f"{gate}: missing approval evidence")

    # G0–G3 can be drafted before approval. Signing a gate always requires
    # the complete chain. Starting the pilot also requires all earlier gates.
    required = index if index >= 4 else 0
    for i, gate in enumerate(STAGES):
        if gate in approvals:
            required = max(required, i + 1)
    for gate in STAGES[:required]:
        if gate not in approvals:
            errors.append(f"missing prerequisite approval evidence: {gate}")
    if required >= 3 and any(a.get("approved") is not True for a in assets.values()):
        errors.append("assets not frozen")

    if blocked and (stage in approvals or stage == "G8"):
        errors.append("unclosed blocking defects")
    if required >= 6:
        for key, shot in shots.items():
            # Post or QC can reopen a shot without pretending it is still approved.
            if key in blocked and shot.get("status") == "blocked":
                continue
            if shot.get("status") != "approved":
                errors.append(f"{key}: not all shots approved")


def check(m):
    """Return structural errors. An empty list does not grant permission to proceed."""
    if not isinstance(m, dict):
        return ["manifest must be an object"]
    errors = []
    for key in ("project_id", "episode_id"):
        if not _text(m.get(key)):
            errors.append(f"missing {key}")
    try:
        parse_fps(m.get("fps"))
    except ValueError as exc:
        errors.append(str(exc))
    total, stage = m.get("target_frames"), m.get("stage")
    if type(total) is not int or total <= 0:
        errors.append("target_frames must be a positive integer")
    if stage not in STAGES:
        errors.append("unknown stage")
    for key in ("assets", "shots", "issues"):
        records = m.get(key)
        if not isinstance(records, list) or not all(isinstance(x, dict) for x in records):
            errors.append(f"{key} must be a list of objects")
    if errors:
        return errors

    assets = _index(m["assets"], "asset", errors)
    shots = _index(m["shots"], "shot", errors)
    issues = _index(m["issues"], "issue", errors)
    if not shots:
        errors.append("no shots")
    for key, asset in assets.items():
        if not _text(asset.get("version")):
            errors.append(f"{key}: missing asset version")
        if type(asset.get("approved")) is not bool:
            errors.append(f"{key}: approved must be boolean")
    _check_shots(shots, assets, total, errors)
    _check_output(m, errors)
    blocked = _check_issues(issues, shots, stage, errors)
    _check_gates(stage, m.get("approval_evidence", {}), assets, shots, blocked, errors)
    return errors


def main(argv):
    if len(argv) != 1:
        print("Usage: python check_manifest.py manifest.json")
        return 2
    try:
        data = load_manifest(argv[0])
    except (OSError, ValueError) as exc:
        print(f"ERROR: {exc}")
        return 2
    errors = check(data)
    if errors:
        print("FAIL\n" + "\n".join("- " + e for e in errors))
        return 1
    print("PASS: structural checks only; actual media and approvals remain to be verified.")
    for issue in data["issues"]:
        if issue["severity"] in ("P0", "P1") and issue["status"] == "open":
            print(f"BLOCKED: {issue['id']} {issue['shot_id']} {issue['severity']}")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
