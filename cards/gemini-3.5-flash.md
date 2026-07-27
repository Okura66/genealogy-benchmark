# Model Card — gemini-3.5-flash

- **Provider**: gemini
- **Data period**: 2026-07-27T10:11 → 2026-07-27T12:50 UTC
- **Served model version(s)**: gemini-3.5-flash — providers can retune a model behind a stable name (model drift); check periods and served versions before pooling or comparing runs
- **Benchmark**: Genealogy — 21 instances: 29–33 people, 30–54 clues (0 direct, 9–33 non-local), 30–34 edges to find; uniqueness SAT-proven per instance
- **Condition**: pure model via API, no tools, single turn
- **Runs**: 65 (0 errored) — generated 2026-07-27 19:29 UTC

## Summary by effort

⚠️ **This table pools campaigns and instance sets.** An effort row mixes every campaign that used that effort level, including runs made on different instances (e.g. the `xl_reference` grid alongside the 20 shared puzzles) and under different reasoning configurations. Do not quote a number from here — quote the per-campaign table below. Campaigns pooled: baseline, study.

| effort | runs | scored | identical | edge_acc (mean ± sd) | min / max | out tokens (mean) | reasoning tokens (mean) | duration (mean) | total cost |
|---|---|---|---|---|---|---|---|---|---|
| high | 65 | 65/65 | 2/65 | 0.513 ± 0.170 | 0.094 / 1.000 | 413 | 46785 | 169 s | $27.684 |

## Summary by campaign

⚠️ Campaigns can differ in request configuration — check `thinking_param` in the run files before pooling.

| campaign (tag) | thinking param | runs | scored | identical | edge_acc (mean ± sd) | min / max | out tokens (mean) | reasoning tokens (mean) | duration (mean) | total cost |
|---|---|---|---|---|---|---|---|---|---|---|
| baseline | not recorded | 5 | 5/5 | 0/5 | 0.335 ± 0.079 | 0.206 / 0.412 | 375 | 53098 | 180 s | $2.412 |
| study | not recorded | 60 | 60/60 | 2/60 | 0.528 ± 0.167 | 0.094 / 1.000 | 416 | 46259 | 168 s | $25.272 |

## Summary by instance

