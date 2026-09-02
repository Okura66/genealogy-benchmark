# Model Card — gemini-3.1-pro-preview

- **Provider**: gemini
- **Data period**: 2026-07-27T10:16 → 2026-07-27T12:15 UTC
- **Served model version(s)**: gemini-3.1-pro-preview — providers can retune a model behind a stable name (model drift); check periods and served versions before pooling or comparing runs
- **Benchmark**: Genealogy — 21 instances: 29–33 people, 30–54 clues (0 direct, 9–33 non-local), 30–34 edges to find; uniqueness SAT-proven per instance
- **Condition**: pure model via API, no tools, single turn
- **Runs**: 65 (0 errored) — generated 2026-09-02 18:27 UTC

## Summary by effort

⚠️ **This table pools campaigns and instance sets.** An effort row mixes every campaign that used that effort level, including runs made on different instances (e.g. the `xl_reference` grid alongside the 20 shared puzzles) and under different reasoning configurations. Do not quote a number from here — quote the per-campaign table below. Campaigns pooled: baseline, study.

| effort | runs | scored | identical | edge_acc (mean ± sd) | min / max | out tokens (mean) | reasoning tokens (mean) | duration (mean) | total cost |
|---|---|---|---|---|---|---|---|---|---|
| high | 65 | 65/65 | 10/65 | 0.655 ± 0.196 | 0.344 / 1.000 | 388 | 28870 | 189 s | $22.919 |

## Summary by campaign

⚠️ Campaigns can differ in request configuration — check `thinking_param` in the run files before pooling.

| campaign (tag) | thinking param | runs | scored | identical | edge_acc (mean ± sd) | min / max | out tokens (mean) | reasoning tokens (mean) | duration (mean) | total cost |
|---|---|---|---|---|---|---|---|---|---|---|
| baseline | not recorded | 5 | 5/5 | 0/5 | 0.606 ± 0.142 | 0.441 / 0.765 | 386 | 30278 | 175 s | $1.848 |
| study | not recorded | 60 | 60/60 | 10/60 | 0.659 ± 0.200 | 0.344 / 1.000 | 388 | 28753 | 190 s | $21.071 |

## Summary by instance

