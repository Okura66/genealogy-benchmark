# /// script
# requires-python = ">=3.10"
# ///
"""Generate per-model Markdown cards from the raw run files in runs/.

Scans runs/*.json, groups by model, and writes cards/<model>.md with a
per-run table plus aggregates (score, tokens, duration, cost, std dev)
broken down by effort level.

Usage:
    uv run model_card.py                 # one card per model found in runs/
    uv run model_card.py --model gemini-3.6-flash
"""
from __future__ import annotations

import argparse
import json
import re
import statistics
from datetime import datetime, timezone
from pathlib import Path

RUNS_DIR = Path(__file__).parent / "runs"
CARDS_DIR = Path(__file__).parent / "cards"
INSTANCES_DIR = Path(__file__).parent / "instances"

# The XL reference grid is not a generated instance and carries no stats block,
# so its shape is recorded here (hand-checked; see genealogy_xl.md).
XL_STATS = {"n_people": 31, "n_clues": 38, "n_direct": 0, "n_nonlocal": 14,
            "n_edges": 34}

# USD per 1M tokens (input, output). Extend as models are added; unknown
# models get cost = n/a. Reasoning tokens: billed as output — already
# included in output_tokens for Anthropic/OpenAI, added on top for Gemini.
# Vendor LIST prices, USD per 1M tokens, as (input, output). Transcribed by hand
# from each provider's public pricing page on 2026-07-27 — they are NOT measured
# here and NOT verifiable from runs/, and providers change them without notice.
# Every dollar figure in cards/, README.md and the report is derived from these
# numbers plus the token counts recorded in each run file, so a stale entry
# silently moves published costs. When adding a model, put the source URL and the
# date you read it in your PR description (see CONTRIBUTING.md).
PRICING: dict[str, tuple[float, float]] = {
    "claude-sonnet-5": (3.00, 15.00),
    "claude-opus-5": (5.00, 25.00),
    "claude-haiku-4-5": (1.00, 5.00),
    "gemini-3.6-flash": (1.50, 7.50),
    # 3.7/3.8 read 2026-09-02 from https://ai.google.dev/gemini-api/docs/pricing
    # They list at a promotional $0.75/$3.75 through 2026-12-31, reverting to the
    # figures below on 2027-01-01. Priced here at that standard rate because the
    # gemini-3.6-flash entry above already is, and the three Flash models share an
    # identical price list — one basis keeps $/run comparable between them. Switch
    # all three together or not at all.
    "gemini-3.7-flash": (1.50, 7.50),
    "gemini-3.8-flash": (1.50, 7.50),
    "gemini-3.5-flash": (1.50, 9.00),
    "gemini-3.5-flash-lite": (0.30, 2.50),
    "gemini-3.1-pro-preview": (2.00, 12.00),  # <=200K-token prompts
    "gemini-2.5-flash": (0.15, 1.25),
    "gemini-2.5-pro": (1.25, 10.00),          # <=200K-token prompts
}


def run_cost(rec: dict) -> float | None:
    price = PRICING.get(rec["config"]["model"])
    usage = rec.get("usage") or {}
    if not price or usage.get("input_tokens") is None:
        return None
    billable_out = usage.get("output_tokens") or 0
    if rec["config"].get("provider") == "gemini":
        billable_out += usage.get("reasoning_tokens") or 0
    return (usage["input_tokens"] * price[0] + billable_out * price[1]) / 1e6


def fmt(x, spec=".3f", none="–") -> str:
    return none if x is None else format(x, spec)


def mean_sd(values: list[float]) -> str:
    if not values:
        return "–"
    m = statistics.mean(values)
    if len(values) < 2:
        return f"{m:.3f}"
    return f"{m:.3f} ± {statistics.stdev(values):.3f}"


# runs recorded before the scorer switched to English verdicts
LEGACY_VERDICTS = {
    "erreur du modele": "model error",
    "reponse malformee": "malformed answer",
    "BUG DU BANC (valide mais != référence)": "BENCH BUG (valid but != reference)",
}


