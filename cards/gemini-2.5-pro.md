# Model Card — gemini-2.5-pro

- **Provider**: gemini
- **Data period**: 2026-07-27T14:41 → 2026-07-27T15:25 UTC
- **Served model version(s)**: gemini-2.5-pro — providers can retune a model behind a stable name (model drift); check periods and served versions before pooling or comparing runs
- **Benchmark**: Genealogy — 20 instances: 29–33 people, 30–54 clues (0 direct, 9–33 non-local), 30–34 edges to find; uniqueness SAT-proven per instance
- **Condition**: pure model via API, no tools, single turn
- **Runs**: 60 (0 errored) — generated 2026-09-02 18:56 UTC

## Summary by effort

⚠️ **This table pools campaigns and instance sets.** An effort row mixes every campaign that used that effort level, including runs made on different instances (e.g. the `xl_reference` grid alongside the 20 shared puzzles) and under different reasoning configurations. Do not quote a number from here — quote the per-campaign table below. Campaigns pooled: gen25.

| effort | runs | scored | identical | edge_acc (mean ± sd) | min / max | out tokens (mean) | reasoning tokens (mean) | duration (mean) | total cost |
|---|---|---|---|---|---|---|---|---|---|
| max | 60 | 59/60 | 0/60 | 0.444 ± 0.130 | 0.206 / 0.735 | 670 | 30586 | 232 s | $18.809 |

## Summary by instance

| instance | runs | scored | identical | edge_acc (mean ± sd) | min / max | out tokens (mean) | reasoning tokens (mean) | duration (mean) | total cost |
|---|---|---|---|---|---|---|---|---|---|
| gen4b3_s1002 | 3 | 3/3 | 0/3 | 0.427 ± 0.079 | 0.344 / 0.500 | 1105 | 29719 | 232 s | $0.927 |
| gen4b3_s1006 | 3 | 2/3 | 0/3 | 0.514 ± 0.187 | 0.382 / 0.647 | 874 | 30795 | 236 s | $0.953 |
| gen4b3_s1015 | 3 | 3/3 | 0/3 | 0.406 ± 0.054 | 0.375 / 0.469 | 580 | 30019 | 223 s | $0.921 |
| gen4b3_s1027 | 3 | 3/3 | 0/3 | 0.333 ± 0.018 | 0.312 / 0.344 | 469 | 30226 | 225 s | $0.923 |
| gen4b3_s1031 | 3 | 3/3 | 0/3 | 0.471 ± 0.106 | 0.353 / 0.559 | 537 | 28032 | 229 s | $0.860 |
| gen4b3_s1039 | 3 | 3/3 | 0/3 | 0.294 ± 0.128 | 0.206 / 0.441 | 586 | 28714 | 214 s | $0.882 |
| gen4b3_s1040 | 3 | 3/3 | 0/3 | 0.480 ± 0.111 | 0.353 / 0.559 | 570 | 30599 | 224 s | $0.938 |
| gen4b3_s1104 | 3 | 3/3 | 0/3 | 0.461 ± 0.017 | 0.441 / 0.471 | 569 | 31568 | 227 s | $0.967 |
| gen4b3_s1106 | 3 | 3/3 | 0/3 | 0.458 ± 0.109 | 0.344 / 0.562 | 672 | 29569 | 230 s | $0.910 |
| gen4b3_s1112 | 3 | 3/3 | 0/3 | 0.396 ± 0.160 | 0.219 / 0.531 | 773 | 32265 | 241 s | $0.994 |
| gen4b3_s1114 | 3 | 3/3 | 0/3 | 0.531 ± 0.205 | 0.312 / 0.719 | 542 | 30822 | 246 s | $0.944 |
| gen4b3_s1138 | 3 | 3/3 | 0/3 | 0.456 ± 0.117 | 0.333 / 0.567 | 631 | 29145 | 223 s | $0.896 |
| gen4b3_s1142 | 3 | 3/3 | 0/3 | 0.333 ± 0.036 | 0.312 / 0.375 | 527 | 30438 | 232 s | $0.931 |
| gen4b3_s1144 | 3 | 3/3 | 0/3 | 0.422 ± 0.102 | 0.333 / 0.533 | 845 | 31662 | 248 s | $0.978 |
| gen4b3_s1146 | 3 | 3/3 | 0/3 | 0.400 ± 0.088 | 0.333 / 0.500 | 478 | 33991 | 250 s | $1.037 |
| gen4b3_s1149 | 3 | 3/3 | 0/3 | 0.389 ± 0.019 | 0.367 / 0.400 | 496 | 30345 | 230 s | $0.928 |
| gen4b3_s1165 | 3 | 3/3 | 0/3 | 0.552 ± 0.154 | 0.375 / 0.656 | 1006 | 30719 | 233 s | $0.955 |
| gen4b3_s1166 | 3 | 3/3 | 0/3 | 0.490 ± 0.221 | 0.265 / 0.706 | 636 | 30603 | 230 s | $0.941 |
| gen4b3_s1169 | 3 | 3/3 | 0/3 | 0.647 ± 0.128 | 0.500 / 0.735 | 942 | 31261 | 237 s | $0.969 |
| gen4b3_s1206 | 3 | 3/3 | 0/3 | 0.448 ± 0.172 | 0.250 / 0.562 | 558 | 31223 | 229 s | $0.956 |

