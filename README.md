# Genealogy Benchmark

A contamination-resistant reasoning benchmark for LLMs: reconstruct a family
tree from indirect clues. The 20 shared instances hold 29–33 people (mean 31)
and 30–54 clues (mean 36), with 30–34 parent-child edges to find. Every instance
is procedurally generated, its unique solution is **proven by a SAT solver**, and
scoring is fully deterministic — no LLM judge, no ambiguity.

## Why it is hard (and interesting)

- **Zero direct clues.** Clue minimization removes every "X is a parent of Y" —
  verified: `n_direct == 0` on all 20 instances. What remains is indirect
  (half-siblings, grandparents, disjunctions) and **non-local** ("exactly 15 of
  the people listed have no parents in this list"; 9–33 such clues per instance,
  mean 14). On the hand-checked XL reference grid a pure local-propagation solver
  scores 0 % of the edges (see `genealogy_xl.md`); that figure has not been
  re-measured on the generated pool.
- **Contamination-resistant.** New instances are one command away; leaked
  instances can simply be regenerated.
- **Deterministic ground truth.** Uniqueness proven by SAT (CaDiCaL) and
  re-validated by an independent text-level checker (`indep_check.py`).

## What this benchmark measures — and when to trust it

It measures **one thing**: global deductive reasoning under constraints, with no
tools. The model must hold and propagate hypotheses across a whole assignment —
non-local clues ("exactly 15 of the people listed have no parents") cannot be
checked by looking at two people, and with zero direct clues there is nothing to
copy.
It is deliberately run **single-turn, no tools**: given a code interpreter, the
rational move is to write a SAT solver, which measures autoformalization — a
real but different skill that saturates quickly and erases the difficulty axis.

**It appears to agree with pure-reasoning evals.** Our Gemini study ranks
3.1-pro > 3.6-flash ≈ 3.5-flash > flash-lite. The comparison figures below are
**third-party published numbers, not measured in this repo** and not verifiable
from `runs/`: HLE 44.4 (3.1-pro) / ~41 (3.5-flash) / 38 (3.6-flash), plus
ARC-AGI-2 and GPQA orderings. They agree with us on 3.1-pro first and flash-lite
last; on the flash pair they disagree in direction (HLE puts 3.5 above 3.6, we
measure 3.6 above 3.5 by +0.031, **not** significant), so both sources support
the same weaker statement: 3.6-flash brings no measurable intelligence gain over
3.5-flash — which is also Artificial Analysis' finding.

