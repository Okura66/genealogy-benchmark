# /// script
# requires-python = ">=3.10"
# ///
"""Recompute the score of every run from its stored raw output.

Scores are derived data: the raw model output in each run file is the evidence,
the score is a function of it. When the answer extractor or the scorer changes,
this script re-derives every score in place. Raw fields are never touched.

    uv run rescore.py --dry-run    # report what would change
    uv run rescore.py              # rewrite the score field where it differs
"""
from __future__ import annotations

import argparse
import json
from pathlib import Path

from eval_harness import extract_json, xl_reference_instance
from scoring import score_answer

ROOT = Path(__file__).parent


def instance_for(rec: dict) -> dict | None:
    iid = rec.get("instance_id", "xl_reference")
    if iid == "xl_reference":
        return xl_reference_instance()
    p = ROOT / "instances" / f"{iid}.json"
    return json.loads(p.read_text(encoding="utf-8")) if p.exists() else None


def main() -> None:
    ap = argparse.ArgumentParser(description="Recompute scores from raw outputs")
    ap.add_argument("--dry-run", action="store_true")
    args = ap.parse_args()

    changed = []
    for f in sorted((ROOT / "runs").glob("*.json")):
        rec = json.loads(f.read_text(encoding="utf-8"))
        if "error" in rec or rec.get("refused"):
            continue
        inst = instance_for(rec)
        if inst is None:
            print(f"SKIP {f.name}: instance not found")
            continue

        parsed = extract_json(rec.get("output_text", ""))
        if parsed is None:
            fresh = {"verdict": "unparseable output"}
        else:
            fresh = score_answer(parsed, inst["people"], inst["clues_text"],
                                 inst["truth"])
        old = rec.get("score") or {}
        if old == fresh and rec.get("parsed_ok") == (parsed is not None):
            continue

        changed.append((f.name, old.get("verdict"), old.get("edge_accuracy"),
                        fresh.get("verdict"), fresh.get("edge_accuracy")))
        if not args.dry_run:
            rec["score"] = fresh
            rec["parsed_ok"] = parsed is not None
            f.write_text(json.dumps(rec, indent=2, ensure_ascii=False,
                                    default=str), encoding="utf-8")

    for name, ov, oa, nv, na in changed:
        print(f"{name}\n    {ov} ({oa}) -> {nv} ({na})")
    verb = "would change" if args.dry_run else "rescored"
    print(f"\n{len(changed)} run file(s) {verb}")


if __name__ == "__main__":
    main()
