# Model Card — gemini-3.8-flash

- **Provider**: gemini
- **Data period**: 2026-09-02T17:06 → 2026-09-02T18:13 UTC
- **Served model version(s)**: gemini-3.8-flash — providers can retune a model behind a stable name (model drift); check periods and served versions before pooling or comparing runs
- **Benchmark**: Genealogy — 21 instances: 29–33 people, 30–54 clues (0 direct, 9–33 non-local), 30–34 edges to find; uniqueness SAT-proven per instance
- **Condition**: pure model via API, no tools, single turn
- **Runs**: 62 (0 errored) — generated 2026-09-02 18:56 UTC

## Summary by effort

⚠️ **This table pools campaigns and instance sets.** An effort row mixes every campaign that used that effort level, including runs made on different instances (e.g. the `xl_reference` grid alongside the 20 shared puzzles) and under different reasoning configurations. Do not quote a number from here — quote the per-campaign table below. Campaigns pooled: gen38, probe38, smoke38.

| effort | runs | scored | identical | edge_acc (mean ± sd) | min / max | out tokens (mean) | reasoning tokens (mean) | duration (mean) | total cost |
|---|---|---|---|---|---|---|---|---|---|
| high | 61 | 60/61 | 20/61 | 0.771 ± 0.215 | 0.294 / 1.000 | 493 | 56587 | 164 s | $26.183 |
| low | 1 | 1/1 | 0/1 | 0.265 | 0.265 / 0.265 | 398 | – | 4 s | $0.004 |
| **all** | 62 | 61/62 | 20/62 | 0.762 ± 0.223 | 0.265 / 1.000 | 492 | 56587 | 162 s | $26.187 |

## Summary by campaign

⚠️ Campaigns can differ in request configuration — check `thinking_param` in the run files before pooling.

| campaign (tag) | thinking param | runs | scored | identical | edge_acc (mean ± sd) | min / max | out tokens (mean) | reasoning tokens (mean) | duration (mean) | total cost |
|---|---|---|---|---|---|---|---|---|---|---|
| gen38 | `{"thinking_level": "HIGH"}` | 60 | 59/60 | 20/60 | 0.774 ± 0.215 | 0.294 / 1.000 | 495 | 56506 | 164 s | $25.718 |
| probe38 | `{"thinking_level": "HIGH"}` | 1 | 1/1 | 0/1 | 0.559 | 0.559 / 0.559 | 376 | 61440 | 169 s | $0.465 |
| smoke38 | `{"thinking_level": "LOW"}` | 1 | 1/1 | 0/1 | 0.265 | 0.265 / 0.265 | 398 | – | 4 s | $0.004 |

## Summary by instance