| instance | runs | scored | identical | edge_acc (mean ± sd) | min / max | out tokens (mean) | reasoning tokens (mean) | duration (mean) | total cost |
|---|---|---|---|---|---|---|---|---|---|
| gen4b3_s1002 | 3 | 3/3 | 0/3 | 0.490 ± 0.065 | 0.438 / 0.562 | 424 | 46692 | 164 s | $1.275 |
| gen4b3_s1006 | 3 | 3/3 | 0/3 | 0.402 ± 0.201 | 0.176 / 0.559 | 489 | 51916 | 186 s | $1.419 |
| gen4b3_s1015 | 3 | 3/3 | 0/3 | 0.583 ± 0.048 | 0.531 / 0.625 | 425 | 49523 | 173 s | $1.352 |
| gen4b3_s1027 | 3 | 3/3 | 0/3 | 0.365 ± 0.242 | 0.094 / 0.562 | 417 | 45614 | 163 s | $1.246 |
| gen4b3_s1031 | 3 | 3/3 | 0/3 | 0.628 ± 0.074 | 0.559 / 0.706 | 430 | 46684 | 168 s | $1.275 |
| gen4b3_s1039 | 3 | 3/3 | 0/3 | 0.490 ± 0.112 | 0.412 / 0.618 | 424 | 45907 | 160 s | $1.254 |
| gen4b3_s1040 | 3 | 3/3 | 1/3 | 0.794 ± 0.184 | 0.647 / 1.000 | 500 | 35406 | 128 s | $0.973 |
| gen4b3_s1104 | 3 | 3/3 | 1/3 | 0.814 ± 0.177 | 0.647 / 1.000 | 546 | 35192 | 130 s | $0.968 |
| gen4b3_s1106 | 3 | 3/3 | 0/3 | 0.542 ± 0.065 | 0.469 / 0.594 | 340 | 50626 | 179 s | $1.379 |
| gen4b3_s1112 | 3 | 3/3 | 0/3 | 0.479 ± 0.126 | 0.344 / 0.594 | 430 | 46870 | 206 s | $1.280 |
| gen4b3_s1114 | 3 | 3/3 | 0/3 | 0.511 ± 0.072 | 0.469 / 0.594 | 392 | 34299 | 122 s | $0.940 |
| gen4b3_s1138 | 3 | 3/3 | 0/3 | 0.500 ± 0.115 | 0.433 / 0.633 | 412 | 58073 | 204 s | $1.582 |
| gen4b3_s1142 | 3 | 3/3 | 0/3 | 0.427 ± 0.126 | 0.312 / 0.562 | 408 | 46760 | 167 s | $1.277 |
| gen4b3_s1144 | 3 | 3/3 | 0/3 | 0.533 ± 0.034 | 0.500 / 0.567 | 367 | 46188 | 167 s | $1.260 |
| gen4b3_s1146 | 3 | 3/3 | 0/3 | 0.455 ± 0.107 | 0.333 / 0.533 | 352 | 44853 | 163 s | $1.224 |
| gen4b3_s1149 | 3 | 3/3 | 0/3 | 0.356 ± 0.150 | 0.200 / 0.500 | 367 | 42711 | 155 s | $1.166 |
| gen4b3_s1165 | 3 | 3/3 | 0/3 | 0.594 ± 0.250 | 0.344 / 0.844 | 427 | 57575 | 205 s | $1.570 |
| gen4b3_s1166 | 3 | 3/3 | 0/3 | 0.588 ± 0.135 | 0.441 / 0.706 | 396 | 48471 | 176 s | $1.324 |
| gen4b3_s1169 | 3 | 3/3 | 0/3 | 0.402 ± 0.132 | 0.265 / 0.529 | 390 | 49672 | 181 s | $1.355 |
| gen4b3_s1206 | 3 | 3/3 | 0/3 | 0.604 ± 0.110 | 0.500 / 0.719 | 379 | 42146 | 154 s | $1.151 |
| xl_reference | 5 | 5/5 | 0/5 | 0.335 ± 0.079 | 0.206 / 0.412 | 375 | 53098 | 180 s | $2.412 |

## Runs

