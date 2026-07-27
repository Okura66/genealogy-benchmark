# /// script
# requires-python = ">=3.10"
# dependencies = ["anthropic", "openai", "google-genai"]
# ///
"""Eval harness for the genealogy benchmark — pure-model condition (no tools).

Provider-agnostic. Runs the selected model on one or many instances, N runs
per instance, saves the full raw data of each run (reasoning, output, token
usage, timing, stop reason, instance reference) as one JSON file under runs/,
scores with the instance's own clues/truth, and prints a summary.

Usage:
    uv run eval_harness.py --runs 5 --parallel 5                    # XL grid
    uv run eval_harness.py --instances "instances/*.json" --runs 3 \
        --parallel 5 --model gemini-3.6-flash                       # campaign

Auth: ANTHROPIC_API_KEY or `ant auth login` profile / OPENAI_API_KEY /
GEMINI_API_KEY. Effort uses the Anthropic scale, mapped per provider.
"""
from __future__ import annotations

import argparse
import json
import re
import time
from concurrent.futures import ThreadPoolExecutor, as_completed
from datetime import datetime, timezone
from glob import glob
from pathlib import Path

from providers import PROVIDERS, infer_provider
from scoring import score_answer

DEFAULT_MODEL = "claude-sonnet-5"
RUNS_DIR = Path(__file__).parent / "runs"


def build_prompt(people: list[str], clues: list[str]) -> str:
    """Same template as satgen.prompt, duplicated to keep pysat optional here."""
    return (
        "Reconstruct the family tree from the clues below.\n"
        f"People ({len(people)}): {', '.join(people)}.\n"
        "Each person either has exactly two parents (both named in this list), or "
        "has no parents in this list. Parents are an unordered pair; no sexes are "
        "involved. Nobody can be their own ancestor. Some people are half-siblings "
        "(sharing exactly one parent), so 'sharing a parent' does NOT imply having "
        "the same two parents.\n\n"
        "Clues (in no particular order):\n"
        + "\n".join(f"  - {c}" for c in clues)
        + "\n\nOutput ONLY JSON: {\"parents\": {\"Name\": [\"P1\", \"P2\"], ...}} "
        "for every person (order irrelevant; empty list if the person has no "
        "parents in the list)."
    )


def xl_reference_instance() -> dict:
    """The original hand-checked XL grid, wrapped in the instance format."""
    from score_xl import CLUES, PEOPLE, TRUTH
    return {"id": "xl_reference", "people": PEOPLE, "clues_text": CLUES,
            "truth": TRUTH, "prompt": build_prompt(PEOPLE, CLUES),
            "_file": "score_xl.py"}


def load_instances(pattern: str | None) -> list[dict]:
    if not pattern:
        return [xl_reference_instance()]
    files = sorted(glob(pattern))
    if not files:
        raise SystemExit(f"no instance files match {pattern!r}")
    out = []
    for f in files:
        inst = json.loads(Path(f).read_text(encoding="utf-8"))
        inst["_file"] = f
        out.append(inst)
    return out


def _balanced_spans(text: str):
    """Yield (start, end) of every balanced {...} region, ignoring braces
    inside strings. Naive first-brace-to-last-brace slicing breaks whenever a
    model reasons in prose (set notation, a draft object) before answering."""
    depth, start, in_str, esc = 0, None, False, False
    for i, ch in enumerate(text):
        if in_str:
            if esc:
                esc = False
            elif ch == "\\":
                esc = True
            elif ch == '"':
                in_str = False
            continue
        if ch == '"':
            in_str = True
        elif ch == "{":
            if depth == 0:
                start = i
            depth += 1
        elif ch == "}" and depth:
            depth -= 1
            if depth == 0 and start is not None:
                yield start, i + 1
                start = None


def extract_json(text: str) -> dict | None:
    """Pull the answer object out of the model output.

    Tolerates code fences, prose before/after the answer, and draft objects:
    every balanced brace region is parsed and the LAST valid one carrying a
    "parents" key wins (falling back to a bare name -> parents mapping).
    """
    best_parents, best_bare = None, None
    for s, e in _balanced_spans(text):
        try:
            obj = json.loads(text[s:e])
        except json.JSONDecodeError:
            continue
        if not isinstance(obj, dict):
            continue
        if isinstance(obj.get("parents"), dict):
            best_parents = obj
        elif obj and all(isinstance(v, list) for v in obj.values()):
            best_bare = obj
    return best_parents if best_parents is not None else best_bare