| instance | runs | scored | identical | edge_acc (mean ± sd) | min / max | out tokens (mean) | reasoning tokens (mean) | duration (mean) | total cost |
|---|---|---|---|---|---|---|---|---|---|
| gen4b3_s1002 | 3 | 3/3 | 0/3 | 0.729 ± 0.101 | 0.656 / 0.844 | 463 | 61440 | 176 s | $1.396 |
| gen4b3_s1006 | 3 | 3/3 | 0/3 | 0.598 ± 0.151 | 0.471 / 0.765 | 375 | 61439 | 182 s | $1.395 |
| gen4b3_s1015 | 3 | 3/3 | 2/3 | 0.875 ± 0.217 | 0.625 / 1.000 | 430 | 43441 | 128 s | $0.990 |
| gen4b3_s1027 | 3 | 3/3 | 0/3 | 0.698 ± 0.235 | 0.562 / 0.969 | 365 | 61439 | 182 s | $1.394 |
| gen4b3_s1031 | 3 | 3/3 | 1/3 | 0.892 ± 0.094 | 0.824 / 1.000 | 558 | 67518 | 196 s | $1.535 |
| gen4b3_s1039 | 3 | 3/3 | 0/3 | 0.490 ± 0.267 | 0.294 / 0.794 | 422 | 61436 | 178 s | $1.395 |
| gen4b3_s1040 | 3 | 3/3 | 2/3 | 0.961 ± 0.068 | 0.882 / 1.000 | 399 | 39272 | 120 s | $0.896 |
| gen4b3_s1104 | 3 | 3/3 | 3/3 | 1.000 ± 0.000 | 1.000 / 1.000 | 479 | 49111 | 141 s | $1.119 |
| gen4b3_s1106 | 3 | 3/3 | 0/3 | 0.615 ± 0.181 | 0.406 / 0.719 | 488 | 61439 | 179 s | $1.397 |
| gen4b3_s1112 | 3 | 3/3 | 1/3 | 0.917 ± 0.096 | 0.812 / 1.000 | 423 | 57632 | 164 s | $1.309 |
| gen4b3_s1114 | 3 | 3/3 | 1/3 | 0.833 ± 0.144 | 0.750 / 1.000 | 393 | 56224 | 162 s | $1.277 |
| gen4b3_s1138 | 3 | 2/3 | 1/3 | 0.817 ± 0.260 | 0.633 / 1.000 | 1097 | 58787 | 174 s | $1.350 |
| gen4b3_s1142 | 3 | 3/3 | 0/3 | 0.531 ± 0.248 | 0.344 / 0.812 | 409 | 61438 | 179 s | $1.395 |
| gen4b3_s1144 | 3 | 3/3 | 1/3 | 0.833 ± 0.153 | 0.700 / 1.000 | 827 | 60206 | 178 s | $1.376 |
| gen4b3_s1146 | 3 | 3/3 | 0/3 | 0.656 ± 0.139 | 0.500 / 0.767 | 358 | 61439 | 179 s | $1.394 |
| gen4b3_s1149 | 3 | 3/3 | 1/3 | 0.656 ± 0.299 | 0.467 / 1.000 | 406 | 54969 | 157 s | $1.249 |
| gen4b3_s1165 | 3 | 3/3 | 3/3 | 1.000 ± 0.000 | 1.000 / 1.000 | 357 | 43408 | 124 s | $0.989 |
| gen4b3_s1166 | 3 | 3/3 | 2/3 | 0.892 ± 0.187 | 0.676 / 1.000 | 755 | 57891 | 167 s | $1.324 |
| gen4b3_s1169 | 3 | 3/3 | 0/3 | 0.559 ± 0.147 | 0.412 / 0.706 | 519 | 61439 | 176 s | $1.397 |
| gen4b3_s1206 | 3 | 3/3 | 2/3 | 0.948 ± 0.090 | 0.844 / 1.000 | 382 | 50149 | 143 s | $1.140 |
| xl_reference | 2 | 2/2 | 0/2 | 0.412 ± 0.208 | 0.265 / 0.559 | 387 | 61440 | 87 s | $0.469 |

## Runs