**It does not predict** agentic or tool-use ability, coding, retrieval/RAG,
knowledge, long-context recall, or latency-sensitive UX. Concretely: our study
puts 3.1-pro first, while AA's agentic-weighted composite index puts it third
(46 vs 50 — again AA's published figures, not ours). Both are correct — for
different questions.

| Use this benchmark when choosing a model for… | Prefer other benchmarks for… |
|---|---|
| Constraint-heavy deduction: scheduling and planning validation, data reconciliation, entity resolution across contradictory records, rule/policy engines, diagnosis from combined indirect signals | Agentic pipelines and tool use (GDPval, TerminalBench, τ-bench) |
| Discriminating reasoning tiers without contamination risk | Coding (SWE-bench), knowledge (GPQA, MMLU-Pro), retrieval |
| Measuring the effect of test-time compute / reasoning effort | Anything where latency or cost per call dominates |

**Read the right metric.** `edge_accuracy` is partial credit: a model at 0.66
still gets most puzzles *not exactly right*. If your task has no use for a
partially correct answer, look at `identical` (exact solves) instead — the gap
between the two columns is large and is the honest picture.

## Current results (2026-07-27)

Campaign `study`: pure-model condition (single turn, no tools), effort high,
20 instances × 3 runs per model = 240 runs. Metric: **edge_accuracy** =
correctly inferred parent-child edges / total edges. Basis below is the
**mean of per-instance means** (± sd across the 20 instances), so every model
is weighted identically per puzzle:

| Model | edge_acc (mean ± sd) | solved exactly | mean $/run |
|---|---|---|---|
| gemini-3.1-pro-preview | 0.659 ± 0.142 | 10/60 | $0.35 |
| gemini-3.6-flash | 0.559 ± 0.110 | 2/60 | $0.29 |
| gemini-3.5-flash | 0.528 ± 0.123 | 2/60 | $0.42 |
| gemini-3.5-flash-lite | 0.286 ± 0.086 | 0/60 | $0.05 |

flash-lite produced 3 unparseable outputs out of 60 (the other three models: 0).
Unparseable runs carry no `edge_accuracy` and are therefore **excluded** from the
mean — which flatters unreliable models. Always read the delivery rate next to
the score.

Paired per-instance tests (n=20, df=19): 3.1-pro > 3.6-flash by +0.100
(t=3.10, p=0.006, wins 14/20) — significant; 3.6-flash > 3.5-flash by only
+0.031 (t=1.60, p=0.13, wins 13/20) — **not** significant. Everything beats
flash-lite by ≥ +0.24 (t = 8.98…9.79, p<0.001, 20/20 wins in all three pairs).

### Generational comparison (campaign `gen25`, same 20 instances × 3 runs)

**Both campaigns ran uncapped, each at its family's default.** `gen25` used
effort `max` → `thinking_budget=-1` (the model decides); `study` used effort
`high`, which on Gemini 3 resolves to that family's default `HIGH` — the ceiling
of its ladder (minimal/low/medium/high). The two nominal labels differ only
because the API generations expose different parameters, not because either side
was treated unequally. Measured spend confirms it: the Gemini 2.5 models sit in
the middle and at the top of the token range, and **2.5-flash produced the
longest drafts of all six models** (47,657/run). Token spend is therefore a
*property of each model here*, not something imposed — see the `sweep36` section
below for what happens when the setting genuinely is controlled:

| Model | edge_acc (mean ± sd) | solved exactly | reasoning tokens/run |
|---|---|---|---|
| gemini-3.1-pro-preview | 0.659 ± 0.142 | 10/60 | 28,753 |
| gemini-3.6-flash | 0.559 ± 0.110 | 2/60 | 37,921 |
| gemini-3.5-flash | 0.528 ± 0.123 | 2/60 | 46,259 |
| **gemini-2.5-pro** | **0.445 ± 0.082** | 0/60 | 30,586 |
| gemini-3.5-flash-lite | 0.286 ± 0.086 | 0/60 | 17,451 |
| **gemini-2.5-flash** | **0.292 ± 0.073** | 0/60 | 47,657 |

Same basis as the table above (mean of per-instance means, ± sd across the 20
instances). Delivery rates differ: 2.5-pro produced 1 unparseable output out of
60 and flash-lite 3, so their means rest on 59 and 57 scored runs; the other four
models on all 60. The `solved exactly` column always uses all 60 runs as its
denominator.

Two readings that survive the noise: **yesterday's flagship is beaten by
today's mid-range** (2.5-pro 0.445 < 3.5-flash 0.528, paired t=2.77 on n=20,
p=0.012), and **today's cheapest model matches the standard Flash of two
generations ago** (flash-lite 0.286 vs 2.5-flash 0.292 — a gap of −0.006,
t=−0.27, p=0.79, i.e. indistinguishable). No Gemini 2.5 run produced a fully
correct tree, against 14 for the Gemini 3 family.

On that second pair, note what the cost actually does: flash-lite lists at
**2× the per-token price** of 2.5-flash ($0.30/$2.50 vs $0.15/$1.25 per Mtok)
yet costs **1.4× less per run** ($0.045 vs $0.065) — because it spends 17,451
reasoning tokens where 2.5-flash spends 47,657. Cheaper answers here come from
thinking less, not from a cheaper price list. (Per-token prices are **vendor list
prices**, transcribed into the `PRICING` table in `model_card.py` and not
verifiable from `runs/`; the per-run dollar figures *are* computed from the
recorded token counts.)