## Runs

| batch | instance | run | effort | verdict | edge_acc | correct | tokens in / out / reasoning | duration | cost | first violated clue |
|---|---|---|---|---|---|---|---|---|---|---|
| 20260727_144159 | gen4b3_s1002 | 0 | max | model error | 0.344 | 11/32 | 676 / 538 / 28635 | 209 s | $0.2926 | n_children Dariosen 1 |
| 20260727_144159 | gen4b3_s1002 | 1 | max | model error | 0.500 | 16/32 | 676 / 2259 / 32694 | 271 s | $0.3504 | grand Irisia Antonus |
| 20260727_144159 | gen4b3_s1002 | 2 | max | model error | 0.438 | 14/32 | 676 / 517 / 27827 | 216 s | $0.2843 | n_children Dariosen 1 |
| 20260727_144159 | gen4b3_s1006 | 0 | max | model error | 0.382 | 13/34 | 860 / 1972 / 30462 | 244 s | $0.3254 | n_founders 13 |
| 20260727_144159 | gen4b3_s1006 | 1 | max | unparseable output | – | –/– | 860 / 15 / 30286 | 228 s | $0.3041 |  |
| 20260727_144159 | gen4b3_s1006 | 2 | max | malformed answer | 0.647 | 22/34 | 860 / 636 / 31637 | 234 s | $0.3238 |  |
| 20260727_144159 | gen4b3_s1015 | 0 | max | model error | 0.375 | 12/32 | 714 / 608 / 31170 | 231 s | $0.3187 | auncle Felixko Gustavko |
| 20260727_144159 | gen4b3_s1015 | 1 | max | model error | 0.469 | 15/32 | 714 / 596 / 28647 | 216 s | $0.2933 | grand Biancako Delphineard |
| 20260727_144159 | gen4b3_s1015 | 2 | max | model error | 0.375 | 12/32 | 714 / 535 / 30239 | 223 s | $0.3086 | n_children Hugoina 2 |
| 20260727_144159 | gen4b3_s1027 | 0 | max | model error | 0.344 | 11/32 | 661 / 544 / 27231 | 205 s | $0.2786 | n_children Iris 1 |
| 20260727_144159 | gen4b3_s1027 | 1 | max | model error | 0.312 | 10/32 | 661 / 481 / 32205 | 238 s | $0.3277 | sib Brunoia Viktoria |
| 20260727_144159 | gen4b3_s1027 | 2 | max | model error | 0.344 | 11/32 | 661 / 383 / 31243 | 232 s | $0.3171 | grand Anouk Sofiael |
| 20260727_144159 | gen4b3_s1031 | 0 | max | model error | 0.559 | 19/34 | 722 / 510 / 28582 | 215 s | $0.2918 | sib Ingridia Ingridko |
| 20260727_144159 | gen4b3_s1031 | 1 | max | model error | 0.500 | 17/34 | 722 / 510 / 26170 | 198 s | $0.2677 | grand Antonia Coraov |
| 20260727_144159 | gen4b3_s1031 | 2 | max | model error | 0.353 | 12/34 | 722 / 590 / 29343 | 274 s | $0.3002 | either Nadiaette Ottoina Biancaus |
| 20260727_144159 | gen4b3_s1039 | 0 | max | model error | 0.441 | 15/34 | 764 / 588 / 28097 | 214 s | $0.2878 | n_children Leonov 3 |
| 20260727_144159 | gen4b3_s1039 | 1 | max | model error | 0.206 | 7/34 | 764 / 596 / 30808 | 235 s | $0.3150 | either Lenaia Marcosen Elsaia |
| 20260727_144159 | gen4b3_s1039 | 2 | max | model error | 0.235 | 8/34 | 764 / 573 / 27236 | 193 s | $0.2790 | n_children Cyrusia 2 |
| 20260727_144159 | gen4b3_s1040 | 0 | max | model error | 0.529 | 18/34 | 746 / 578 / 30140 | 216 s | $0.3081 | n_children Gretael 3 |
| 20260727_144159 | gen4b3_s1040 | 1 | max | malformed answer | 0.559 | 19/34 | 746 / 570 / 30688 | 229 s | $0.3135 |  |
| 20260727_144159 | gen4b3_s1040 | 2 | max | model error | 0.353 | 12/34 | 746 / 562 / 30969 | 227 s | $0.3162 | grand Petraov Coraette |
| 20260727_144159 | gen4b3_s1104 | 0 | max | model error | 0.471 | 16/34 | 744 / 529 / 31967 | 229 s | $0.3259 | n_children Halimaette 2 |
| 20260727_144159 | gen4b3_s1104 | 1 | max | model error | 0.471 | 16/34 | 744 / 589 / 27419 | 202 s | $0.2810 | n_children Ottoette 2 |
| 20260727_144159 | gen4b3_s1104 | 2 | max | model error | 0.441 | 15/34 | 744 / 589 / 35318 | 251 s | $0.3600 | n_children Ottoette 2 |
| 20260727_144159 | gen4b3_s1106 | 0 | max | model error | 0.562 | 18/32 | 719 / 486 / 30094 | 229 s | $0.3067 | n_children Nadiaov 3 |
| 20260727_144159 | gen4b3_s1106 | 1 | max | model error | 0.344 | 11/32 | 719 / 767 / 31220 | 239 s | $0.3208 | n_children Nadiaov 3 |
| 20260727_144159 | gen4b3_s1106 | 2 | max | model error | 0.469 | 15/32 | 719 / 762 / 27393 | 222 s | $0.2824 | n_founders 13 |
| 20260727_144159 | gen4b3_s1112 | 0 | max | model error | 0.531 | 17/32 | 709 / 537 / 31236 | 231 s | $0.3186 | n_children Delphinesen 3 |
| 20260727_144159 | gen4b3_s1112 | 1 | max | model error | 0.438 | 14/32 | 709 / 1213 / 31999 | 253 s | $0.3330 | n_children Arloina 2 |
| 20260727_144159 | gen4b3_s1112 | 2 | max | model error | 0.219 | 7/32 | 709 / 570 / 33559 | 240 s | $0.3422 | grand Marcoard Biancasen |
| 20260727_144159 | gen4b3_s1114 | 0 | max | model error | 0.719 | 23/32 | 751 / 518 / 35042 | 282 s | $0.3565 | auncle Biancaov Ottoel |
| 20260727_144159 | gen4b3_s1114 | 1 | max | model error | 0.312 | 10/32 | 751 / 545 / 29995 | 240 s | $0.3063 | auncle Miraard Veraov |
| 20260727_144159 | gen4b3_s1114 | 2 | max | model error | 0.562 | 18/32 | 751 / 564 / 27430 | 217 s | $0.2809 | auncle Biancaov Ottoel |
| 20260727_144159 | gen4b3_s1138 | 0 | max | model error | 0.567 | 17/30 | 659 / 1005 / 30283 | 239 s | $0.3137 | n_children Emilard 3 |
| 20260727_144159 | gen4b3_s1138 | 1 | max | model error | 0.467 | 14/30 | 659 / 498 / 28070 | 208 s | $0.2865 | n_children Ingrid 2 |
| 20260727_144159 | gen4b3_s1138 | 2 | max | model error | 0.333 | 10/30 | 659 / 391 / 29081 | 221 s | $0.2955 | n_children Ingrid 2 |
| 20260727_144159 | gen4b3_s1142 | 0 | max | model error | 0.375 | 12/32 | 679 / 575 / 29854 | 231 s | $0.3051 | n_children Freyael 1 |
| 20260727_144159 | gen4b3_s1142 | 1 | max | model error | 0.312 | 10/32 | 679 / 515 / 31014 | 236 s | $0.3161 | grand Antonard Lena |
| 20260727_144159 | gen4b3_s1142 | 2 | max | model error | 0.312 | 10/32 | 679 / 491 / 30446 | 228 s | $0.3102 | n_children Freyael 1 |
| 20260727_144159 | gen4b3_s1144 | 0 | max | model error | 0.533 | 16/30 | 723 / 607 / 34177 | 261 s | $0.3487 | either Felixko Felixov Anoukina |
| 20260727_144159 | gen4b3_s1144 | 1 | max | model error | 0.400 | 12/30 | 723 / 1573 / 29311 | 250 s | $0.3097 | n_children Ingridus 1 |
| 20260727_144159 | gen4b3_s1144 | 2 | max | model error | 0.333 | 10/30 | 723 / 356 / 31497 | 232 s | $0.3194 | n_children Freyako 3 |
| 20260727_144159 | gen4b3_s1146 | 0 | max | model error | 0.333 | 10/30 | 812 / 479 / 33707 | 246 s | $0.3429 | n_children Emilina 2 |
| 20260727_144159 | gen4b3_s1146 | 1 | max | malformed answer | 0.500 | 15/30 | 812 / 476 / 33059 | 245 s | $0.3364 |  |
| 20260727_144159 | gen4b3_s1146 | 2 | max | model error | 0.367 | 11/30 | 812 / 478 / 35207 | 258 s | $0.3579 | either Tomasette Coraard Brunoel |
| 20260727_144159 | gen4b3_s1149 | 0 | max | model error | 0.367 | 11/30 | 680 / 524 / 30954 | 234 s | $0.3156 | n_children Coraard 2 |
| 20260727_144159 | gen4b3_s1149 | 1 | max | model error | 0.400 | 12/30 | 680 / 488 / 28574 | 218 s | $0.2915 | grand Emilette Cora |
| 20260727_144159 | gen4b3_s1149 | 2 | max | model error | 0.400 | 12/30 | 680 / 475 / 31508 | 239 s | $0.3207 | sametwo Junoko Leonko |
| 20260727_144159 | gen4b3_s1165 | 0 | max | model error | 0.625 | 20/32 | 958 / 526 / 31721 | 229 s | $0.3237 | n_founders 16 |
| 20260727_144159 | gen4b3_s1165 | 1 | max | model error | 0.656 | 21/32 | 958 / 526 / 30395 | 229 s | $0.3104 | n_founders 16 |
| 20260727_144159 | gen4b3_s1165 | 2 | max | malformed answer | 0.375 | 12/32 | 958 / 1967 / 30041 | 241 s | $0.3213 |  |
| 20260727_144159 | gen4b3_s1166 | 0 | max | model error | 0.500 | 17/34 | 965 / 607 / 32369 | 246 s | $0.3310 | grand Petra Veraus |
| 20260727_144159 | gen4b3_s1166 | 1 | max | model error | 0.706 | 24/34 | 965 / 625 / 28682 | 211 s | $0.2943 | grand Petra Veraus |
| 20260727_144159 | gen4b3_s1166 | 2 | max | model error | 0.265 | 9/34 | 965 / 676 / 30759 | 235 s | $0.3156 | grand Petra Veraus |
| 20260727_144159 | gen4b3_s1169 | 0 | max | model error | 0.735 | 25/34 | 739 / 545 / 30802 | 227 s | $0.3144 | n_children Viktorko 3 |
| 20260727_144159 | gen4b3_s1169 | 1 | max | model error | 0.706 | 24/34 | 739 / 595 / 30323 | 232 s | $0.3101 | n_children Elsaov 4 |
| 20260727_144159 | gen4b3_s1169 | 2 | max | model error | 0.500 | 17/34 | 739 / 1686 / 32659 | 252 s | $0.3444 | n_children Elsaov 4 |
| 20260727_144159 | gen4b3_s1206 | 0 | max | model error | 0.562 | 18/32 | 668 / 556 / 33425 | 242 s | $0.3406 | n_children Svenko 2 |
| 20260727_144159 | gen4b3_s1206 | 1 | max | model error | 0.250 | 8/32 | 668 / 556 / 30140 | 225 s | $0.3078 | either Rafaelard Petrako Hugoia |
| 20260727_144159 | gen4b3_s1206 | 2 | max | model error | 0.531 | 17/32 | 668 / 561 / 30104 | 221 s | $0.3075 | n_children Gretaia 4 |

## Reading notes

- **edge_accuracy** = correctly found parent-child edges / all edges in that instance's true tree (the denominator is per instance — 30–34 here — not a fixed 34). **identical** = exact match with the unique solution.
- **scored** = runs that produced a parsable tree, out of all runs. **identical** is always out of *all* runs: an unparsable answer did not solve the puzzle. The mean ± sd covers the scored runs only, so read it next to the delivery rate.
- Basis: aggregate rows average **runs**, not per-instance means. For a puzzle-weighted figure use the per-instance table in `comparison.md`.
- Verdicts: `ok` (identical) · `model error` (legal assignment, violates ≥1 clue) · `malformed answer` (illegal structure) · `BENCH BUG` (valid but ≠ reference → discard, benchmark bug).
- Reasoning tokens: Anthropic/OpenAI include them in output_tokens (shown as detail); Gemini bills them on top of output_tokens.
- Cost from the PRICING table in model_card.py: $1.25/M in, $10.0/M out.