def load_instance_stats() -> dict[str, dict]:
    stats = {"xl_reference": XL_STATS}
    for f in sorted(INSTANCES_DIR.glob("*.json")):
        inst = json.loads(f.read_text(encoding="utf-8"))
        stats[inst["id"]] = inst["stats"]
    return stats


INSTANCE_STATS = load_instance_stats()


def _rng(key: str, ids: list[str]) -> str:
    """'32' or '30–34' for one stat across the instances a card covers."""
    vals = sorted({INSTANCE_STATS[i][key] for i in ids if i in INSTANCE_STATS})
    if not vals:
        return "?"
    return str(vals[0]) if len(vals) == 1 else f"{vals[0]}–{vals[-1]}"


def benchmark_line(ids: list[str]) -> str:
    """Describe the instances this card actually covers, never a fixed grid.

    Cards used to hard-code the XL reference grid (31 people / 38 clues / 34
    edges) even when almost every run came from the generated pool, where those
    numbers vary per instance.
    """
    known = [i for i in ids if i in INSTANCE_STATS]
    if not known:
        return f"- **Benchmark**: Genealogy — {len(ids)} instance(s), shape unknown"
    plural = "s" if len(known) > 1 else ""
    return (
        f"- **Benchmark**: Genealogy — {len(known)} instance{plural}: "
        f"{_rng('n_people', known)} people, {_rng('n_clues', known)} clues "
        f"({_rng('n_direct', known)} direct, {_rng('n_nonlocal', known)} "
        f"non-local), {_rng('n_edges', known)} edges to find; uniqueness "
        "SAT-proven per instance"
    )


def load_runs() -> dict[str, list[dict]]:
    by_model: dict[str, list[dict]] = {}
    for f in sorted(RUNS_DIR.glob("*.json")):
        rec = json.loads(f.read_text(encoding="utf-8"))
        rec["_file"] = f.name
        rec.setdefault("instance_id", "xl_reference")  # pre-instance runs
        s = rec.get("score") or {}
        if s.get("verdict") in LEGACY_VERDICTS:
            s["verdict"] = LEGACY_VERDICTS[s["verdict"]]
        by_model.setdefault(rec["config"]["model"], []).append(rec)
    return by_model


def summary_row(label: str, runs: list[dict], extra: str | None = None) -> str:
    scored = [r for r in runs if "edge_accuracy" in (r.get("score") or {})]
    accs = [r["score"]["edge_accuracy"] for r in scored]
    # Denominator is ALL runs, not just the scorable ones: a run that produced no
    # parsable tree did not solve the puzzle, it is not a missing observation.
    # The `scored` column next to it carries the delivery rate.
    ident = sum(1 for r in runs if (r.get("score") or {}).get("identical"))
    durs = [r["duration_s"] for r in runs if "duration_s" in r]
    outs = [r["usage"]["output_tokens"] for r in runs
            if (r.get("usage") or {}).get("output_tokens") is not None]
    reas = [r["usage"]["reasoning_tokens"] for r in runs
            if (r.get("usage") or {}).get("reasoning_tokens") is not None]
    costs = [c for c in (run_cost(r) for r in runs) if c is not None]
    return (f"| {label} | " + (f"{extra} | " if extra is not None else "") +
            f"{len(runs)} | {len(scored)}/{len(runs)} | "
            f"{ident}/{len(runs)} | {mean_sd(accs)} | "
            f"{fmt(min(accs) if accs else None)} / {fmt(max(accs) if accs else None)} | "
            f"{fmt(statistics.mean(outs) if outs else None, '.0f')} | "
            f"{fmt(statistics.mean(reas) if reas else None, '.0f')} | "
            f"{fmt(statistics.mean(durs) if durs else None, '.0f')} s | "
            f"{('$' + format(sum(costs), '.3f')) if costs else 'n/a'} |")