One observation, offered only as an observation: 2.5-flash burns the most
reasoning tokens of any model (47,657) for the second worst score, while
3.1-pro spends the fewest of the large models (28,753) and scores highest. This
is a comparison **between different models**, so it is fully confounded by model
quality and says nothing about what a given model gains from thinking longer —
see the open question on thinking length under Method notes.

Full details: [`cards/`](cards/) (per-model cards + paired comparison) and the
interactive report `cards/study_report.html`.

📊 **Browse it all online: <https://okura66.github.io/genealogy-benchmark/>** —
the interactive report, the paired cross-model comparison, and one page per
model (per-campaign, per-instance and per-run tables). Built from `cards/` by
`build_site.py`; every local file also opens directly without a server.

## Repository layout

| Path | What it is |
|---|---|
| `instances/*.json` | Self-contained benchmark instances: people, clues, ground truth, prompt, generator seed/params, SAT proof metadata. **Replayability lives here.** |
| `runs/*.json` | One file per run: full raw data (output, reasoning summary, token usage, timing, cost basis, served model version, timestamp). |
| `cards/*.md` | Generated model cards and cross-model comparison. |
| `cards/study_data.json` | Generated compact per-run blob (campaigns `study` + `gen25`) used by the report. |
| `cards/study_report.html` | Interactive standalone report. Hand-maintained; embeds a copy of `study_data.json`. |
| `eval_harness.py` | Provider-agnostic runner (`--instances`, `--runs`, `--parallel`). |
| `providers.py` | Normalized adapters: Anthropic / OpenAI / Gemini. |
| `scoring.py` | Instance-generic deterministic scorer. |
| `indep_check.py` | Independent text-level clue parser + validity checker (does not share code with the SAT generator). |
| `instance_gen.py` | Instance generator (tree → SAT-minimized clues → uniqueness proof). |
| `satgen.py`, `kinship.py` | Generator internals: SAT encoding / uniqueness proof, and the ground-truth kinship substrate. |
| `model_card.py` | Regenerates `cards/*.md` from `runs/`. Also holds the `PRICING` table. |
| `report_data.py` | Regenerates `cards/study_data.json` from `runs/`. |
| `rescore.py` | Re-derives the `score` field of every run from its stored raw output (scores are derived data; raw fields are never touched). |
| `validate_contribution.py` | Contribution autocheck (schema + traceability + score recomputation). |
| `score_xl.py`, `genealogy_xl.md` | The original hand-checked XL grid (instance `xl_reference`). The write-up `genealogy_xl.md` is in French; `score_xl.py` is self-contained and stdlib-only. |
| `.github/workflows/validate.yml` | CI: scorer self-test, run-file validation, score/raw-output integrity, and a staleness check on `cards/`. |
| `build_site.py` | Builds the GitHub Pages site from `cards/` (`uv run build_site.py` → `_site/`). Renders no new numbers: it only lays out what `model_card.py` generated. |
| `.github/workflows/pages.yml` | Publishes the site (ships only the rendered `cards/`, not the 148 MB of raw runs). |

## Run it

