"""Instance-generic scoring for the genealogy benchmark.

Same verdicts and metrics as score_xl.score_answer, but parameterized by
(people, clues, truth) so it works on any generated instance. Clue parsing
and checking reuse indep_check — the validity chain that is independent
from the SAT generator.
"""
from __future__ import annotations

from indep_check import check, no_cycle, parse


def _norm(pred) -> dict[str, frozenset]:
    if isinstance(pred, dict) and "parents" in pred:
        pred = pred["parents"]
    out = {}
    for k, v in pred.items():
        vals = [] if not v else [x for x in v if x not in (None, "", "____", "-")]
        out[str(k).strip()] = frozenset(str(x).strip() for x in vals)
    return out


def score_answer(pred, people: list[str], clues: list[str],
                 truth: dict[str, list[str]]) -> dict:
    """Score a predicted {'parents': {...}} against one instance.

    Returns the score_xl-compatible dict plus first_violated_clue when the
    answer is legal but violates a clue.
    """
    P = _norm(pred)
    T = {k: frozenset(v) for k, v in truth.items()}
    names = set(people)
    problems = []
    for p in people:
        if p not in P:
            problems.append(f"{p} absent")
            continue
        s = P[p]
        if len(s) not in (0, 2):
            problems.append(f"{p}: {len(s)} parents")
        # sorted(): P[p] is a frozenset, so iterating it directly makes the
        # reported `problems` list order vary between interpreter runs, which
        # made rescore.py report spurious no-op changes.
        for x in sorted(s):
            if x not in names:
                problems.append(f"{p}: unknown parent {x!r}")
        if p in s:
            problems.append(f"{p}: own parent")
    legal = (not problems) and no_cycle({k: v for k, v in P.items() if k in names})

    valid, why = False, None
    if legal:
        ok, bad = check(parse(clues, people), {p: P.get(p, frozenset())
                                               for p in people}, people)
        valid, why = ok, bad

    c = m = w = tot = 0
    for person, tp in T.items():
        pp = P.get(person, frozenset())
        tot += len(tp)
        c += len(tp & pp)
        m += len(tp - pp)
        w += len(pp - tp)
    acc = c / tot if tot else 1.0
    identical = all(P.get(k, frozenset()) == v for k, v in T.items())
    verdict = ("BENCH BUG (valid but != reference)" if (valid and not identical)
               else "ok" if identical else
               "model error" if legal else "malformed answer")
    out = {"edge_accuracy": round(acc, 3), "correct": c, "missing": m, "wrong": w,
           "total": tot, "legal": legal, "valid": valid, "identical": identical,
           "verdict": verdict}
    if legal and not valid and why:
        out["first_violated_clue"] = " ".join(str(x) for x in why)
    if problems:
        out["problems"] = problems[:5]
    return out
