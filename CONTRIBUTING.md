# Contributing model results

Contributions add **runs for a new model** (or a new effort level / a fresh
period for an existing model). The unit of contribution is the raw run file —
scores and cards are derived artifacts that CI can recompute and verify.

## The standard campaign

1. **Do not modify `instances/` or existing files under `runs/`.** Everyone runs
   the same shared pool — the comparison is paired per instance. (Adding a new
   *tier* of instances is a separate kind of PR: include generator params, seeds,
   and SAT proof.)
2. If your provider is not in `providers.py`, add an adapter that returns the
   normalized dict (see the module docstring): raw output, reasoning text,
   normalized token usage, raw payload, stop reason, served model version, and
   `thinking_param` — the reasoning knob your adapter actually sent.
3. Run the campaign:

   ```bash
   uv run eval_harness.py --instances "instances/*.json" --runs 3 \
       --parallel 5 --effort high --tag study --model <model>
   ```

   20 instances × 3 runs, effort `high`, pure-model condition (no tools, no
   system prompt, single turn). Provider failures are valid data — keep them.

   The `--effort` scale is `minimal / low / medium / high / xhigh / max`, mapped
   per provider in `providers.py`; `minimal` is a Gemini-only floor and is
   rejected elsewhere rather than silently substituted. **The standard campaign
   is `high`** — campaign `sweep36` showed the thinking setting moves the score
   almost as much as the choice of model, so a run at another effort is a
   different experiment and belongs under its own `--tag`.
4. Add pricing for your model to `PRICING` in `model_card.py` (USD per 1M
   tokens, with a source **and a date** in the PR description).
5. Regenerate the derived artifacts:

   ```bash
   uv run model_card.py       # cards/*.md + cards/comparison.md
   uv run report_data.py      # cards/study_data.json
   ```

   `cards/study_report.html` is hand-maintained and embeds a copy of
   `study_data.json` inline; if your runs land in a campaign listed in
   `CAMPAIGNS` in `report_data.py` (`study`, `gen25`, `gen38`),
   re-paste that file into its `const DATA = …` assignment too.
6. Self-check before pushing:

   ```bash
   uv run validate_contribution.py   # must end "N/N run files pass"
   uv run rescore.py --dry-run       # must end "0 run file(s) would change"
   uv run score_xl.py                # scorer self-test, must print "ok"
   ```

   Never hand-edit a `score` block. Scores are derived from `output_text`; when
   the extractor or the scorer changes, `rescore.py` re-derives them in place
   and leaves every raw field untouched.

## Existing campaigns (`--tag`)

Cards and the comparison are **broken out per campaign and never pooled**,
because campaigns can differ in reasoning configuration and instance coverage.
Current tags in `runs/`: `study` (240), `sweep36` (240), `gen25` (120),
`gen38` (120), `baseline` (20), `effortcheck` (6), `smoke25` (2),
`sweepsmoke` (2), `smoke` (1), `smoke37` (1), `smoke38` (1), `probe38` (1).
Reuse `study` only for a genuine standard-campaign run (20 shared instances × 3,
effort `high`); anything else gets a new tag. Note that the four original `study`
models predate the `thinking_param` field — see *Method notes* in the README for
what that means and why those numbers still stand.

## What a run file must contain

`validate_contribution.py` (run by CI on every PR) enforces:

| Requirement | Why |
|---|---|
| `timestamp` (ISO 8601 UTC) and `response_model` (served version) | **Model drift**: models change behind stable names; undated results are not comparable |
| `config` (provider, model, effort, max_tokens, condition) | Reproducibility of the call |
| `run_index`, `batch_id`, `duration_s` | Which run of which batch, and how long it took |
| `instance_id` naming a file present in `instances/` | Replayability. A run with no `instance_id` is assumed to be the `xl_reference` grid — that fallback exists only for the earliest runs, which predate the field; new contributions must set it |
| `output_text`, `reasoning_text`, `usage` (with `input_tokens`/`output_tokens`), non-empty `raw_content`, `stop_reason` | Raw evidence — derived numbers are never trusted alone |
| Stored score == score **recomputed from `output_text`** | Integrity: CI re-parses your raw outputs and re-scores them against the instance ground truth |

A run carrying an `error` field (a recorded provider failure) is a valid
contribution and is exempt from the result and score checks — keep it.

CI (`.github/workflows/validate.yml`) runs the `score_xl.py` self-test, then
`validate_contribution.py` over every file in `runs/`, then regenerates
`cards/*.md` and fails if they differ from what you committed.

## PR checklist

- [ ] Raw run files under `runs/` (do not squash, edit, or prettify them)
- [ ] `uv run validate_contribution.py` passes locally
- [ ] `uv run rescore.py --dry-run` reports 0 files would change
- [ ] Derived artifacts regenerated (`uv run model_card.py`, `uv run report_data.py`)
- [ ] `cards/study_report.html` re-embedded, if you touched a campaign in
      `CAMPAIGNS` (`study`, `gen25`, `gen38`) — and its MODELS/GENS arrays
      extended if you added a model or a campaign to that tuple
- [ ] Pricing entry added with a source and a date
- [ ] PR description states: model, served version(s), date(s), total cost,
      the `--tag` used, and anything unusual (rate limiting, retries, refusals)

## Out of scope

- Runs produced with tools, retrieval, or multi-turn scaffolding (that is a
  different condition — open an issue if you want a tracked "agentic" track).
- Hand-edited run files. If a run went wrong, delete it and rerun; the batch
  does not need to be complete, but every file must be genuine.

## Licence

This project is [MIT](LICENSE). By opening a pull request you agree that your
contribution — code, run files and documentation — is released under the same
terms. Please do not contribute anything you do not have the right to relicense,
and do not paste provider output that their terms forbid you from redistributing.