| batch | instance | run | effort | verdict | edge_acc | correct | tokens in / out / reasoning | duration | cost | first violated clue |
|---|---|---|---|---|---|---|---|---|---|---|
| 20260727_101133 | xl_reference | 0 | high | model error | 0.206 | 7/34 | 787 / 314 / 51818 | 171 s | $0.4704 | either Arlous Junoina Brunous |
| 20260727_101133 | xl_reference | 1 | high | model error | 0.353 | 12/34 | 787 / 393 / 49033 | 164 s | $0.4460 | either Petraina Irisina Darioel |
| 20260727_101133 | xl_reference | 2 | high | model error | 0.382 | 13/34 | 787 / 380 / 58030 | 216 s | $0.5269 | grand Nilsina Arlous |
| 20260727_101133 | xl_reference | 3 | high | model error | 0.324 | 11/34 | 787 / 388 / 58183 | 189 s | $0.5283 | n_children Arloko 3 |
| 20260727_101133 | xl_reference | 4 | high | model error | 0.412 | 14/34 | 787 / 399 / 48424 | 158 s | $0.4406 | n_founders 14 |
| 20260727_121752 | gen4b3_s1002 | 0 | high | model error | 0.438 | 14/32 | 676 / 377 / 52717 | 186 s | $0.4789 | n_children Nadiaard 2 |
| 20260727_121752 | gen4b3_s1002 | 1 | high | model error | 0.469 | 15/32 | 676 / 388 / 45888 | 161 s | $0.4175 | n_founders 16 |
| 20260727_121752 | gen4b3_s1002 | 2 | high | model error | 0.562 | 18/32 | 676 / 508 / 41471 | 144 s | $0.3788 | n_children Norako 3 |
| 20260727_121752 | gen4b3_s1006 | 0 | high | model error | 0.176 | 6/34 | 860 / 393 / 53836 | 189 s | $0.4894 | n_children Olgaette 3 |
| 20260727_121752 | gen4b3_s1006 | 1 | high | model error | 0.559 | 19/34 | 860 / 521 / 47029 | 171 s | $0.4292 | n_founders 13 |
| 20260727_121752 | gen4b3_s1006 | 2 | high | model error | 0.471 | 16/34 | 860 / 552 / 54883 | 198 s | $0.5002 | n_founders 13 |
| 20260727_121752 | gen4b3_s1015 | 0 | high | model error | 0.531 | 17/32 | 714 / 376 / 59130 | 204 s | $0.5366 | auncle Olgako Delphineia |
| 20260727_121752 | gen4b3_s1015 | 1 | high | model error | 0.594 | 19/32 | 714 / 524 / 42839 | 156 s | $0.3913 | n_children Biancaia 3 |
| 20260727_121752 | gen4b3_s1015 | 2 | high | model error | 0.625 | 20/32 | 714 / 376 / 46601 | 158 s | $0.4239 | n_children Tomasard 3 |
| 20260727_121752 | gen4b3_s1027 | 0 | high | model error | 0.094 | 3/32 | 661 / 352 / 42060 | 150 s | $0.3827 | either Petrasen Coraina Noraov |
| 20260727_121752 | gen4b3_s1027 | 1 | high | model error | 0.562 | 18/32 | 661 / 363 / 51960 | 184 s | $0.4719 | n_founders 13 |
| 20260727_121752 | gen4b3_s1027 | 2 | high | model error | 0.438 | 14/32 | 661 / 536 / 42823 | 154 s | $0.3912 | n_founders 13 |
| 20260727_121752 | gen4b3_s1031 | 0 | high | model error | 0.706 | 24/34 | 722 / 400 / 44209 | 160 s | $0.4026 | n_founders 13 |
| 20260727_121752 | gen4b3_s1031 | 1 | high | model error | 0.618 | 21/34 | 722 / 384 / 39979 | 143 s | $0.3644 | n_founders 13 |
| 20260727_121752 | gen4b3_s1031 | 2 | high | model error | 0.559 | 19/34 | 722 / 507 / 55865 | 201 s | $0.5084 | grand Biancaus Ottoette |
| 20260727_121752 | gen4b3_s1039 | 0 | high | model error | 0.412 | 14/34 | 764 / 377 / 43051 | 150 s | $0.3920 | n_children Cyrusia 2 |
| 20260727_121752 | gen4b3_s1039 | 1 | high | model error | 0.618 | 21/34 | 764 / 385 / 47575 | 165 s | $0.4328 | n_children Petrako 3 |
| 20260727_121752 | gen4b3_s1039 | 2 | high | model error | 0.441 | 15/34 | 764 / 511 / 47095 | 165 s | $0.4296 | n_children Petraov 4 |
| 20260727_121752 | gen4b3_s1040 | 0 | high | model error | 0.647 | 22/34 | 746 / 397 / 34765 | 124 s | $0.3176 | auncle Ottoel Nora |
| 20260727_121752 | gen4b3_s1040 | 1 | high | model error | 0.735 | 25/34 | 746 / 568 / 49117 | 177 s | $0.4483 | n_founders 16 |
| 20260727_121752 | gen4b3_s1040 | 2 | high | ok | 1.000 | 34/34 | 746 / 534 / 22337 | 85 s | $0.2070 |  |
| 20260727_121752 | gen4b3_s1104 | 0 | high | ok | 1.000 | 34/34 | 744 / 524 / 20695 | 78 s | $0.1921 |  |
| 20260727_121752 | gen4b3_s1104 | 1 | high | model error | 0.794 | 27/34 | 744 / 542 / 44478 | 163 s | $0.4063 | n_children Petraia 3 |
| 20260727_121752 | gen4b3_s1104 | 2 | high | model error | 0.647 | 22/34 | 744 / 573 / 40404 | 151 s | $0.3699 | n_founders 16 |
| 20260727_121752 | gen4b3_s1106 | 0 | high | model error | 0.469 | 15/32 | 719 / 360 / 61436 | 222 s | $0.5572 | n_founders 13 |
| 20260727_121752 | gen4b3_s1106 | 1 | high | model error | 0.594 | 19/32 | 719 / 298 / 49480 | 168 s | $0.4491 | n_founders 13 |
| 20260727_121752 | gen4b3_s1106 | 2 | high | model error | 0.562 | 18/32 | 719 / 362 / 40962 | 147 s | $0.3730 | n_founders 13 |
| 20260727_121752 | gen4b3_s1112 | 0 | high | model error | 0.594 | 19/32 | 709 / 386 / 40156 | 146 s | $0.3659 | n_children Arloina 2 |
| 20260727_121752 | gen4b3_s1112 | 1 | high | model error | 0.500 | 16/32 | 709 / 523 / 45531 | 163 s | $0.4155 | n_founders 15 |
| 20260727_121752 | gen4b3_s1112 | 2 | high | model error | 0.344 | 11/32 | 709 / 381 / 54924 | 311 s | $0.4988 | n_children Corasen 2 |
| 20260727_121752 | gen4b3_s1114 | 0 | high | model error | 0.469 | 15/32 | 751 / 392 / 53021 | 184 s | $0.4818 | auncle Miraard Veraov |
| 20260727_121752 | gen4b3_s1114 | 1 | high | model error | 0.469 | 15/32 | 751 / 392 / 24434 | 88 s | $0.2246 | auncle Miraard Veraov |
| 20260727_121752 | gen4b3_s1114 | 2 | high | model error | 0.594 | 19/32 | 751 / 393 / 25443 | 94 s | $0.2337 | auncle Miraard Veraov |
| 20260727_121752 | gen4b3_s1138 | 0 | high | model error | 0.433 | 13/30 | 659 / 354 / 61437 | 214 s | $0.5571 | grand Miraard Darioina |
| 20260727_121752 | gen4b3_s1138 | 1 | high | model error | 0.633 | 19/30 | 659 / 507 / 61436 | 213 s | $0.5585 | either Piotria Anouk Miraard |
| 20260727_121752 | gen4b3_s1138 | 2 | high | model error | 0.433 | 13/30 | 659 / 374 / 51347 | 186 s | $0.4665 | either Lena Ingridus Karlard |
| 20260727_121752 | gen4b3_s1142 | 0 | high | model error | 0.406 | 13/32 | 679 / 389 / 47939 | 174 s | $0.4360 | grand Antonard Lena |
| 20260727_121752 | gen4b3_s1142 | 1 | high | model error | 0.312 | 10/32 | 679 / 517 / 46861 | 169 s | $0.4274 | grand Iris Miraina |
| 20260727_121752 | gen4b3_s1142 | 2 | high | model error | 0.562 | 18/32 | 679 / 317 / 45480 | 158 s | $0.4132 | grand Iris Miraina |
| 20260727_121752 | gen4b3_s1144 | 0 | high | model error | 0.567 | 17/30 | 723 / 372 / 53259 | 189 s | $0.4838 | n_children Halima 1 |
| 20260727_121752 | gen4b3_s1144 | 1 | high | model error | 0.500 | 15/30 | 723 / 361 / 43078 | 157 s | $0.3920 | n_founders 15 |
| 20260727_121752 | gen4b3_s1144 | 2 | high | model error | 0.533 | 16/30 | 723 / 368 / 42227 | 155 s | $0.3844 | n_children Halima 1 |
| 20260727_121752 | gen4b3_s1146 | 0 | high | model error | 0.533 | 16/30 | 812 / 357 / 38526 | 141 s | $0.3512 | sametwo Leonko Veraus |
| 20260727_121752 | gen4b3_s1146 | 1 | high | model error | 0.500 | 15/30 | 812 / 387 / 51385 | 186 s | $0.4672 | n_children Emilina 2 |
| 20260727_121752 | gen4b3_s1146 | 2 | high | model error | 0.333 | 10/30 | 812 / 313 / 44647 | 163 s | $0.4059 | n_children Piotrette 1 |
| 20260727_121752 | gen4b3_s1149 | 0 | high | model error | 0.367 | 11/30 | 680 / 369 / 44035 | 160 s | $0.4007 | n_founders 14 |
| 20260727_121752 | gen4b3_s1149 | 1 | high | model error | 0.200 | 6/30 | 680 / 361 / 41134 | 150 s | $0.3745 | sametwo Junoko Leonko |
| 20260727_121752 | gen4b3_s1149 | 2 | high | model error | 0.500 | 15/30 | 680 / 370 / 42964 | 154 s | $0.3910 | n_founders 14 |
| 20260727_121752 | gen4b3_s1165 | 0 | high | model error | 0.594 | 19/32 | 958 / 397 / 54112 | 186 s | $0.4920 | n_founders 16 |
| 20260727_121752 | gen4b3_s1165 | 1 | high | model error | 0.344 | 11/32 | 958 / 372 / 58200 | 210 s | $0.5286 | n_children Rafaelsen 3 |
| 20260727_121752 | gen4b3_s1165 | 2 | high | model error | 0.844 | 27/32 | 958 / 511 / 60412 | 218 s | $0.5497 | auncle Anoukko Darioel |
| 20260727_121752 | gen4b3_s1166 | 0 | high | model error | 0.618 | 21/34 | 965 / 386 / 55151 | 189 s | $0.5013 | n_children Leonia 2 |
| 20260727_121752 | gen4b3_s1166 | 1 | high | model error | 0.706 | 24/34 | 965 / 400 / 45897 | 169 s | $0.4181 | n_children Leon 3 |
| 20260727_121752 | gen4b3_s1166 | 2 | high | model error | 0.441 | 15/34 | 965 / 401 / 44366 | 169 s | $0.4044 | grand Petra Brunoko |
| 20260727_121752 | gen4b3_s1169 | 0 | high | model error | 0.529 | 18/34 | 739 / 427 / 52761 | 193 s | $0.4798 | n_founders 16 |
| 20260727_121752 | gen4b3_s1169 | 1 | high | model error | 0.412 | 14/34 | 739 / 405 / 46183 | 169 s | $0.4204 | n_children Elsaov 4 |
| 20260727_121752 | gen4b3_s1169 | 2 | high | model error | 0.265 | 9/34 | 739 / 337 / 50071 | 181 s | $0.4548 | n_children Ingridard 3 |
| 20260727_121752 | gen4b3_s1206 | 0 | high | model error | 0.500 | 16/32 | 668 / 387 / 44094 | 159 s | $0.4013 | sib Freyasen Gretaia |
| 20260727_121752 | gen4b3_s1206 | 1 | high | model error | 0.594 | 19/32 | 668 / 371 / 46591 | 172 s | $0.4237 | n_children Svenko 2 |
| 20260727_121752 | gen4b3_s1206 | 2 | high | model error | 0.719 | 23/32 | 668 / 378 / 35753 | 130 s | $0.3262 | n_children Svenko 2 |

## Reading notes

- **edge_accuracy** = correctly found parent-child edges / all edges in that instance's true tree (the denominator is per instance — 30–34 here — not a fixed 34). **identical** = exact match with the unique solution.
- **scored** = runs that produced a parsable tree, out of all runs. **identical** is always out of *all* runs: an unparsable answer did not solve the puzzle. The mean ± sd covers the scored runs only, so read it next to the delivery rate.
- Basis: aggregate rows average **runs**, not per-instance means. For a puzzle-weighted figure use the per-instance table in `comparison.md`.
- Verdicts: `ok` (identical) · `model error` (legal assignment, violates ≥1 clue) · `malformed answer` (illegal structure) · `BENCH BUG` (valid but ≠ reference → discard, benchmark bug).
- Reasoning tokens: Anthropic/OpenAI include them in output_tokens (shown as detail); Gemini bills them on top of output_tokens.
- Cost from the PRICING table in model_card.py: $1.5/M in, $9.0/M out.
