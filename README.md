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

**That agreement no longer holds at the top** (campaign `gen38`, below):
`gemini-3.8-flash` scores 0.775 against `3.1-pro`'s 0.659 — a Flash above the
Pro of its own era, which none of the third-party orderings quoted here
predicts. Two things stop it being a clean refutation: the two numbers come from
campaigns with different reasoning parameters (`gen38` records
`thinking_level=HIGH`, `study` predates the field and sent a legacy budget), and
no 3.1-pro run exists at a *recorded* HIGH. Treat the cross-generation ordering
as open until one does.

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

### No tools — and no harness either

Those are two different exclusions and this benchmark applies both. Beyond the
code-interpreter argument above, the runs carry no scaffolding of any kind: one
API call, one sample, no majority vote, no best-of-N, no self-critique loop, no
retry on a malformed answer, no prompt decomposition. Every number in this repo
is therefore a property of **a single model call**, not of a system built around
one.

That distinction bites harder here than in most benchmarks, because **an answer
can be checked without the ground truth**. Uniqueness is SAT-proven, so a tree
satisfying every clue *is* the reference tree — and clue satisfaction is
mechanical (`indep_check.py`: no solver, no truth file). A harness can thus
verify its own candidate and resample when it fails. The 3 samples per instance
in campaigns `study`, `gen25` and `gen38` are exactly a best-of-3 draw, so that
harness can be simulated on the stored runs at no extra cost:

| Model | 1 sample, exact | best-of-3 + clue rejection | expected if independent |
|---|---|---|---|
| gemini-3.8-flash | 20/60 = 0.333 | **12/20 = 0.600** | 0.704 |
| gemini-3.1-pro-preview | 10/60 = 0.167 | **8/20 = 0.400** | 0.421 |
| gemini-3.7-flash | 7/60 = 0.117 | 6/20 = 0.300 | 0.311 |
| gemini-3.6-flash | 2/60 = 0.033 | 2/20 = 0.100 | 0.097 |
| gemini-3.5-flash | 2/60 = 0.033 | 2/20 = 0.100 | 0.097 |
| flash-lite, 2.5-flash, 2.5-pro | 0/60 = 0.000 | 0/20 = 0.000 | 0.000 |

Three readings. First, **the headline numbers are a floor, not a ceiling**:
3.8-flash solves 60 % of the puzzles outright, and 3.1-pro 40 %, for up to 3×
the token bill (less in practice — a verified first sample stops the loop),
against apparent single-sample rates of 33 % and 17 %. Second, the weaker models
land where independent resampling predicts (0.400 vs 0.421 expected; 0.300 vs
0.311), but **3.8-flash falls clearly short of it** (0.600 against 0.704), which
is what you see when a model's failures are concentrated on instances it cannot
do at all rather than spread as bad luck — resampling cannot rescue those. On
n=20 all of this is suggestive, not established. Third, **rejection sampling
amplifies a capability, it cannot create one**: three of the eight models never
produced a single clue-satisfying tree in 60 attempts, and best-of-3 leaves them
at exactly zero.

The selection rule is honest — it reads the clues only, never `truth` — and the
verification it leans on is exact: across the 475 scored runs of those three
campaigns, 41 are clue-valid and **all 41 are identical to the reference** (zero
`BENCH BUG`). That is the uniqueness proof holding up against real model output,
not just against the solver that produced it.

**Not measured, and deliberately out of scope:** ranking *invalid* answers by
how many clues they violate (which could lift `edge_accuracy` as well, not only
exact solves), and any multi-turn self-critique. Both are tool-free harnesses.
If you report a harnessed score, say so — it is not comparable with the tables
below.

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

### The Flash generation that followed (campaign `gen38`, 2026-09-02)

`gemini-3.7-flash` and `gemini-3.8-flash`, standard campaign (20 shared
instances × 3 runs, effort `high` → `thinking_level=HIGH`, 120 runs). The
baseline row is the `HIGH` cell of `sweep36` — the only 3.6-flash batch run at
that same recorded `thinking_level`, so the reasoning setting is held fixed
across all three rows. The `study` campaign is deliberately *not* the baseline
here: it predates `thinking_param` and sent the legacy budget.

| Model | edge_acc (mean ± sd) | solved exactly | delivered | reasoning tokens/run | $/run |
|---|---|---|---|---|---|
| gemini-3.6-flash (`sweep36` HIGH) | 0.572 ± 0.113 | 2/60 | 60/60 | 37,477 | $0.285 |
| gemini-3.7-flash | 0.643 ± 0.163 | 7/60 | 60/60 | 40,306 | $0.307 |
| **gemini-3.8-flash** | **0.775 ± 0.164** | **20/60** | 59/60 | 56,506 | $0.429 |