def run_once(args, inst: dict, run_idx: int) -> dict:
    started = time.monotonic()
    record: dict = {
        "timestamp": datetime.now(timezone.utc).isoformat(),
        "instance_id": inst["id"],
        "instance_file": inst["_file"],
        "run_index": run_idx,
        "config": {
            "provider": args.provider,
            "model": args.model,
            "effort": args.effort,
            "max_tokens": args.max_tokens,
            "condition": "pure-model, no tools",
        },
    }
    try:
        result = PROVIDERS[args.provider](
            args.model, inst["prompt"], args.effort, args.max_tokens)
    except Exception as e:  # record any provider/SDK failure, keep the batch going
        record.update({"error": f"{type(e).__name__}: {e}",
                       "duration_s": round(time.monotonic() - started, 1)})
        return record

    record["duration_s"] = round(time.monotonic() - started, 1)
    record.update(result)

    if result["refused"]:
        record["score"] = {"verdict": "refusal"}
        return record

    parsed = extract_json(result["output_text"])
    record["parsed_ok"] = parsed is not None
    if parsed is None:
        record["score"] = {"verdict": "unparseable output"}
        return record

    record["score"] = score_answer(parsed, inst["people"], inst["clues_text"],
                                   inst["truth"])
    return record


def main() -> None:
    ap = argparse.ArgumentParser(description="Genealogy eval harness (pure model)")
    ap.add_argument("--runs", type=int, default=1, help="runs per instance")
    ap.add_argument("--instances", help='glob, e.g. "instances/*.json" '
                    "(default: the XL reference grid)")
    ap.add_argument("--model", default=DEFAULT_MODEL)
    ap.add_argument("--provider", choices=sorted(PROVIDERS),
                    help="default: inferred from the model name")
    ap.add_argument("--effort", default="high",
                    choices=["minimal", "low", "medium", "high", "xhigh", "max"],
                    help="Anthropic scale, mapped per provider; 'minimal' is a "
                         "Gemini-only floor and is rejected by other providers")
    ap.add_argument("--max-tokens", type=int, default=64000)
    ap.add_argument("--tag", default="", help="free label stored with each run")
    ap.add_argument("--parallel", type=int, default=1,
                    help="concurrent runs (mind the provider rate limits)")
    args = ap.parse_args()
    if args.provider is None:
        args.provider = infer_provider(args.model)

    RUNS_DIR.mkdir(exist_ok=True)
    instances = load_instances(args.instances)
    batch_id = datetime.now(timezone.utc).strftime("%Y%m%d_%H%M%S")
    safe_model = re.sub(r"[^\w.-]", "_", args.model)
    total = len(instances) * args.runs
    print(f"{total} run(s): {len(instances)} instance(s) x {args.runs}, "
          f"{args.provider}:{args.model} effort={args.effort} "
          f"parallel={args.parallel}", flush=True)

    results, done = [], 0
    with ThreadPoolExecutor(max_workers=max(1, args.parallel)) as pool:
        futures = {pool.submit(run_once, args, inst, i): (inst, i)
                   for inst in instances for i in range(args.runs)}
        for fut in as_completed(futures):
            record = fut.result()
            record["batch_id"] = batch_id
            record["tag"] = args.tag
            done += 1

            path = (RUNS_DIR / f"{batch_id}_{safe_model}_{args.effort}_"
                    f"{record['instance_id']}_run{record['run_index']}.json")
            path.write_text(json.dumps(record, indent=2, ensure_ascii=False,
                                       default=str), encoding="utf-8")
            results.append(record)

            s = record.get("score", {})
            u = record.get("usage", {})
            print(f"[{done}/{total}] {record['instance_id']} run{record['run_index']}"
                  f"  verdict={s.get('verdict', record.get('error', '?'))}  "
                  f"edge_acc={s.get('edge_accuracy', '-')}  "
                  f"out={u.get('output_tokens', '-')}  "
                  f"{record['duration_s']}s", flush=True)

    scored = [r["score"] for r in results if "edge_accuracy" in r.get("score", {})]
    n_ok = sum(1 for s in scored if s["identical"])
    print(f"\n=== {batch_id}: {len(results)} run(s), {len(scored)} scored, "
          f"{len(results) - len(scored)} failed ===")
    if scored:
        accs = [s["edge_accuracy"] for s in scored]
        print(f"identical: {n_ok}/{len(scored)}   "
              f"edge_accuracy: mean={sum(accs) / len(accs):.3f} "
              f"min={min(accs):.3f} max={max(accs):.3f}")
    if any(s.get("verdict", "").startswith("BENCH BUG") for s in scored):
        print("!! at least one run hit 'valid but not identical' -> benchmark bug, "
              "discard those runs and flag the instance")


if __name__ == "__main__":
    main()