def run_row(rec: dict) -> str:
    s, u = rec.get("score") or {}, rec.get("usage") or {}
    verdict = s.get("verdict", rec.get("error", "?"))
    detail = s.get("first_violated_clue", "")
    tokens = (f"{u.get('input_tokens', '–')} / {u.get('output_tokens', '–')} / "
              f"{u.get('reasoning_tokens', '–')}")
    cost = run_cost(rec)
    return (f"| {rec.get('batch_id', '?')} | {rec['instance_id']} | "
            f"{rec.get('run_index', '?')} | "
            f"{rec['config']['effort']} | {verdict} | "
            f"{fmt(s.get('edge_accuracy'))} | "
            f"{s.get('correct', '–')}/{s.get('total', '–')} | {tokens} | "
            f"{fmt(rec.get('duration_s'), '.0f')} s | "
            f"{('$' + format(cost, '.4f')) if cost is not None else 'n/a'} | "
            f"{detail} |")


def build_card(model: str, runs: list[dict]) -> str:
    provider = runs[0]["config"].get("provider", "?")
    efforts = sorted({r["config"]["effort"] for r in runs})
    errors = [r for r in runs if "error" in r]
    times = sorted(r["timestamp"] for r in runs if r.get("timestamp"))
    served = sorted({r["response_model"] for r in runs if r.get("response_model")})
    lines = [
        f"# Model Card — {model}",
        "",
        f"- **Provider**: {provider}",
        f"- **Data period**: {times[0][:16]} → {times[-1][:16]} UTC"
        if times else "- **Data period**: unknown",
        f"- **Served model version(s)**: {', '.join(served) or 'not reported'} — "
        "providers can retune a model behind a stable name (model drift); "
        "check periods and served versions before pooling or comparing runs",
        benchmark_line(sorted({r["instance_id"] for r in runs})),
        "- **Condition**: pure model via API, no tools, single turn",
        f"- **Runs**: {len(runs)} ({len(errors)} errored)"
        f" — generated {datetime.now(timezone.utc).strftime('%Y-%m-%d %H:%M UTC')}",
        "",
        "## Summary by effort",
        "",
        "⚠️ **This table pools campaigns and instance sets.** An effort row mixes "
        "every campaign that used that effort level, including runs made on "
        "different instances (e.g. the `xl_reference` grid alongside the 20 shared "
        "puzzles) and under different reasoning configurations. Do not quote a "
        "number from here — quote the per-campaign table below. "
        f"Campaigns pooled: {', '.join(sorted({r.get('tag') or '(none)' for r in runs}))}.",
        "",
        "| effort | runs | scored | identical | edge_acc (mean ± sd) | min / max | "
        "out tokens (mean) | reasoning tokens (mean) | duration (mean) | total cost |",
        "|---|---|---|---|---|---|---|---|---|---|",
    ]
    for e in efforts:
        lines.append(summary_row(e, [r for r in runs if r["config"]["effort"] == e]))
    if len(efforts) > 1:
        lines.append(summary_row("**all**", runs))

    # A campaign (tag) pins the request configuration — e.g. Gemini 3 runs made
    # with the legacy thinking_budget vs with thinking_level. Never pool blindly.
    tags = sorted({r.get("tag") or "(none)" for r in runs})
    if len(tags) > 1:
        lines += [
            "",
            "## Summary by campaign",
            "",
            "⚠️ Campaigns can differ in request configuration — check "
            "`thinking_param` in the run files before pooling.",
            "",
            "| campaign (tag) | thinking param | runs | scored | identical | "
            "edge_acc (mean ± sd) | min / max | out tokens (mean) | "
            "reasoning tokens (mean) | duration (mean) | total cost |",
            "|---|---|---|---|---|---|---|---|---|---|---|",
        ]
        for t in tags:
            sub = [r for r in runs if (r.get("tag") or "(none)") == t]
            params = sorted({json.dumps(r["thinking_param"], sort_keys=True)
                             for r in sub if r.get("thinking_param")})
            lines.append(summary_row(
                t, sub, extra=f"`{', '.join(params)}`" if params else "not recorded"))

    instances = sorted({r["instance_id"] for r in runs})
    if len(instances) > 1:
        lines += [
            "",
            "## Summary by instance",
            "",
            "| instance | runs | scored | identical | edge_acc (mean ± sd) | "
            "min / max | out tokens (mean) | reasoning tokens (mean) | "
            "duration (mean) | total cost |",
            "|---|---|---|---|---|---|---|---|---|---|",
            *(summary_row(i, [r for r in runs if r["instance_id"] == i])
              for i in instances),
        ]
    lines += [
        "",
        "## Runs",
        "",
        "| batch | instance | run | effort | verdict | edge_acc | correct | "
        "tokens in / out / reasoning | duration | cost | first violated clue |",
        "|---|---|---|---|---|---|---|---|---|---|---|",
        *(run_row(r) for r in sorted(
            runs, key=lambda r: (r.get("batch_id", ""), r["instance_id"],
                                 r.get("run_index", 0)))),
        "",
        "## Reading notes",
        "",
        "- **edge_accuracy** = correctly found parent-child edges / all edges in "
        "that instance's true tree (the denominator is per instance — "
        f"{_rng('n_edges', sorted({r['instance_id'] for r in runs}))} here — not a "
        "fixed 34). **identical** = exact match with the unique solution.",
        "- **scored** = runs that produced a parsable tree, out of all runs. "
        "**identical** is always out of *all* runs: an unparsable answer did not "
        "solve the puzzle. The mean ± sd covers the scored runs only, so read it "
        "next to the delivery rate.",
        "- Basis: aggregate rows average **runs**, not per-instance means. For a "
        "puzzle-weighted figure use the per-instance table in `comparison.md`.",
        "- Verdicts: `ok` (identical) · `model error` (legal assignment, "
        "violates ≥1 clue) · `malformed answer` (illegal structure) · "
        "`BENCH BUG` (valid but ≠ reference → discard, benchmark bug).",
        "- Reasoning tokens: Anthropic/OpenAI include them in output_tokens "
        "(shown as detail); Gemini bills them on top of output_tokens.",
        "- Cost from the PRICING table in model_card.py"
        + (": missing entry for this model → n/a." if model not in PRICING
           else f": ${PRICING[model][0]}/M in, ${PRICING[model][1]}/M out."),
    ]
    return "\n".join(lines) + "\n"


