# /// script
# requires-python = ">=3.10"
# ///
"""Build the compact JSON blob embedded in cards/study_report.html.

Emits one record per run plus instance metadata and clue-type prevalence, so
the report can compute every figure client-side without re-reading runs/.

    uv run report_data.py            # writes cards/study_data.json
"""
from __future__ import annotations

import json
from collections import Counter
from pathlib import Path

from model_card import PRICING, run_cost

ROOT = Path(__file__).parent
CAMPAIGNS = ("study", "gen25", "gen38")

# satgen's structured clue kinds -> the names indep_check/parse emits
KIND_ALIAS = {"or_parent": "either", "sameparents": "sametwo",
              "sibling": "sib", "halfsib": "half"}
# which constraint kinds need reasoning over the whole assignment
NONLOCAL = {"n_children", "n_founders", "childless"}


def verdict_class(v: str) -> str:
    if v == "ok":
        return "identical"
    if v in ("model error", "erreur du modele"):
        return "legal_wrong"
    if v in ("malformed answer", "reponse malformee", "unparseable output"):
        return "malformed"
    return "failed"


def main() -> None:
    runs, unpriced = [], set()
    for f in sorted((ROOT / "runs").glob("*.json")):
        r = json.loads(f.read_text(encoding="utf-8"))
        if r.get("tag") not in CAMPAIGNS:
            continue
        s = r.get("score") or {}
        violated = s.get("first_violated_clue")
        # A missing PRICING entry must not silently become $0.00 — that would
        # deflate the report's total-cost tile and its cost-per-run means.
        c = run_cost(r)
        if c is None:
            unpriced.add(r["config"]["model"])
        runs.append({
            "m": r["config"]["model"],
            "tag": r["tag"],
            "i": r["instance_id"],
            "k": r["run_index"],
            "acc": s.get("edge_accuracy"),
            "cls": verdict_class(s.get("verdict", "failed")),
            "identical": bool(s.get("identical")),
            "valid": bool(s.get("valid")),
            "violated": violated.split(" ")[0] if violated else None,
            "rt": (r.get("usage") or {}).get("reasoning_tokens"),
            "ot": (r.get("usage") or {}).get("output_tokens"),
            "dur": r.get("duration_s"),
            "cost": None if c is None else round(c, 4),
            "ts": r.get("timestamp"),
        })

    instances, prevalence = {}, Counter()
    for f in sorted((ROOT / "instances").glob("*.json")):
        inst = json.loads(f.read_text(encoding="utf-8"))
        st = inst["stats"]
        instances[inst["id"]] = {"clues": st["n_clues"], "nonlocal": st["n_nonlocal"],
                                 "people": st["n_people"], "edges": st["n_edges"]}
        for c in inst["clues_structured"]:
            prevalence[KIND_ALIAS.get(c[0], c[0])] += 1

    out = {
        "runs": runs,
        "instances": instances,
        "clue_prevalence": dict(prevalence),
        "nonlocal_kinds": sorted(NONLOCAL),
        "pricing": {m: list(p) for m, p in PRICING.items()},
    }
    dest = ROOT / "cards" / "study_data.json"
    dest.write_text(json.dumps(out, separators=(",", ":")), encoding="utf-8")
    print(f"{dest}  {len(runs)} runs, {len(instances)} instances, "
          f"{sum(prevalence.values())} clues")
    if unpriced:
        print("WARNING: no PRICING entry, cost emitted as null for: "
              + ", ".join(sorted(unpriced)))


if __name__ == "__main__":
    main()