| instance | runs | scored | identical | edge_acc (mean ± sd) | min / max | out tokens (mean) | reasoning tokens (mean) | duration (mean) | total cost |
|---|---|---|---|---|---|---|---|---|---|
| gen4b3_s1002 | 3 | 3/3 | 1/3 | 0.791 ± 0.220 | 0.562 / 1.000 | 354 | 26640 | 153 s | $0.976 |
| gen4b3_s1006 | 3 | 3/3 | 1/3 | 0.765 ± 0.212 | 0.588 / 1.000 | 421 | 27162 | 189 s | $0.998 |
| gen4b3_s1015 | 3 | 3/3 | 1/3 | 0.792 ± 0.183 | 0.656 / 1.000 | 380 | 25735 | 162 s | $0.944 |
| gen4b3_s1027 | 3 | 3/3 | 0/3 | 0.552 ± 0.065 | 0.500 / 0.625 | 360 | 31006 | 198 s | $1.133 |
| gen4b3_s1031 | 3 | 3/3 | 0/3 | 0.520 ± 0.045 | 0.471 / 0.559 | 378 | 28846 | 184 s | $1.056 |
| gen4b3_s1039 | 3 | 3/3 | 0/3 | 0.471 ± 0.059 | 0.412 / 0.529 | 383 | 28790 | 216 s | $1.055 |
| gen4b3_s1040 | 3 | 3/3 | 1/3 | 0.706 ± 0.328 | 0.353 / 1.000 | 419 | 25843 | 188 s | $0.950 |
| gen4b3_s1104 | 3 | 3/3 | 1/3 | 0.637 ± 0.314 | 0.441 / 1.000 | 367 | 27225 | 157 s | $0.998 |
| gen4b3_s1106 | 3 | 3/3 | 0/3 | 0.542 ± 0.048 | 0.500 / 0.594 | 357 | 30120 | 192 s | $1.101 |
| gen4b3_s1112 | 3 | 3/3 | 0/3 | 0.677 ± 0.172 | 0.500 / 0.844 | 413 | 32456 | 223 s | $1.188 |
| gen4b3_s1114 | 3 | 3/3 | 0/3 | 0.625 ± 0.136 | 0.531 / 0.781 | 392 | 31325 | 198 s | $1.146 |
| gen4b3_s1138 | 3 | 3/3 | 0/3 | 0.544 ± 0.020 | 0.533 / 0.567 | 379 | 30392 | 193 s | $1.112 |
| gen4b3_s1142 | 3 | 3/3 | 0/3 | 0.479 ± 0.160 | 0.344 / 0.656 | 377 | 28187 | 201 s | $1.032 |
| gen4b3_s1144 | 3 | 3/3 | 1/3 | 0.644 ± 0.310 | 0.433 / 1.000 | 378 | 29632 | 189 s | $1.085 |
| gen4b3_s1146 | 3 | 3/3 | 0/3 | 0.633 ± 0.173 | 0.433 / 0.733 | 399 | 31452 | 210 s | $1.152 |
| gen4b3_s1149 | 3 | 3/3 | 0/3 | 0.645 ± 0.039 | 0.600 / 0.667 | 448 | 29060 | 210 s | $1.066 |
| gen4b3_s1165 | 3 | 3/3 | 1/3 | 0.948 ± 0.048 | 0.906 / 1.000 | 340 | 30240 | 205 s | $1.107 |
| gen4b3_s1166 | 3 | 3/3 | 0/3 | 0.608 ± 0.217 | 0.441 / 0.853 | 365 | 28079 | 200 s | $1.030 |
| gen4b3_s1169 | 3 | 3/3 | 0/3 | 0.598 ± 0.122 | 0.500 / 0.735 | 454 | 29639 | 186 s | $1.088 |
| gen4b3_s1206 | 3 | 3/3 | 3/3 | 1.000 ± 0.000 | 1.000 / 1.000 | 400 | 23223 | 146 s | $0.854 |
| xl_reference | 5 | 5/5 | 0/5 | 0.606 ± 0.142 | 0.441 / 0.765 | 386 | 30278 | 175 s | $1.848 |

## Runs