SHARED_POOL = sorted(p.stem for p in INSTANCES_DIR.glob("*.json"))

# Priority used to pick ONE run group per model for the all-models table below.
# Lower is better. A recorded thinking_level=HIGH wins, because that is the
# ceiling of the Gemini 3 ladder and the setting the standard campaign asks for;
# then the 2.5 family's uncapped dynamic budget; then the original `study` runs,
# whose parameter was never recorded.
def _basis_rank(param: dict | None) -> tuple[int, int]:
    if param and param.get("thinking_level") == "HIGH":
        return (0, 0)
    if param and param.get("thinking_budget") == -1:
        return (1, 0)
    if not param:
        return (2, 0)
    return (3, 0)


def pick_basis(runs: list[dict]) -> tuple[str, str, list[dict]] | None:
    """Pick the single (campaign, param) group of `runs` that best represents a
    model on the shared instance pool: full coverage of all 20 instances first,
    then the ranking above, then the larger group.

    Returns (tag, param label, runs) or None when no group covers the pool.
    """
    groups: dict[tuple[str, str], list[dict]] = {}
    for r in runs:
        if not r.get("instance_id"):
            continue
        param = r.get("thinking_param")
        k = (r.get("tag") or "(none)",
             json.dumps(param, sort_keys=True) if param else "not recorded")
        groups.setdefault(k, []).append(r)
    full = {k: rs for k, rs in groups.items()
            if {r["instance_id"] for r in rs} >= set(SHARED_POOL)}
    if not full:
        return None
    (tag, plabel), rs = min(
        full.items(),
        key=lambda kv: (_basis_rank((kv[1][0].get("thinking_param"))),
                        -len(kv[1]), kv[0][0]))
    return tag, plabel, rs