Paired per instance (n=20, df=19; |t|>2.093 significant at 95%): 3.7 − 3.6
**+0.071** (t=2.68, wins 16/20); 3.8 − 3.6 **+0.203** (t=6.60, 19/20);
3.8 − 3.7 **+0.132** (t=3.79, 15/20) — all three significant.

Same basis as the tables above: mean of per-instance means, ± sample sd
across the 20 instances, so every model is weighted identically per puzzle. The per-campaign
rows in `cards/` average **runs** instead and therefore read slightly
differently (3.8-flash: 0.774 ± 0.215 there against 0.775 ± 0.164 here) — the
cards say so in their own notes; neither figure is wrong, they answer different
questions. The `solved exactly` and `delivered` columns use all 60 runs as
their denominator.

**3.8-flash is the first model here past 0.75, and it gets there as a Flash.**
It also doubles the exact-solve count of the best previous model (20/60 against
3.1-pro's 10/60) — the first real movement in the `identical` column, which is
the metric this README asks you to read when partial credit is no use to you.

**The cost per point of score differs sharply between the two.** 3.7 buys +0.071
for +$0.022/run — **$0.31 per point**, cheaper than any lever `sweep36` measured
on 3.6 (MINIMAL→LOW cost $0.52 per point, MEDIUM→HIGH $0.83). 3.8 buys its
further +0.132 for +$0.122/run, i.e. **$0.92 per point**. The
diminishing-returns shape found on the thinking axis reappears on the
generation axis.

**Read 3.8's delivery rate.** Its single unscored run out of 60 is a truncation,
not a reasoning failure: `MAX_TOKENS` at 63,996 of the 64,000 budget — 61,438
thinking tokens against 2,558 of answer. Three runs in all stopped on
`MAX_TOKENS`; the other two still delivered a parsable tree (one of them a
perfect one). Expect occasional truncation on 3.8, and report it rather than
dropping it.

**3.8-flash stops thinking when it has solved the puzzle, and otherwise runs
into a plateau.** Its 60 runs split into two groups with nothing in between:

| reasoning tokens | runs | exact solves | edge_acc range |
|---|---|---|---|
| 26,727 – 59,391 | 19 | **19/19** | 1.000 throughout |
| 61,436 – 61,443 | 39 | **0/39** | 0.294 – 0.969 |
| 79,674 and 86,987 | 2 | 1/2 | 0.633 and 1.000 |

39 of 60 runs land inside a **7-token window** around 61,440 (= 60 × 1024), an
internal thinking limit rather than anything this repo sets — the other three
models in this comparison show no such clustering (their largest 10-token
bucket holds 2 runs, 3 %, against 42 % for 3.8). Every run that finished below
that plateau reconstructed the tree exactly; no run that hit it did. The two
that overran it split one each way.

The direction of that arrow matters: token count is an **outcome** of solving,
not a lever that causes it. This says nothing about whether making 3.8 think
longer would help — `sweep36` is the only controlled evidence on that question
and it covers a different model. What it does give is a **free reject signal**:
for this model, on this benchmark, whether a run stopped early tells you
whether it is right, without looking at the answer or the clues. That is
cheaper than the clue check described under *No tools — and no harness either*,
and it is exactly the kind of signal a harness would exploit.

Prices: 3.7 and 3.8 are entered in `PRICING` at their **standard** rate
($1.50/$7.50 per Mtok), the same basis as the 3.6-flash entry above. Both list
at a promotional half price through 2026-12-31, so the actual bill for this
campaign was about half the $44.13 the `$/run` column implies.

Full details: [`cards/`](cards/) (per-model cards + paired comparison) and the
interactive report `cards/study_report.html`. For **all models side by side on
the 20 shared instances** — the only table in the repo that puts campaigns in
one grid, with each column's campaign and reasoning parameter named above it —
see the first section of [`cards/comparison.md`](cards/comparison.md).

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
| `cards/study_data.json` | Generated compact per-run blob (campaigns `study` + `gen25` + `gen38` — the `CAMPAIGNS` tuple in `report_data.py`) used by the report. |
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
  No harness either: one sample, no best-of-N, no self-critique, no retry —
  see [No tools — and no harness either](#no-tools--and-no-harness-either)
  for what a tool-free harness would be worth here (measured: a lot).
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
