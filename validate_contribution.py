# /// script
# requires-python = ">=3.10"
# ///
"""Contribution autocheck: verify that every run file is complete, traceable,
and honestly scored.

For each runs/*.json this checks:
  1. Schema — required raw fields present (timestamp, config, usage, raw
     output, reasoning, response_model, duration, instance reference).
  2. Traceability — the referenced instance file exists and the timestamp
     parses (model drift: models change behind a stable name, so every run
     must be datable and carry the provider-reported served model).
  3. Score integrity — the stored score is RECOMPUTED from the stored raw
     output_text against the instance's clues/truth and must match.

Usage:
    uv run validate_contribution.py               # all runs
    uv run validate_contribution.py runs/x.json   # specific files
Exit code 0 = all pass.
"""
from __future__ import annotations

import json
import sys
from datetime import datetime
from pathlib import Path

from eval_harness import extract_json, xl_reference_instance
from scoring import score_answer

ROOT = Path(__file__).parent

REQUIRED_TOP = ["timestamp", "instance_id", "run_index", "config", "batch_id",
                "duration_s"]
REQUIRED_CONFIG = ["provider", "model", "effort", "max_tokens", "condition"]
REQUIRED_RESULT = ["output_text", "reasoning_text", "usage", "raw_content",
                   "stop_reason", "response_model", "score"]
# fields whose recomputed value must equal the stored one
SCORE_KEYS = ["edge_accuracy", "correct", "missing", "wrong", "total",
              "legal", "valid", "identical"]


def load_instance(rec: dict) -> dict | None:
    if rec["instance_id"] == "xl_reference":
        return xl_reference_instance()
    path = ROOT / "instances" / f"{rec['instance_id']}.json"
    return json.loads(path.read_text(encoding="utf-8")) if path.exists() else None


def check_run(path: Path) -> list[str]:
    errs = []
    try:
        rec = json.loads(path.read_text(encoding="utf-8"))
    except json.JSONDecodeError as e:
        return [f"not valid JSON: {e}"]

    rec.setdefault("instance_id", "xl_reference")  # earliest runs predate field
    for k in REQUIRED_TOP:
        if k not in rec:
            errs.append(f"missing field: {k}")
    for k in REQUIRED_CONFIG:
        if k not in rec.get("config", {}):
            errs.append(f"missing config.{k}")
    try:
        datetime.fromisoformat(rec.get("timestamp", ""))
    except ValueError:
        errs.append(f"timestamp not ISO 8601: {rec.get('timestamp')!r}")

    if "error" in rec:  # a recorded provider failure is a valid contribution
        return errs

    for k in REQUIRED_RESULT:
        if k not in rec:
            errs.append(f"missing field: {k}")
    usage = rec.get("usage") or {}
    for k in ("input_tokens", "output_tokens"):
        if usage.get(k) is None:
            errs.append(f"missing usage.{k}")
    if not rec.get("raw_content"):
        errs.append("raw_content is empty — raw response payload is required")

    inst = load_instance(rec)
    if inst is None:
        errs.append(f"instance file not found: instances/{rec['instance_id']}.json")
        return errs

    # score integrity: recompute from the stored raw output
    stored = rec.get("score") or {}
    if rec.get("refused"):
        return errs
    parsed = extract_json(rec.get("output_text", ""))
    if parsed is None:
        if stored.get("edge_accuracy") is not None:
            errs.append("output_text is unparseable but a score is stored")
        return errs
    fresh = score_answer(parsed, inst["people"], inst["clues_text"], inst["truth"])
    for k in SCORE_KEYS:
        if k in stored and fresh.get(k) != stored.get(k):
            errs.append(f"score mismatch on {k}: stored={stored.get(k)} "
                        f"recomputed={fresh.get(k)}")
    if not any(k in stored for k in SCORE_KEYS):
        errs.append("score present but carries no checkable metric")
    return errs


def main() -> None:
    files = ([Path(a) for a in sys.argv[1:]] if len(sys.argv) > 1
             else sorted((ROOT / "runs").glob("*.json")))
    bad = 0
    for f in files:
        errs = check_run(f)
        if errs:
            bad += 1
            print(f"FAIL {f.name}")
            for e in errs:
                print(f"     - {e}")
    print(f"\n{len(files) - bad}/{len(files)} run files pass")
    sys.exit(1 if bad else 0)


if __name__ == "__main__":
    main()