def build_overall(by_model: dict[str, list[dict]]) -> list[str]:
    """One table with every model side by side on the 20 shared instances.

    This is the only place in the repo that puts runs from different campaigns
    in one table, so each column states the campaign and the reasoning
    parameter it came from and the caveat sits directly above it. It exists
    because the per-campaign sections below, taken alone, never let you see all
    models at once — and the README already pools `study` with `gen25` in its
    generational table, so refusing to do it here only hid the mixing.
    """
    chosen = {m: pick_basis(rs) for m, rs in by_model.items()}
    chosen = {m: c for m, c in chosen.items() if c}
    if len(chosen) < 2:
        return []

    def cell_mean(m: str, inst: str) -> float | None:
        accs = [r["score"]["edge_accuracy"] for r in chosen[m][2]
                if r["instance_id"] == inst
                and "edge_accuracy" in (r.get("score") or {})]
        return statistics.mean(accs) if accs else None

    models = sorted(chosen, key=lambda m: -statistics.mean(
        [v for v in (cell_mean(m, i) for i in SHARED_POOL) if v is not None]))
    params = {c[1] for c in chosen.values()}

    lines = [
        "",
        "## All models — the 20 shared instances",
        "",
        f"{len(models)} models, {len(SHARED_POOL)} instances, one column per "
        "model. Unlike every section below, this table **does** put different "
        "campaigns side by side — the only way to see all models at once.",
        "",
    ]
    if len(params) > 1:
        lines += [
            "⚠️ **The reasoning configuration is not identical across columns** "
            "(see the per-column basis below), and campaign `sweep36` measured "
            "that this setting moves `edge_accuracy` by up to +0.295 on a single "
            "model — comparable to the whole spread between models. So read "
            "differences between columns with different parameters as "
            "*configuration + model*, never as model alone. Columns sharing a "
            "parameter are directly comparable.",
            "",
        ]
    lines += ["Basis of each column:", ""]
    for m in models:
        tag, plabel, rs = chosen[m]
        lines.append(f"- `{m}` — campaign `{tag}`, "
                     + (f"parameter `{plabel}`" if plabel != "not recorded"
                        else "**parameter not recorded**")
                     + f", {len(rs)} runs")
    lines += [
        "",
        "| instance | " + " | ".join(models) + " |",
        "|---|" + "---|" * len(models),
    ]
    for i in SHARED_POOL:
        row = []
        for m in models:
            accs = [r["score"]["edge_accuracy"] for r in chosen[m][2]
                    if r["instance_id"] == i
                    and "edge_accuracy" in (r.get("score") or {})]
            row.append(f"{statistics.mean(accs):.3f} (n={len(accs)})"
                       if accs else "–")
        lines.append(f"| {i} | " + " | ".join(row) + " |")
    lines += [
        "| **mean of the cells above (± sd across instances)** | " + " | ".join(
            mean_sd([v for v in (cell_mean(m, i) for i in SHARED_POOL)
                     if v is not None]) for m in models) + " |",
        "| *exact solves, out of all runs* | " + " | ".join(
            f"{sum(1 for r in chosen[m][2] if (r.get('score') or {}).get('identical'))}"
            f"/{len(chosen[m][2])}" for m in models) + " |",
        "| *delivered (parsable answers)* | " + " | ".join(
            f"{sum(1 for r in chosen[m][2] if 'edge_accuracy' in (r.get('score') or {}))}"
            f"/{len(chosen[m][2])}" for m in models) + " |",
    ]
    return lines


