# Model Card — gemini-3.7-flash

- **Provider**: gemini
- **Data period**: 2026-09-02T17:05 → 2026-09-02T17:39 UTC
- **Served model version(s)**: gemini-3.7-flash — providers can retune a model behind a stable name (model drift); check periods and served versions before pooling or comparing runs
- **Benchmark**: Genealogy — 21 instances: 29–33 people, 30–54 clues (0 direct, 9–33 non-local), 30–34 edges to find; uniqueness SAT-proven per instance
- **Condition**: pure model via API, no tools, single turn
- **Runs**: 61 (0 errored) — generated 2026-09-02 18:42 UTC

## Summary by effort

⚠️ **This table pools campaigns and instance sets.** An effort row mixes every campaign that used that effort level, including runs made on different instances (e.g. the `xl_reference` grid alongside the 20 shared puzzles) and under different reasoning configurations. Do not quote a number from here — quote the per-campaign table below. Campaigns pooled: gen38, smoke37.

| effort | runs | scored | identical | edge_acc (mean ± sd) | min / max | out tokens (mean) | reasoning tokens (mean) | duration (mean) | total cost |
|---|---|---|---|---|---|---|---|---|---|
| high | 60 | 60/60 | 7/60 | 0.643 ± 0.202 | 0.250 / 1.000 | 445 | 40306 | 130 s | $18.405 |
| low | 1 | 1/1 | 0/1 | 0.559 | 0.559 / 0.559 | 408 | 2702 | 46 s | $0.025 |
| **all** | 61 | 61/61 | 7/61 | 0.642 ± 0.200 | 0.250 / 1.000 | 444 | 39690 | 129 s | $18.430 |

## Summary by campaign

⚠️ Campaigns can differ in request configuration — check `thinking_param` in the run files before pooling.

| campaign (tag) | thinking param | runs | scored | identical | edge_acc (mean ± sd) | min / max | out tokens (mean) | reasoning tokens (mean) | duration (mean) | total cost |
|---|---|---|---|---|---|---|---|---|---|---|
| gen38 | `{"thinking_level": "HIGH"}` | 60 | 60/60 | 7/60 | 0.643 ± 0.202 | 0.250 / 1.000 | 445 | 40306 | 130 s | $18.405 |
| smoke37 | `{"thinking_level": "LOW"}` | 1 | 1/1 | 0/1 | 0.559 | 0.559 / 0.559 | 408 | 2702 | 46 s | $0.025 |

## Summary by instance