Requires [uv](https://docs.astral.sh/uv/); dependencies are inline
(PEP 723). Auth: `ANTHROPIC_API_KEY` (or `ant auth login`), `OPENAI_API_KEY`,
`GEMINI_API_KEY` depending on the provider.

```bash
# smoke test (1 instance, XL reference grid)
uv run eval_harness.py --model gemini-3.6-flash --runs 1 --effort low

# full campaign on the shared instance pool
uv run eval_harness.py --instances "instances/*.json" --runs 3 --parallel 5 \
    --effort high --tag study --model <model>

# regenerate the derived artifacts (cards + comparison, then the report blob)
uv run model_card.py
uv run report_data.py

# re-derive every score from the stored raw outputs (after a scorer change)
uv run rescore.py --dry-run     # report what would change
uv run rescore.py               # rewrite the score field where it differs

# validate everything (CI runs this, plus the score_xl.py self-test)
uv run validate_contribution.py
```

`cards/study_report.html` is **not** regenerated by a script: it embeds a copy of
`cards/study_data.json` inline so the page works offline. After `report_data.py`
changes that file, re-paste it into the `const DATA = …` assignment in the HTML.

## Contributing results for a new model

See [CONTRIBUTING.md](CONTRIBUTING.md). Short version: run the standard
campaign (20 shared instances × 3 runs, effort high), commit the **raw run
files**, regenerate the cards, and make sure `validate_contribution.py`
passes — CI recomputes every score from your raw outputs.

## Model drift

Providers retune models behind stable names. Every run therefore records its
`timestamp` (UTC) and the **served model version** reported by the API
(`response_model`); model cards display the data period and served versions.
Never pool runs across periods without checking these.

## Method notes

- **Condition**: pure model via API, single turn, no tools. With tools the
  task collapses into "write a SAT solver" — a different (and easier) skill.
- **Effort** is expressed on the Anthropic scale (low…max) and mapped per
  provider (`providers.py`); mappings are approximate by nature. Runs record the
  parameter actually sent in `thinking_param` — but **only since the field was
  added**: the `study` (240), `baseline` (20) and `smoke` (1) runs predate it and
  carry no `thinking_param` at all, which the model cards report honestly as
  *not recorded*. Cards break results out **by campaign** — never pool runs made
  with different reasoning configurations.
- **Gemini reasoning control differs by family.** Gemini 3+ takes the semantic
  `thinking_level` (minimal/low/medium/high); `thinking_budget` is legacy there
  and Google documents it as giving suboptimal results (the two are mutually
  exclusive — sending both is a 400). Gemini 2.5 and older only accept
  `thinking_budget`. The adapter branches on the family.
  *Known issue:* the first campaign (tag `study`, 2026-07-27) ran an earlier
  adapter that sent the legacy `thinking_budget=16384` to Gemini 3 models. Those
  runs predate the `thinking_param` field, so this is reconstructed from the code
  history, **not** recorded in the run files — read the first row below as "the
  study campaign as it actually ran", not as a verified parameter. Everything
  else is `gemini-3.6-flash` on instance `gen4b3_s1002`:

  | configuration | n | reasoning tokens | edge_accuracy |
  |---|---|---|---|
  | study campaign as run (legacy budget, param not recorded) | 3 | ~40,400 | 0.542 |
  | `thinking_level=HIGH` (tag `effortcheck`) | 3 | ~34,200 | 0.531 |
  | `thinking_level=LOW` (tag `effortcheck`) | 3 | ~9,200 | 0.531 |
  | `thinking_budget=16384` on **Gemini 2.5** (tag `smoke25`) | 2 | **16,380 / 16,381** | — |

  One firm conclusion: the family split is real. Gemini 2.5 honors
  `thinking_budget` to the token (both runs landed within 1 token of the cap),
  while Gemini 3 spent 2–2.5× the same nominal cap — consistent with it ignoring
  the legacy knob and falling back to its default (`high`), which is why the
  legacy campaign was *not* materially handicapped and its numbers stand.
  `thinking_level` also demonstrably binds: LOW spends 3.7× fewer thinking tokens
  than HIGH.

  ⚠️ **That table does not show whether thinking longer helps** — it is one
  instance, one model, n=3 per cell, and HIGH's three runs spanned 0.312–0.750,
  so the two cells (0.5310 and 0.5313) match by coincidence. The observational
  correlation could not settle it either: **within each model** it runs r = −0.32
  to +0.08 (the two negative extremes individually significant at p<0.05), while
  **pooled** across the 240 `study` runs the sign flips to r = +0.23 (p = 0.0004)
  purely because flash-lite both thinks least and scores worst — a textbook
  Simpson's paradox. Both readings are observational and confounded by instance
  difficulty. Only a controlled sweep could answer it, and one has now been run:

### Does thinking longer help? Yes — campaign `sweep36`

**4 `thinking_level` values × the same 20 instances × 3 runs** on
`gemini-3.6-flash` (240 runs), compared paired per instance.

| level | thinking tokens/run | edge_acc (mean ± sd) | $/run | exact trees |
|---|---|---|---|---|
| `MINIMAL` | 0 | 0.277 ± 0.068 | $0.005 | 0/60 |
| `LOW` | 11,657 | 0.442 ± 0.149 | $0.092 | 1/60 |
| `MEDIUM` | 31,652 | 0.520 ± 0.113 | $0.242 | 0/60 |
| `HIGH` | 37,477 | 0.572 ± 0.113 | $0.285 | 2/60 |

Paired per instance (n=20, df=19; |t|>2.093 significant at 95%): HIGH − MINIMAL
**+0.295, t=10.33, wins 20/20**; LOW − MINIMAL +0.166, t=4.12, 18/20; HIGH − LOW
+0.130, t=4.22, 18/20; HIGH − MEDIUM +0.052, t=2.50, 14/20 — all significant.
Only MEDIUM − LOW (+0.077, t=2.01, 14/20) falls just short.

1. **The effect rivals the choice of model.** One model spans 0.277→0.572
   (+0.295) across thinking settings; the entire six-model spread is 0.286→0.659
   (+0.373). So **a cross-model comparison that does not hold the thinking
   setting fixed is close to meaningless** — including, in part, the tables
   above, where `study` and `gen25` used different nominal settings.
2. **Diminishing returns, never negative.** MINIMAL→LOW buys +0.166 for
   +$0.087/run (≈$0.52 per point of score); MEDIUM→HIGH buys +0.052 for
   +$0.043. Per point of score, LOW costs about half what MEDIUM and HIGH do.
3. **It reverses a claim this repo briefly made.** The n=3 probe showed 0.531 for
   both LOW and HIGH and was written up as "thinking longer buys no accuracy".
   Across 20 instances those same two settings differ by **+0.130**. One instance
   produced a false negative — the exact failure this benchmark's own headline
   finding warns about, committed on its own experiment.

Scope: one model, 20 instances, one provider; whether the curve holds elsewhere
is untested. `MINIMAL` is a Gemini-only floor (`providers.py` rejects it for
other providers rather than silently substituting their own).
- Verdicts: `ok` (exact match with the unique solution) · `model error`
  (legal tree, violates ≥1 clue) · `malformed answer` · `BENCH BUG` (valid
  but ≠ reference → instance under-determined, discard and report).

## Licence

[MIT](LICENSE) — code, generated instances, raw run files and documentation
alike. Use it, fork it, quote the numbers; no permission needed.

If you publish results based on this benchmark, a link back is appreciated (not
required) — and please say which campaign and which data period you used, since
models change behind stable names.

## Attribution and independence

This project is **not affiliated with, endorsed by, or sponsored by** Google,
Anthropic, OpenAI, or any model provider. Model names are their owners'
trademarks and are used descriptively.

Two classes of number in this repo are **not** measured here and are labelled as
such wherever they appear:

- **Third-party benchmark figures** (HLE, ARC-AGI-2, GPQA, the Artificial
  Analysis index) are published by their respective authors and quoted for
  context only — see the comparison discussion above.
- **Per-token list prices** are transcribed from the providers' public pricing
  pages into `PRICING` in `model_card.py`. Every dollar figure in this repo is
  computed from those prices and the token counts recorded in the run files; the
  prices themselves are not verifiable from `runs/` and go stale without notice.

Everything else — every score, token count, duration and significance test — is
computed from the raw files in `runs/` and can be recomputed with
`uv run validate_contribution.py` and `uv run model_card.py`.