def build_comparison(by_model: dict[str, list[dict]]) -> str:
    """Cross-model paired tables, one section per campaign.

    Campaigns are never pooled: they can differ in reasoning configuration and
    in which instances were run, so a single merged table would silently
    compare runs that are not comparable.
    """
    lines = [
        "# Model comparison — mean edge_accuracy per instance",
        "",
        f"Generated {datetime.now(timezone.utc).strftime('%Y-%m-%d %H:%M UTC')}. "
        "First one table with every model side by side on the shared instance "
        "pool, then one section per campaign (tag). Apart from that first "
        "table, which states the campaign and reasoning parameter behind each "
        "column, campaigns are **not** pooled: they can differ in reasoning "
        "configuration and instance coverage. Per-model detail in "
        "`cards/<model>.md`.",
    ]
    lines += build_overall(by_model)

    all_tags = sorted({r.get("tag") or "(none)" for runs in by_model.values()
                       for r in runs})
    for tag in all_tags:
        sub = {m: [r for r in runs if (r.get("tag") or "(none)") == tag]
               for m, runs in by_model.items()}
        sub = {m: rs for m, rs in sub.items() if rs}
        models = sorted(sub)
        instances = sorted({r["instance_id"] for rs in sub.values() for r in rs})
        params = sorted({json.dumps(r["thinking_param"], sort_keys=True)
                         for rs in sub.values() for r in rs
                         if r.get("thinking_param")})

        def cell_mean(model: str, inst: str) -> float | None:
            accs = [r["score"]["edge_accuracy"] for r in sub[model]
                    if r["instance_id"] == inst
                    and "edge_accuracy" in (r.get("score") or {})]
            return statistics.mean(accs) if accs else None

        def cell(model: str, inst: str) -> str:
            accs = [r["score"]["edge_accuracy"] for r in sub[model]
                    if r["instance_id"] == inst
                    and "edge_accuracy" in (r.get("score") or {})]
            return f"{statistics.mean(accs):.3f} (n={len(accs)})" if accs else "–"

        lines += [
            "",
            f"## Campaign `{tag}`",
            "",
            f"{len(models)} model(s), {len(instances)} instance(s). "
            + (f"Reasoning parameter: `{', '.join(params)}`."
               if params else "Reasoning parameter not recorded."),
            "",
            "| instance | " + " | ".join(models) + " |",
            "|---|" + "---|" * len(models),
            *(f"| {i} | " + " | ".join(cell(m, i) for m in models) + " |"
              for i in instances),
            # This row must be the mean ± sd OF THE CELLS ABOVE IT. Averaging the
            # raw runs instead gives a different number and a much larger sd
            # whenever a run failed to parse, which is a basis mix-up sitting
            # directly under the column it appears to summarise.
            "| **mean of the cells above (± sd across instances)** | " + " | ".join(
                mean_sd([v for v in (cell_mean(m, i) for i in instances)
                         if v is not None])
                for m in models) + " |",
            "| *for reference: mean ± sd over all scored runs* | " + " | ".join(
                mean_sd([r["score"]["edge_accuracy"] for r in sub[m]
                         if "edge_accuracy" in (r.get("score") or {})])
                for m in models) + " |",
        ]
    lines += [
        "",
        "The two bottom rows differ whenever a model has an unscorable run: the "
        "first weighs every instance equally (this is the basis quoted in "
        "`README.md`), the second weighs every run equally. Always state which "
        "one a figure comes from.",
    ]
    return "\n".join(lines) + "\n"


def main() -> None:
    ap = argparse.ArgumentParser(description="Generate model cards from runs/")
    ap.add_argument("--model", help="only this model (default: all found)")
    args = ap.parse_args()

    CARDS_DIR.mkdir(exist_ok=True)
    by_model = load_runs()
    if args.model:
        by_model = {m: r for m, r in by_model.items() if m == args.model}
    if not by_model:
        print("no matching runs found in runs/")
        return
    for model, runs in by_model.items():
        safe = re.sub(r"[^\w.-]", "_", model)
        path = CARDS_DIR / f"{safe}.md"
        path.write_text(build_card(model, runs), encoding="utf-8")
        print(f"{path}  ({len(runs)} runs)")
    cmp_path = CARDS_DIR / "comparison.md"
    cmp_path.write_text(build_comparison(load_runs()), encoding="utf-8")
    print(cmp_path)


if __name__ == "__main__":
    main()
