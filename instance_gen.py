# /// script
# requires-python = ">=3.10"
# dependencies = ["python-sat"]
# ///
"""Generate benchmark instances: random tree -> minimized clue set with
SAT-proven uniqueness -> independent re-validation -> instances/<id>.json.

Each instance file is self-contained (people, clue texts, structured clues,
ground truth, generator params, stats) so any run can be replayed and traced.

Usage:
    uv run instance_gen.py --count 20 --min-people 29 --max-people 33
"""
from __future__ import annotations

import argparse
import json
import random
from datetime import datetime, timezone
from pathlib import Path

import satgen
from indep_check import check, no_cycle, parse
from satgen import NONLOCAL, big_tree, build, is_unique, render

# Minisat22's Windows binding segfaults (0xC0000005) on some instances;
# CaDiCaL is stable and gives identical SAT/UNSAT answers.
from pysat.solvers import Cadical153
satgen.Minisat22 = Cadical153

INSTANCES_DIR = Path(__file__).parent / "instances"


def gen_one(seed: int, args) -> dict | None:
    """One attempt: returns the instance dict, or None if size/uniqueness fails."""
    truth = big_tree(args.generations, args.branching, args.remarriage, seed)
    if not (args.min_people <= len(truth) <= args.max_people):
        return None
    rng = random.Random(seed)
    people = sorted(truth)
    kept, sat_calls = build(truth, rng, sat_budget=args.sat_budget)
    if not is_unique(people, kept, truth):
        return None

    clues = list(kept)
    rng.shuffle(clues)
    texts = [render(c) for c in clues]

    # independent validation: parse the delivered text and check vs truth
    parsed = parse(texts, people)
    ok, bad = check(parsed, {p: truth[p] for p in people}, people)
    assert ok, f"seed {seed}: independent check failed on {bad}"
    assert no_cycle({p: truth[p] for p in people}), f"seed {seed}: cycle in truth"

    n_direct = sum(1 for c in clues if c[0] in ("founder", "both", "parent"))
    n_nonlocal = sum(1 for c in clues if c[0] in NONLOCAL)
    return {
        "id": f"gen{args.generations}b{args.branching}_s{seed}",
        "created": datetime.now(timezone.utc).isoformat(),
        "generator": {
            "seed": seed,
            "generations": args.generations,
            "branching": args.branching,
            "remarriage": args.remarriage,
            "sat_budget": args.sat_budget,
            "sat_calls_used": sat_calls,
            "uniqueness": "SAT-proven (model found, blocking clause, UNSAT)",
        },
        "people": people,
        "clues_text": texts,
        "clues_structured": [list(c) for c in clues],
        "truth": {k: sorted(v) for k, v in truth.items()},
        "prompt": satgen.prompt(people, texts),
        "stats": {
            "n_people": len(people),
            "n_founders": sum(1 for p in people if not truth[p]),
            "n_edges": sum(len(v) for v in truth.values()),
            "n_clues": len(clues),
            "n_direct": n_direct,
            "n_nonlocal": n_nonlocal,
            "n_indirect": len(clues) - n_direct - n_nonlocal,
        },
    }


def main() -> None:
    ap = argparse.ArgumentParser(description="Generate benchmark instances")
    ap.add_argument("--count", type=int, default=20)
    ap.add_argument("--generations", type=int, default=4)
    ap.add_argument("--branching", type=int, default=3)
    ap.add_argument("--remarriage", type=float, default=0.35)
    ap.add_argument("--min-people", type=int, default=29)
    ap.add_argument("--max-people", type=int, default=33)
    ap.add_argument("--sat-budget", type=int, default=700)
    ap.add_argument("--start-seed", type=int, default=1000)
    args = ap.parse_args()

    INSTANCES_DIR.mkdir(exist_ok=True)
    made, seed = 0, args.start_seed
    while made < args.count:
        try:
            inst = gen_one(seed, args)
        except Exception as e:  # a bad tree shape can break clue building
            print(f"seed {seed}: skipped ({type(e).__name__}: {e})", flush=True)
            seed += 1
            continue
        if inst is None:
            seed += 1
            continue
        path = INSTANCES_DIR / f"{inst['id']}.json"
        path.write_text(json.dumps(inst, indent=2, ensure_ascii=False),
                        encoding="utf-8")
        s = inst["stats"]
        print(f"[{made + 1}/{args.count}] {path.name}  people={s['n_people']} "
              f"edges={s['n_edges']} clues={s['n_clues']} "
              f"(direct={s['n_direct']}, nonlocal={s['n_nonlocal']}) "
              f"sat_calls={inst['generator']['sat_calls_used']}", flush=True)
        made += 1
        seed += 1


if __name__ == "__main__":
    main()