| instance | runs | scored | identical | edge_acc (mean ± sd) | min / max | out tokens (mean) | reasoning tokens (mean) | duration (mean) | total cost |
|---|---|---|---|---|---|---|---|---|---|
| gen4b3_s1002 | 3 | 3/3 | 0/3 | 0.583 ± 0.096 | 0.500 / 0.688 | 382 | 44612 | 144 s | $1.015 |
| gen4b3_s1006 | 3 | 3/3 | 0/3 | 0.627 ± 0.045 | 0.588 / 0.676 | 383 | 41381 | 138 s | $0.944 |
| gen4b3_s1015 | 3 | 3/3 | 1/3 | 0.750 ± 0.219 | 0.594 / 1.000 | 376 | 37686 | 117 s | $0.860 |
| gen4b3_s1027 | 3 | 3/3 | 0/3 | 0.666 ± 0.110 | 0.562 / 0.781 | 318 | 41569 | 132 s | $0.945 |
| gen4b3_s1031 | 3 | 3/3 | 0/3 | 0.637 ± 0.033 | 0.618 / 0.676 | 489 | 42988 | 141 s | $0.981 |
| gen4b3_s1039 | 3 | 3/3 | 0/3 | 0.510 ± 0.033 | 0.471 / 0.529 | 455 | 42728 | 129 s | $0.975 |
| gen4b3_s1040 | 3 | 3/3 | 1/3 | 0.814 ± 0.162 | 0.706 / 1.000 | 491 | 37435 | 113 s | $0.857 |
| gen4b3_s1104 | 3 | 3/3 | 1/3 | 0.647 ± 0.311 | 0.412 / 1.000 | 515 | 38542 | 124 s | $0.882 |
| gen4b3_s1106 | 3 | 3/3 | 0/3 | 0.625 ± 0.125 | 0.500 / 0.750 | 452 | 45203 | 144 s | $1.030 |
| gen4b3_s1112 | 3 | 3/3 | 0/3 | 0.636 ± 0.260 | 0.344 / 0.844 | 468 | 37512 | 119 s | $0.858 |
| gen4b3_s1114 | 3 | 3/3 | 0/3 | 0.708 ± 0.188 | 0.531 / 0.906 | 436 | 38324 | 124 s | $0.875 |
| gen4b3_s1138 | 3 | 3/3 | 0/3 | 0.622 ± 0.135 | 0.467 / 0.700 | 414 | 40970 | 131 s | $0.934 |
| gen4b3_s1142 | 3 | 3/3 | 0/3 | 0.302 ± 0.048 | 0.250 / 0.344 | 477 | 37068 | 123 s | $0.848 |
| gen4b3_s1144 | 3 | 3/3 | 0/3 | 0.422 ± 0.039 | 0.400 / 0.467 | 407 | 41925 | 136 s | $0.956 |
| gen4b3_s1146 | 3 | 3/3 | 0/3 | 0.533 ± 0.034 | 0.500 / 0.567 | 404 | 41786 | 141 s | $0.953 |
| gen4b3_s1149 | 3 | 3/3 | 0/3 | 0.467 ± 0.218 | 0.267 / 0.700 | 471 | 44426 | 145 s | $1.013 |
| gen4b3_s1165 | 3 | 3/3 | 1/3 | 0.959 ± 0.036 | 0.938 / 1.000 | 425 | 30627 | 106 s | $0.703 |
| gen4b3_s1166 | 3 | 3/3 | 0/3 | 0.598 ± 0.068 | 0.559 / 0.676 | 509 | 41992 | 141 s | $0.961 |
| gen4b3_s1169 | 3 | 3/3 | 1/3 | 0.804 ± 0.225 | 0.559 / 1.000 | 564 | 44450 | 138 s | $1.016 |
| gen4b3_s1206 | 3 | 3/3 | 2/3 | 0.958 ± 0.072 | 0.875 / 1.000 | 466 | 34897 | 112 s | $0.799 |
| xl_reference | 1 | 1/1 | 0/1 | 0.559 | 0.559 / 0.559 | 408 | 2702 | 46 s | $0.025 |

## Runs