| batch | instance | run | effort | verdict | edge_acc | correct | tokens in / out / reasoning | duration | cost | first violated clue |
|---|---|---|---|---|---|---|---|---|---|---|
| 20260727_101622 | xl_reference | 0 | high | model error | 0.735 | 25/34 | 787 / 382 / 39283 | 226 s | $0.4776 | either Petraina Irisina Darioel |
| 20260727_101622 | xl_reference | 1 | high | model error | 0.500 | 17/34 | 787 / 376 / 28445 | 164 s | $0.3474 | n_children Junoko 1 |
| 20260727_101622 | xl_reference | 2 | high | model error | 0.588 | 20/34 | 787 / 386 / 27953 | 160 s | $0.3416 | n_children Petraov 4 |
| 20260727_101622 | xl_reference | 3 | high | model error | 0.441 | 15/34 | 787 / 409 / 28765 | 167 s | $0.3517 | n_children Arloko 3 |
| 20260727_101622 | xl_reference | 4 | high | model error | 0.765 | 26/34 | 787 / 375 / 26946 | 156 s | $0.3294 | grand Irisina Halimasen |
| 20260727_113837 | gen4b3_s1002 | 0 | high | ok | 1.000 | 32/32 | 676 / 306 / 22882 | 132 s | $0.2796 |  |
| 20260727_113837 | gen4b3_s1002 | 1 | high | model error | 0.812 | 26/32 | 676 / 380 / 28208 | 160 s | $0.3444 | either Darious Nadiaard Brunosen |
| 20260727_113837 | gen4b3_s1002 | 2 | high | model error | 0.562 | 18/32 | 676 / 377 / 28831 | 167 s | $0.3518 | grand Irisia Antonus |
| 20260727_113837 | gen4b3_s1006 | 0 | high | model error | 0.706 | 24/34 | 860 / 374 / 30076 | 222 s | $0.3671 | auncle Emilina Ingridsen |
| 20260727_113837 | gen4b3_s1006 | 1 | high | ok | 1.000 | 34/34 | 860 / 511 / 22461 | 128 s | $0.2774 |  |
| 20260727_113837 | gen4b3_s1006 | 2 | high | model error | 0.588 | 20/34 | 860 / 377 / 28950 | 218 s | $0.3536 | n_children Piotrette 3 |
| 20260727_113837 | gen4b3_s1015 | 0 | high | model error | 0.719 | 23/32 | 714 / 378 / 29026 | 211 s | $0.3543 | n_children Tomasard 3 |
| 20260727_113837 | gen4b3_s1015 | 1 | high | model error | 0.656 | 21/32 | 714 / 387 / 25131 | 145 s | $0.3076 | n_children Verasen 1 |
| 20260727_113837 | gen4b3_s1015 | 2 | high | ok | 1.000 | 32/32 | 714 / 376 / 23048 | 130 s | $0.2825 |  |
| 20260727_113837 | gen4b3_s1027 | 0 | high | model error | 0.500 | 16/32 | 661 / 363 / 31068 | 174 s | $0.3785 | n_children Anouksen 3 |
| 20260727_113837 | gen4b3_s1027 | 1 | high | model error | 0.625 | 20/32 | 661 / 357 / 29139 | 167 s | $0.3553 | n_children Ottosen 2 |
| 20260727_113837 | gen4b3_s1027 | 2 | high | model error | 0.531 | 17/32 | 661 / 359 / 32812 | 254 s | $0.3994 | n_children Marcoko 3 |
| 20260727_113837 | gen4b3_s1031 | 0 | high | model error | 0.529 | 18/34 | 722 / 373 / 29607 | 172 s | $0.3612 | grand Ivanus Nilsette |
| 20260727_113837 | gen4b3_s1031 | 1 | high | model error | 0.559 | 19/34 | 722 / 381 / 30677 | 231 s | $0.3741 | n_founders 13 |
| 20260727_113837 | gen4b3_s1031 | 2 | high | model error | 0.471 | 16/34 | 722 / 379 / 26254 | 149 s | $0.3210 | n_founders 13 |
| 20260727_113837 | gen4b3_s1039 | 0 | high | model error | 0.412 | 14/34 | 764 / 383 / 30111 | 217 s | $0.3675 | n_children Petrako 3 |
| 20260727_113837 | gen4b3_s1039 | 1 | high | model error | 0.471 | 16/34 | 764 / 383 / 27990 | 220 s | $0.3420 | n_children Leonov 3 |
| 20260727_113837 | gen4b3_s1039 | 2 | high | model error | 0.529 | 18/34 | 764 / 384 / 28269 | 211 s | $0.3454 | n_children Lenaia 3 |
| 20260727_113837 | gen4b3_s1040 | 0 | high | model error | 0.765 | 26/34 | 746 / 535 / 29709 | 234 s | $0.3644 | n_children Gretael 3 |
| 20260727_113837 | gen4b3_s1040 | 1 | high | model error | 0.353 | 12/34 | 746 / 323 / 17037 | 97 s | $0.2098 | auncle Ottoel Nora |
| 20260727_113837 | gen4b3_s1040 | 2 | high | ok | 1.000 | 34/34 | 746 / 398 / 30782 | 234 s | $0.3757 |  |
| 20260727_113837 | gen4b3_s1104 | 0 | high | malformed answer | 0.471 | 16/34 | 744 / 268 / 26332 | 152 s | $0.3207 |  |
| 20260727_113837 | gen4b3_s1104 | 1 | high | model error | 0.441 | 15/34 | 744 / 314 / 28333 | 163 s | $0.3453 | n_children Ottoette 2 |
| 20260727_113837 | gen4b3_s1104 | 2 | high | ok | 1.000 | 34/34 | 744 / 519 / 27010 | 156 s | $0.3318 |  |
| 20260727_113837 | gen4b3_s1106 | 0 | high | model error | 0.594 | 19/32 | 719 / 358 / 30925 | 242 s | $0.3768 | n_children Nadiael 3 |
| 20260727_113837 | gen4b3_s1106 | 1 | high | model error | 0.500 | 16/32 | 719 / 357 / 30958 | 172 s | $0.3772 | n_children Nadiaov 3 |
| 20260727_113837 | gen4b3_s1106 | 2 | high | model error | 0.531 | 17/32 | 719 / 357 / 28476 | 162 s | $0.3474 | auncle Bruno Sofia |
| 20260727_113837 | gen4b3_s1112 | 0 | high | model error | 0.688 | 22/32 | 709 / 316 / 32223 | 248 s | $0.3919 | n_founders 15 |
| 20260727_113837 | gen4b3_s1112 | 1 | high | model error | 0.500 | 16/32 | 709 / 537 / 31155 | 231 s | $0.3817 | n_children Delphinesen 3 |
| 20260727_113837 | gen4b3_s1112 | 2 | high | model error | 0.844 | 27/32 | 709 / 386 / 33991 | 190 s | $0.4139 | n_founders 15 |
| 20260727_113837 | gen4b3_s1114 | 0 | high | model error | 0.531 | 17/32 | 751 / 392 / 31157 | 182 s | $0.3801 | auncle Miraard Veraov |
| 20260727_113837 | gen4b3_s1114 | 1 | high | model error | 0.562 | 18/32 | 751 / 394 / 32941 | 244 s | $0.4015 | auncle Miraard Veraov |
| 20260727_113837 | gen4b3_s1114 | 2 | high | model error | 0.781 | 25/32 | 751 / 390 / 29877 | 168 s | $0.3647 | auncle Miraard Veraov |
| 20260727_113837 | gen4b3_s1138 | 0 | high | model error | 0.567 | 17/30 | 659 / 384 / 30034 | 230 s | $0.3663 | n_children Ingrid 2 |
| 20260727_113837 | gen4b3_s1138 | 1 | high | model error | 0.533 | 16/30 | 659 / 377 / 28531 | 163 s | $0.3482 | n_founders 16 |
| 20260727_113837 | gen4b3_s1138 | 2 | high | model error | 0.533 | 16/30 | 659 / 375 / 32612 | 186 s | $0.3972 | n_children Gretael 3 |
| 20260727_113837 | gen4b3_s1142 | 0 | high | model error | 0.438 | 14/32 | 679 / 376 / 24909 | 195 s | $0.3048 | n_children Freyael 1 |
| 20260727_113837 | gen4b3_s1142 | 1 | high | model error | 0.656 | 21/32 | 679 / 376 / 31692 | 246 s | $0.3862 | n_children Viktorel 1 |
| 20260727_113837 | gen4b3_s1142 | 2 | high | model error | 0.344 | 11/32 | 679 / 380 / 27959 | 163 s | $0.3414 | grand Iris Miraina |
| 20260727_113837 | gen4b3_s1144 | 0 | high | model error | 0.500 | 15/30 | 723 / 366 / 36527 | 206 s | $0.4442 | n_children Halima 1 |
| 20260727_113837 | gen4b3_s1144 | 1 | high | model error | 0.433 | 13/30 | 723 / 297 / 32962 | 252 s | $0.4006 | n_children Ingridus 1 |
| 20260727_113837 | gen4b3_s1144 | 2 | high | ok | 1.000 | 30/30 | 723 / 472 / 19406 | 110 s | $0.2400 |  |
| 20260727_113837 | gen4b3_s1146 | 0 | high | model error | 0.733 | 22/30 | 812 / 364 / 34578 | 191 s | $0.4209 | n_founders 15 |
| 20260727_113837 | gen4b3_s1146 | 1 | high | model error | 0.433 | 13/30 | 812 / 477 / 29764 | 169 s | $0.3645 | sametwo Leonko Veraus |
| 20260727_113837 | gen4b3_s1146 | 2 | high | model error | 0.733 | 22/30 | 812 / 357 / 30014 | 271 s | $0.3661 | auncle Gretako Coraard |
| 20260727_113837 | gen4b3_s1149 | 0 | high | model error | 0.667 | 20/30 | 680 / 470 / 32653 | 257 s | $0.3988 | n_children Petrasen 3 |
| 20260727_113837 | gen4b3_s1149 | 1 | high | model error | 0.667 | 20/30 | 680 / 522 / 26694 | 217 s | $0.3280 | n_children Coraard 2 |
| 20260727_113837 | gen4b3_s1149 | 2 | high | model error | 0.600 | 18/30 | 680 / 351 / 27832 | 156 s | $0.3396 | n_children Cyrusel 3 |
| 20260727_113837 | gen4b3_s1165 | 0 | high | model error | 0.938 | 30/32 | 958 / 311 / 36348 | 197 s | $0.4418 | grand Lenasen Anoukel |
| 20260727_113837 | gen4b3_s1165 | 1 | high | ok | 1.000 | 32/32 | 958 / 383 / 24748 | 192 s | $0.3035 |  |
| 20260727_113837 | gen4b3_s1165 | 2 | high | model error | 0.906 | 29/32 | 958 / 326 / 29624 | 227 s | $0.3613 | n_children Ottous 1 |
| 20260727_113837 | gen4b3_s1166 | 0 | high | model error | 0.529 | 18/34 | 965 / 322 / 25317 | 205 s | $0.3096 | n_children Leon 3 |
| 20260727_113837 | gen4b3_s1166 | 1 | high | model error | 0.441 | 15/34 | 965 / 379 / 28507 | 162 s | $0.3486 | grand Petra Veraus |
| 20260727_113837 | gen4b3_s1166 | 2 | high | model error | 0.853 | 29/34 | 965 / 395 / 30412 | 234 s | $0.3716 | n_children Leonia 2 |
| 20260727_113837 | gen4b3_s1169 | 0 | high | model error | 0.500 | 17/34 | 739 / 408 / 29667 | 223 s | $0.3624 | sametwo Cyrusia Rafaelel |
| 20260727_113837 | gen4b3_s1169 | 1 | high | model error | 0.559 | 19/34 | 739 / 545 / 32487 | 183 s | $0.3979 | sametwo Cyrusia Rafaelel |
| 20260727_113837 | gen4b3_s1169 | 2 | high | model error | 0.735 | 25/34 | 739 / 410 / 26764 | 152 s | $0.3276 | sametwo Cyrusia Rafaelel |
| 20260727_113837 | gen4b3_s1206 | 0 | high | ok | 1.000 | 32/32 | 668 / 509 / 22404 | 126 s | $0.2763 |  |
| 20260727_113837 | gen4b3_s1206 | 1 | high | ok | 1.000 | 32/32 | 668 / 311 / 22960 | 175 s | $0.2806 |  |
| 20260727_113837 | gen4b3_s1206 | 2 | high | ok | 1.000 | 32/32 | 668 / 381 / 24306 | 136 s | $0.2976 |  |

## Reading notes

- **edge_accuracy** = correctly found parent-child edges / all edges in that instance's true tree (the denominator is per instance — 30–34 here — not a fixed 34). **identical** = exact match with the unique solution.
- **scored** = runs that produced a parsable tree, out of all runs. **identical** is always out of *all* runs: an unparsable answer did not solve the puzzle. The mean ± sd covers the scored runs only, so read it next to the delivery rate.
- Basis: aggregate rows average **runs**, not per-instance means. For a puzzle-weighted figure use the per-instance table in `comparison.md`.
- Verdicts: `ok` (identical) · `model error` (legal assignment, violates ≥1 clue) · `malformed answer` (illegal structure) · `BENCH BUG` (valid but ≠ reference → discard, benchmark bug).
- Reasoning tokens: Anthropic/OpenAI include them in output_tokens (shown as detail); Gemini bills them on top of output_tokens.
- Cost from the PRICING table in model_card.py: $2.0/M in, $12.0/M out.