| batch | instance | run | effort | verdict | edge_acc | correct | tokens in / out / reasoning | duration | cost | first violated clue |
|---|---|---|---|---|---|---|---|---|---|---|
| 20260902_170614 | xl_reference | 0 | low | model error | 0.265 | 9/34 | 787 / 398 / None | 4 s | $0.0042 | n_children Irisette 2 |
| 20260902_170646 | xl_reference | 0 | high | model error | 0.559 | 19/34 | 787 / 376 / 61440 | 169 s | $0.4648 | either Petraina Irisina Darioel |
| 20260902_174201 | gen4b3_s1002 | 0 | high | model error | 0.844 | 27/32 | 676 / 506 / 61439 | 176 s | $0.4656 | n_children Biancaette 1 |
| 20260902_174201 | gen4b3_s1002 | 1 | high | model error | 0.656 | 21/32 | 676 / 378 / 61442 | 178 s | $0.4647 | n_children Norako 3 |
| 20260902_174201 | gen4b3_s1002 | 2 | high | model error | 0.688 | 22/32 | 676 / 505 / 61439 | 172 s | $0.4656 | n_children Nadiaard 2 |
| 20260902_174201 | gen4b3_s1006 | 0 | high | model error | 0.559 | 19/34 | 860 / 383 / 61439 | 178 s | $0.4650 | n_children Piotrette 3 |
| 20260902_174201 | gen4b3_s1006 | 1 | high | model error | 0.471 | 16/34 | 860 / 368 / 61440 | 192 s | $0.4648 | n_children Piotrette 3 |
| 20260902_174201 | gen4b3_s1006 | 2 | high | model error | 0.765 | 26/34 | 860 / 374 / 61437 | 176 s | $0.4649 | n_children Gustav 4 |
| 20260902_174201 | gen4b3_s1015 | 0 | high | model error | 0.625 | 20/32 | 714 / 538 / 61436 | 177 s | $0.4659 | n_founders 15 |
| 20260902_174201 | gen4b3_s1015 | 1 | high | ok | 1.000 | 32/32 | 714 / 376 / 28681 | 91 s | $0.2190 |  |
| 20260902_174201 | gen4b3_s1015 | 2 | high | ok | 1.000 | 32/32 | 714 / 375 / 40205 | 114 s | $0.3054 |  |
| 20260902_174201 | gen4b3_s1027 | 0 | high | model error | 0.562 | 18/32 | 661 / 373 / 61437 | 181 s | $0.4646 | n_children Anouksen 3 |
| 20260902_174201 | gen4b3_s1027 | 1 | high | model error | 0.969 | 31/32 | 661 / 356 / 61442 | 179 s | $0.4645 | n_children Iris 1 |
| 20260902_174201 | gen4b3_s1027 | 2 | high | model error | 0.562 | 18/32 | 661 / 365 / 61439 | 184 s | $0.4645 | n_children Anouksen 3 |
| 20260902_174201 | gen4b3_s1031 | 0 | high | model error | 0.824 | 28/34 | 722 / 927 / 61438 | 177 s | $0.4688 | n_founders 13 |
| 20260902_174201 | gen4b3_s1031 | 1 | high | model error | 0.853 | 29/34 | 722 / 378 / 61443 | 178 s | $0.4647 | n_founders 13 |
| 20260902_174201 | gen4b3_s1031 | 2 | high | ok | 1.000 | 34/34 | 722 / 370 / 79674 | 233 s | $0.6014 |  |
| 20260902_174201 | gen4b3_s1039 | 0 | high | model error | 0.382 | 13/34 | 764 / 376 / 61436 | 180 s | $0.4647 | n_children Petraov 4 |
| 20260902_174201 | gen4b3_s1039 | 1 | high | model error | 0.294 | 10/34 | 764 / 511 / 61437 | 177 s | $0.4658 | either Emilia Leonov Nadiaus |
| 20260902_174201 | gen4b3_s1039 | 2 | high | model error | 0.794 | 27/34 | 764 / 378 / 61436 | 178 s | $0.4648 | n_children Leonov 3 |
| 20260902_174201 | gen4b3_s1040 | 0 | high | model error | 0.882 | 30/34 | 746 / 400 / 61437 | 185 s | $0.4649 | n_children Leonard 1 |
| 20260902_174201 | gen4b3_s1040 | 1 | high | ok | 1.000 | 34/34 | 746 / 398 / 27981 | 89 s | $0.2140 |  |
| 20260902_174201 | gen4b3_s1040 | 2 | high | ok | 1.000 | 34/34 | 746 / 398 / 28398 | 86 s | $0.2171 |  |
| 20260902_174201 | gen4b3_s1104 | 0 | high | ok | 1.000 | 34/34 | 744 / 388 / 53190 | 155 s | $0.4030 |  |
| 20260902_174201 | gen4b3_s1104 | 1 | high | ok | 1.000 | 34/34 | 744 / 524 / 57947 | 165 s | $0.4396 |  |
| 20260902_174201 | gen4b3_s1104 | 2 | high | ok | 1.000 | 34/34 | 744 / 524 / 36197 | 103 s | $0.2765 |  |
| 20260902_174201 | gen4b3_s1106 | 0 | high | model error | 0.719 | 23/32 | 719 / 483 / 61436 | 181 s | $0.4655 | n_children Nadiael 3 |
| 20260902_174201 | gen4b3_s1106 | 1 | high | model error | 0.406 | 13/32 | 719 / 501 / 61439 | 179 s | $0.4656 | n_children Nadiaov 3 |
| 20260902_174201 | gen4b3_s1106 | 2 | high | model error | 0.719 | 23/32 | 719 / 481 / 61442 | 176 s | $0.4655 | n_children Nadiaov 3 |
| 20260902_174201 | gen4b3_s1112 | 0 | high | ok | 1.000 | 32/32 | 709 / 378 / 50013 | 141 s | $0.3790 |  |
| 20260902_174201 | gen4b3_s1112 | 1 | high | malformed answer | 0.938 | 30/32 | 709 / 386 / 61443 | 171 s | $0.4648 |  |
| 20260902_174201 | gen4b3_s1112 | 2 | high | model error | 0.812 | 26/32 | 709 / 504 / 61441 | 179 s | $0.4657 | sib Marcoel Tomas |
| 20260902_174201 | gen4b3_s1114 | 0 | high | ok | 1.000 | 32/32 | 751 / 393 / 45795 | 128 s | $0.3475 |  |
| 20260902_174201 | gen4b3_s1114 | 1 | high | model error | 0.750 | 24/32 | 751 / 395 / 61437 | 175 s | $0.4649 | n_children Darious 3 |
| 20260902_174201 | gen4b3_s1114 | 2 | high | model error | 0.750 | 24/32 | 751 / 392 / 61441 | 181 s | $0.4649 | n_children Darious 3 |
| 20260902_174201 | gen4b3_s1138 | 0 | high | ok | 1.000 | 30/30 | 659 / 359 / 27936 | 80 s | $0.2132 |  |
| 20260902_174201 | gen4b3_s1138 | 1 | high | model error | 0.633 | 19/30 | 659 / 375 / 86987 | 253 s | $0.6562 | n_founders 16 |
| 20260902_174201 | gen4b3_s1138 | 2 | high | unparseable output | – | –/– | 659 / 2558 / 61438 | 188 s | $0.4810 |  |
| 20260902_174201 | gen4b3_s1142 | 0 | high | model error | 0.812 | 26/32 | 679 / 494 / 61437 | 183 s | $0.4655 | n_children Arloia 2 |
| 20260902_174201 | gen4b3_s1142 | 1 | high | model error | 0.344 | 11/32 | 679 / 368 / 61440 | 175 s | $0.4646 | grand Iris Miraina |
| 20260902_174201 | gen4b3_s1142 | 2 | high | model error | 0.438 | 14/32 | 679 / 365 / 61438 | 179 s | $0.4645 | n_children Freyael 1 |
| 20260902_174201 | gen4b3_s1144 | 0 | high | model error | 0.800 | 24/30 | 723 / 1164 / 61440 | 185 s | $0.4706 | n_children Emilsen 3 |
| 20260902_174201 | gen4b3_s1144 | 1 | high | model error | 0.700 | 21/30 | 723 / 846 / 61437 | 182 s | $0.4682 | n_children Freyako 3 |
| 20260902_174201 | gen4b3_s1144 | 2 | high | ok | 1.000 | 30/30 | 723 / 471 / 57741 | 166 s | $0.4377 |  |
| 20260902_174201 | gen4b3_s1146 | 0 | high | model error | 0.767 | 23/30 | 812 / 366 / 61441 | 182 s | $0.4648 | auncle Gretako Coraard |
| 20260902_174201 | gen4b3_s1146 | 1 | high | model error | 0.500 | 15/30 | 812 / 351 / 61439 | 181 s | $0.4646 | auncle Gretako Coraard |
| 20260902_174201 | gen4b3_s1146 | 2 | high | model error | 0.700 | 21/30 | 812 / 358 / 61438 | 174 s | $0.4647 | n_children Emilina 2 |
| 20260902_174201 | gen4b3_s1149 | 0 | high | model error | 0.500 | 15/30 | 680 / 504 / 61441 | 179 s | $0.4656 | grand Emilette Cora |
| 20260902_174201 | gen4b3_s1149 | 1 | high | ok | 1.000 | 30/30 | 680 / 352 / 42024 | 118 s | $0.3188 |  |
| 20260902_174201 | gen4b3_s1149 | 2 | high | model error | 0.467 | 14/30 | 680 / 361 / 61441 | 176 s | $0.4645 | n_founders 14 |
| 20260902_174201 | gen4b3_s1165 | 0 | high | ok | 1.000 | 32/32 | 958 / 383 / 48517 | 138 s | $0.3682 |  |
| 20260902_174201 | gen4b3_s1165 | 1 | high | ok | 1.000 | 32/32 | 958 / 383 / 54979 | 154 s | $0.4167 |  |
| 20260902_174201 | gen4b3_s1165 | 2 | high | ok | 1.000 | 32/32 | 958 / 306 / 26727 | 80 s | $0.2042 |  |
| 20260902_174201 | gen4b3_s1166 | 0 | high | malformed answer | 0.676 | 23/34 | 965 / 1506 / 61438 | 181 s | $0.4735 |  |
| 20260902_174201 | gen4b3_s1166 | 1 | high | ok | 1.000 | 34/34 | 965 / 380 / 52844 | 148 s | $0.4006 |  |
| 20260902_174201 | gen4b3_s1166 | 2 | high | ok | 1.000 | 34/34 | 965 / 380 / 59391 | 171 s | $0.4497 |  |
| 20260902_174201 | gen4b3_s1169 | 0 | high | model error | 0.706 | 24/34 | 739 / 547 / 61438 | 179 s | $0.4660 | n_children Felix 3 |
| 20260902_174201 | gen4b3_s1169 | 1 | high | model error | 0.412 | 14/34 | 739 / 446 / 61442 | 180 s | $0.4653 | either Piotrov Petraov Ottoko |
| 20260902_174201 | gen4b3_s1169 | 2 | high | model error | 0.559 | 19/34 | 739 / 564 / 61438 | 169 s | $0.4661 | n_children Felix 3 |
| 20260902_174201 | gen4b3_s1206 | 0 | high | model error | 0.844 | 27/32 | 668 / 384 / 61438 | 176 s | $0.4647 | n_children Miraus 1 |
| 20260902_174201 | gen4b3_s1206 | 1 | high | ok | 1.000 | 32/32 | 668 / 381 / 32648 | 93 s | $0.2487 |  |
| 20260902_174201 | gen4b3_s1206 | 2 | high | ok | 1.000 | 32/32 | 668 / 381 / 56360 | 161 s | $0.4266 |  |

## Reading notes

- **edge_accuracy** = correctly found parent-child edges / all edges in that instance's true tree (the denominator is per instance — 30–34 here — not a fixed 34). **identical** = exact match with the unique solution.
- **scored** = runs that produced a parsable tree, out of all runs. **identical** is always out of *all* runs: an unparsable answer did not solve the puzzle. The mean ± sd covers the scored runs only, so read it next to the delivery rate.
- Basis: aggregate rows average **runs**, not per-instance means. For a puzzle-weighted figure use the per-instance table in `comparison.md`.
- Verdicts: `ok` (identical) · `model error` (legal assignment, violates ≥1 clue) · `malformed answer` (illegal structure) · `BENCH BUG` (valid but ≠ reference → discard, benchmark bug).
- Reasoning tokens: Anthropic/OpenAI include them in output_tokens (shown as detail); Gemini bills them on top of output_tokens.
- Cost from the PRICING table in model_card.py: $1.5/M in, $7.5/M out.