| batch | instance | run | effort | verdict | edge_acc | correct | tokens in / out / reasoning | duration | cost | first violated clue |
|---|---|---|---|---|---|---|---|---|---|---|
| 20260902_170518 | xl_reference | 0 | low | model error | 0.559 | 19/34 | 787 / 408 / 2702 | 46 s | $0.0245 | grand Nilsina Arlous |
| 20260902_171512 | gen4b3_s1002 | 0 | high | model error | 0.562 | 18/32 | 676 / 381 / 41952 | 143 s | $0.3185 | grand Darious Karlia |
| 20260902_171512 | gen4b3_s1002 | 1 | high | model error | 0.500 | 16/32 | 676 / 387 / 44424 | 138 s | $0.3371 | n_founders 16 |
| 20260902_171512 | gen4b3_s1002 | 2 | high | model error | 0.688 | 22/32 | 676 / 377 / 47459 | 152 s | $0.3598 | n_children Nadiaard 2 |
| 20260902_171512 | gen4b3_s1006 | 0 | high | model error | 0.618 | 21/34 | 860 / 390 / 43660 | 147 s | $0.3317 | n_children Elsaov 4 |
| 20260902_171512 | gen4b3_s1006 | 1 | high | model error | 0.676 | 23/34 | 860 / 384 / 37354 | 126 s | $0.2843 | n_founders 13 |
| 20260902_171512 | gen4b3_s1006 | 2 | high | model error | 0.588 | 20/34 | 860 / 375 / 43128 | 140 s | $0.3276 | n_children Olgaette 3 |
| 20260902_171512 | gen4b3_s1015 | 0 | high | ok | 1.000 | 32/32 | 714 / 376 / 37069 | 116 s | $0.2819 |  |
| 20260902_171512 | gen4b3_s1015 | 1 | high | model error | 0.594 | 19/32 | 714 / 377 / 38914 | 117 s | $0.2958 | auncle Felixko Gustavko |
| 20260902_171512 | gen4b3_s1015 | 2 | high | model error | 0.656 | 21/32 | 714 / 376 / 37076 | 119 s | $0.2820 | auncle Felixko Gustavko |
| 20260902_171512 | gen4b3_s1027 | 0 | high | model error | 0.562 | 18/32 | 661 / 285 / 39572 | 127 s | $0.2999 | n_children Ottosen 2 |
| 20260902_171512 | gen4b3_s1027 | 1 | high | model error | 0.781 | 25/32 | 661 / 358 / 44721 | 148 s | $0.3391 | grand Anouk Sofiael |
| 20260902_171512 | gen4b3_s1027 | 2 | high | model error | 0.656 | 21/32 | 661 / 310 / 40414 | 121 s | $0.3064 | n_children Anouksen 3 |
| 20260902_171512 | gen4b3_s1031 | 0 | high | model error | 0.618 | 21/34 | 722 / 386 / 40846 | 142 s | $0.3103 | either Petraette Lenaov Piotr |
| 20260902_171512 | gen4b3_s1031 | 1 | high | model error | 0.618 | 21/34 | 722 / 560 / 47801 | 156 s | $0.3638 | n_founders 13 |
| 20260902_171512 | gen4b3_s1031 | 2 | high | model error | 0.676 | 23/34 | 722 / 522 / 40316 | 126 s | $0.3074 | n_founders 13 |
| 20260902_171512 | gen4b3_s1039 | 0 | high | model error | 0.529 | 18/34 | 764 / 397 / 36600 | 121 s | $0.2786 | n_founders 15 |
| 20260902_171512 | gen4b3_s1039 | 1 | high | model error | 0.529 | 18/34 | 764 / 408 / 43129 | 110 s | $0.3277 | n_children Cyrusia 2 |
| 20260902_171512 | gen4b3_s1039 | 2 | high | model error | 0.471 | 16/34 | 764 / 560 / 48455 | 156 s | $0.3688 | n_founders 15 |
| 20260902_171512 | gen4b3_s1040 | 0 | high | model error | 0.706 | 24/34 | 746 / 404 / 35241 | 104 s | $0.2685 | n_founders 16 |
| 20260902_171512 | gen4b3_s1040 | 1 | high | ok | 1.000 | 34/34 | 746 / 534 / 32586 | 105 s | $0.2495 |  |
| 20260902_171512 | gen4b3_s1040 | 2 | high | malformed answer | 0.735 | 25/34 | 746 / 535 / 44477 | 132 s | $0.3387 |  |
| 20260902_171512 | gen4b3_s1104 | 0 | high | model error | 0.529 | 18/34 | 744 / 413 / 36417 | 122 s | $0.2773 | n_children Ottoette 2 |
| 20260902_171512 | gen4b3_s1104 | 1 | high | ok | 1.000 | 34/34 | 744 / 524 / 40602 | 134 s | $0.3096 |  |
| 20260902_171512 | gen4b3_s1104 | 2 | high | model error | 0.412 | 14/34 | 744 / 607 / 38606 | 115 s | $0.2952 | n_children Viktor 3 |
| 20260902_171512 | gen4b3_s1106 | 0 | high | model error | 0.500 | 16/32 | 719 / 379 / 36986 | 116 s | $0.2813 | n_children Nadiaov 3 |
| 20260902_171512 | gen4b3_s1106 | 1 | high | model error | 0.750 | 24/32 | 719 / 497 / 42811 | 139 s | $0.3259 | n_founders 13 |
| 20260902_171512 | gen4b3_s1106 | 2 | high | model error | 0.625 | 20/32 | 719 / 480 / 55813 | 177 s | $0.4233 | n_children Nadiaov 3 |
| 20260902_171512 | gen4b3_s1112 | 0 | high | model error | 0.719 | 23/32 | 709 / 520 / 42627 | 124 s | $0.3247 | n_founders 15 |
| 20260902_171512 | gen4b3_s1112 | 1 | high | model error | 0.344 | 11/32 | 709 / 505 / 35473 | 116 s | $0.2709 | auncle Marcoel Nadiaov |
| 20260902_171512 | gen4b3_s1112 | 2 | high | model error | 0.844 | 27/32 | 709 / 378 / 34436 | 117 s | $0.2622 | auncle Marcoel Nadiaov |
| 20260902_171512 | gen4b3_s1114 | 0 | high | model error | 0.906 | 29/32 | 751 / 518 / 41984 | 138 s | $0.3199 | either Olgaus Anouksen Veraov |
| 20260902_171512 | gen4b3_s1114 | 1 | high | model error | 0.531 | 17/32 | 751 / 395 / 34871 | 112 s | $0.2656 | auncle Miraard Veraov |
| 20260902_171512 | gen4b3_s1114 | 2 | high | model error | 0.688 | 22/32 | 751 / 394 / 38117 | 124 s | $0.2900 | n_children Freya 1 |
| 20260902_171512 | gen4b3_s1138 | 0 | high | model error | 0.700 | 21/30 | 659 / 389 / 44626 | 137 s | $0.3386 | either Piotria Anouk Miraard |
| 20260902_171512 | gen4b3_s1138 | 1 | high | model error | 0.700 | 21/30 | 659 / 368 / 37480 | 125 s | $0.2848 | either Piotria Anouk Miraard |
| 20260902_171512 | gen4b3_s1138 | 2 | high | model error | 0.467 | 14/30 | 659 / 485 / 40805 | 130 s | $0.3107 | n_children Ingrid 2 |
| 20260902_171512 | gen4b3_s1142 | 0 | high | model error | 0.312 | 10/32 | 679 / 516 / 32808 | 103 s | $0.2509 | either Brunous Marco Iris |
| 20260902_171512 | gen4b3_s1142 | 1 | high | model error | 0.344 | 11/32 | 679 / 403 / 35609 | 125 s | $0.2711 | n_founders 16 |
| 20260902_171512 | gen4b3_s1142 | 2 | high | model error | 0.250 | 8/32 | 679 / 511 / 42786 | 142 s | $0.3257 | n_founders 16 |
| 20260902_171512 | gen4b3_s1144 | 0 | high | model error | 0.400 | 12/30 | 723 / 375 / 39542 | 131 s | $0.3005 | n_children Freyako 3 |
| 20260902_171512 | gen4b3_s1144 | 1 | high | model error | 0.400 | 12/30 | 723 / 356 / 47367 | 150 s | $0.3590 | n_children Otto 3 |
| 20260902_171512 | gen4b3_s1144 | 2 | high | model error | 0.467 | 14/30 | 723 / 491 / 38865 | 126 s | $0.2963 | n_children Otto 3 |
| 20260902_171512 | gen4b3_s1146 | 0 | high | model error | 0.500 | 15/30 | 812 / 367 / 39296 | 131 s | $0.2987 | n_founders 15 |
| 20260902_171512 | gen4b3_s1146 | 1 | high | model error | 0.533 | 16/30 | 812 / 478 / 47289 | 159 s | $0.3595 | n_children Emilina 2 |
| 20260902_171512 | gen4b3_s1146 | 2 | high | model error | 0.567 | 17/30 | 812 / 366 / 38772 | 132 s | $0.2948 | n_children Emilina 2 |
| 20260902_171512 | gen4b3_s1149 | 0 | high | model error | 0.433 | 13/30 | 680 / 474 / 42253 | 140 s | $0.3215 | n_children Petrasen 3 |
| 20260902_171512 | gen4b3_s1149 | 1 | high | model error | 0.700 | 21/30 | 680 / 468 / 43415 | 142 s | $0.3301 | grand Cyrusel Brunosen |
| 20260902_171512 | gen4b3_s1149 | 2 | high | model error | 0.267 | 8/30 | 680 / 471 / 47611 | 152 s | $0.3616 | either Viktorov Petrasen Marcoia |
| 20260902_171512 | gen4b3_s1165 | 0 | high | model error | 0.938 | 30/32 | 958 / 383 / 32883 | 112 s | $0.2509 | auncle Bruno Norasen |
| 20260902_171512 | gen4b3_s1165 | 1 | high | ok | 1.000 | 32/32 | 958 / 510 / 23158 | 78 s | $0.1789 |  |
| 20260902_171512 | gen4b3_s1165 | 2 | high | model error | 0.938 | 30/32 | 958 / 383 / 35841 | 127 s | $0.2731 | auncle Anoukko Darioel |
| 20260902_171512 | gen4b3_s1166 | 0 | high | model error | 0.676 | 23/34 | 965 / 530 / 45890 | 157 s | $0.3496 | n_children Leon 3 |
| 20260902_171512 | gen4b3_s1166 | 1 | high | model error | 0.559 | 19/34 | 965 / 578 / 36470 | 130 s | $0.2793 | n_children Noraard 3 |
| 20260902_171512 | gen4b3_s1166 | 2 | high | model error | 0.559 | 19/34 | 965 / 420 / 43615 | 137 s | $0.3317 | half Ivanette Karlsen |
| 20260902_171512 | gen4b3_s1169 | 0 | high | model error | 0.559 | 19/34 | 739 / 601 / 39529 | 123 s | $0.3021 | auncle Viktorko Ingridette |
| 20260902_171512 | gen4b3_s1169 | 1 | high | model error | 0.853 | 29/34 | 739 / 544 / 50622 | 163 s | $0.3849 | n_children Elsaov 4 |
| 20260902_171512 | gen4b3_s1169 | 2 | high | ok | 1.000 | 34/34 | 739 / 546 / 43199 | 127 s | $0.3292 |  |
| 20260902_171512 | gen4b3_s1206 | 0 | high | ok | 1.000 | 32/32 | 668 / 509 / 20323 | 68 s | $0.1572 |  |
| 20260902_171512 | gen4b3_s1206 | 1 | high | ok | 1.000 | 32/32 | 668 / 509 / 31220 | 106 s | $0.2390 |  |
| 20260902_171512 | gen4b3_s1206 | 2 | high | model error | 0.875 | 28/32 | 668 / 381 / 53148 | 160 s | $0.4025 | n_children Gretaia 4 |

## Reading notes

- **edge_accuracy** = correctly found parent-child edges / all edges in that instance's true tree (the denominator is per instance — 30–34 here — not a fixed 34). **identical** = exact match with the unique solution.
- **scored** = runs that produced a parsable tree, out of all runs. **identical** is always out of *all* runs: an unparsable answer did not solve the puzzle. The mean ± sd covers the scored runs only, so read it next to the delivery rate.
- Basis: aggregate rows average **runs**, not per-instance means. For a puzzle-weighted figure use the per-instance table in `comparison.md`.
- Verdicts: `ok` (identical) · `model error` (legal assignment, violates ≥1 clue) · `malformed answer` (illegal structure) · `BENCH BUG` (valid but ≠ reference → discard, benchmark bug).
- Reasoning tokens: Anthropic/OpenAI include them in output_tokens (shown as detail); Gemini bills them on top of output_tokens.
- Cost from the PRICING table in model_card.py: $1.5/M in, $7.5/M out.
