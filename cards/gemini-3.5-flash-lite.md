# Model Card — gemini-3.5-flash-lite

- **Provider**: gemini
- **Data period**: 2026-07-27T10:15 → 2026-07-27T13:03 UTC
- **Served model version(s)**: gemini-3.5-flash-lite — providers can retune a model behind a stable name (model drift); check periods and served versions before pooling or comparing runs
- **Benchmark**: Genealogy — 21 instances: 29–33 people, 30–54 clues (0 direct, 9–33 non-local), 30–34 edges to find; uniqueness SAT-proven per instance
- **Condition**: pure model via API, no tools, single turn
- **Runs**: 65 (0 errored) — generated 2026-09-02 18:56 UTC

## Summary by effort

⚠️ **This table pools campaigns and instance sets.** An effort row mixes every campaign that used that effort level, including runs made on different instances (e.g. the `xl_reference` grid alongside the 20 shared puzzles) and under different reasoning configurations. Do not quote a number from here — quote the per-campaign table below. Campaigns pooled: baseline, study.

| effort | runs | scored | identical | edge_acc (mean ± sd) | min / max | out tokens (mean) | reasoning tokens (mean) | duration (mean) | total cost |
|---|---|---|---|---|---|---|---|---|---|
| high | 65 | 61/65 | 0/65 | 0.280 ± 0.113 | 0.033 / 0.588 | 615 | 17298 | 55 s | $2.925 |

## Summary by campaign

⚠️ Campaigns can differ in request configuration — check `thinking_param` in the run files before pooling.

| campaign (tag) | thinking param | runs | scored | identical | edge_acc (mean ± sd) | min / max | out tokens (mean) | reasoning tokens (mean) | duration (mean) | total cost |
|---|---|---|---|---|---|---|---|---|---|---|
| baseline | not recorded | 5 | 4/5 | 0/5 | 0.235 ± 0.041 | 0.206 / 0.294 | 461 | 15457 | 52 s | $0.200 |
| study | not recorded | 60 | 57/60 | 0/60 | 0.283 ± 0.116 | 0.033 / 0.588 | 628 | 17451 | 56 s | $2.725 |

## Summary by instance

| instance | runs | scored | identical | edge_acc (mean ± sd) | min / max | out tokens (mean) | reasoning tokens (mean) | duration (mean) | total cost |
|---|---|---|---|---|---|---|---|---|---|
| gen4b3_s1002 | 3 | 3/3 | 0/3 | 0.271 ± 0.148 | 0.156 / 0.438 | 467 | 19759 | 65 s | $0.152 |
| gen4b3_s1006 | 3 | 2/3 | 0/3 | 0.294 ± 0.000 | 0.294 / 0.294 | 446 | 13191 | 48 s | $0.103 |
| gen4b3_s1015 | 3 | 3/3 | 0/3 | 0.386 ± 0.048 | 0.344 / 0.438 | 417 | 20744 | 65 s | $0.159 |
| gen4b3_s1027 | 3 | 3/3 | 0/3 | 0.271 ± 0.090 | 0.219 / 0.375 | 378 | 16364 | 53 s | $0.126 |
| gen4b3_s1031 | 3 | 2/3 | 0/3 | 0.514 ± 0.021 | 0.500 / 0.529 | 3926 | 5382 | 29 s | $0.070 |
| gen4b3_s1039 | 3 | 3/3 | 0/3 | 0.304 ± 0.017 | 0.294 / 0.324 | 523 | 17836 | 53 s | $0.138 |
| gen4b3_s1040 | 3 | 3/3 | 0/3 | 0.324 ± 0.128 | 0.235 / 0.471 | 491 | 18444 | 56 s | $0.143 |
| gen4b3_s1104 | 3 | 3/3 | 0/3 | 0.353 ± 0.088 | 0.265 / 0.441 | 481 | 20240 | 62 s | $0.156 |
| gen4b3_s1106 | 3 | 3/3 | 0/3 | 0.385 ± 0.018 | 0.375 / 0.406 | 520 | 15607 | 50 s | $0.122 |
| gen4b3_s1112 | 3 | 2/3 | 0/3 | 0.219 ± 0.044 | 0.188 / 0.250 | 412 | 12394 | 38 s | $0.097 |
| gen4b3_s1114 | 3 | 3/3 | 0/3 | 0.302 ± 0.161 | 0.125 / 0.438 | 386 | 16750 | 51 s | $0.129 |
| gen4b3_s1138 | 3 | 3/3 | 0/3 | 0.244 ± 0.051 | 0.200 / 0.300 | 463 | 16601 | 53 s | $0.129 |
| gen4b3_s1142 | 3 | 3/3 | 0/3 | 0.156 ± 0.083 | 0.094 / 0.250 | 497 | 16463 | 54 s | $0.128 |
| gen4b3_s1144 | 3 | 3/3 | 0/3 | 0.289 ± 0.051 | 0.233 / 0.333 | 392 | 20748 | 62 s | $0.159 |
| gen4b3_s1146 | 3 | 3/3 | 0/3 | 0.167 ± 0.134 | 0.033 / 0.300 | 433 | 25392 | 76 s | $0.194 |
| gen4b3_s1149 | 3 | 3/3 | 0/3 | 0.245 ± 0.039 | 0.200 / 0.267 | 494 | 17609 | 57 s | $0.136 |
| gen4b3_s1165 | 3 | 3/3 | 0/3 | 0.260 ± 0.018 | 0.250 / 0.281 | 388 | 21989 | 67 s | $0.169 |
| gen4b3_s1166 | 3 | 3/3 | 0/3 | 0.147 ± 0.088 | 0.059 / 0.235 | 452 | 18845 | 62 s | $0.146 |
| gen4b3_s1169 | 3 | 3/3 | 0/3 | 0.323 ± 0.251 | 0.088 / 0.588 | 536 | 17440 | 56 s | $0.135 |
| gen4b3_s1206 | 3 | 3/3 | 0/3 | 0.261 ± 0.100 | 0.188 / 0.375 | 457 | 17225 | 54 s | $0.133 |
| xl_reference | 5 | 4/5 | 0/5 | 0.235 ± 0.041 | 0.206 / 0.294 | 461 | 15457 | 52 s | $0.200 |

## Runs

| batch | instance | run | effort | verdict | edge_acc | correct | tokens in / out / reasoning | duration | cost | first violated clue |
|---|---|---|---|---|---|---|---|---|---|---|
| 20260727_101511 | xl_reference | 0 | high | unparseable output | – | –/– | 787 / 180 / 957 | 10 s | $0.0031 |  |
| 20260727_101511 | xl_reference | 1 | high | model error | 0.294 | 10/34 | 787 / 502 / 20401 | 68 s | $0.0525 | either Arlous Junoina Brunous |
| 20260727_101511 | xl_reference | 2 | high | model error | 0.206 | 7/34 | 787 / 588 / 23662 | 70 s | $0.0609 | n_children Irisette 2 |
| 20260727_101511 | xl_reference | 3 | high | model error | 0.206 | 7/34 | 787 / 527 / 15942 | 56 s | $0.0414 | n_children Irisette 2 |
| 20260727_101511 | xl_reference | 4 | high | model error | 0.235 | 8/34 | 787 / 509 / 16325 | 56 s | $0.0423 | either Arlous Junoina Brunous |
| 20260727_125234 | gen4b3_s1002 | 0 | high | malformed answer | 0.438 | 14/32 | 676 / 517 / 17156 | 60 s | $0.0444 |  |
| 20260727_125234 | gen4b3_s1002 | 1 | high | model error | 0.219 | 7/32 | 676 / 382 / 22047 | 69 s | $0.0563 | n_children Dariosen 1 |
| 20260727_125234 | gen4b3_s1002 | 2 | high | model error | 0.156 | 5/32 | 676 / 501 / 20074 | 67 s | $0.0516 | n_children Dariosen 1 |
| 20260727_125234 | gen4b3_s1006 | 0 | high | model error | 0.294 | 10/34 | 860 / 511 / 17830 | 60 s | $0.0461 | n_children Piotrette 3 |
| 20260727_125234 | gen4b3_s1006 | 1 | high | unparseable output | – | –/– | 860 / 455 / 1628 | 21 s | $0.0055 |  |
| 20260727_125234 | gen4b3_s1006 | 2 | high | model error | 0.294 | 10/34 | 860 / 372 / 20115 | 63 s | $0.0515 | n_children Piotrette 3 |
| 20260727_125234 | gen4b3_s1015 | 0 | high | model error | 0.438 | 14/32 | 714 / 389 / 20599 | 65 s | $0.0527 | auncle Felixko Gustavko |
| 20260727_125234 | gen4b3_s1015 | 1 | high | model error | 0.375 | 12/32 | 714 / 519 / 17886 | 57 s | $0.0462 | auncle Felixko Gustavko |
| 20260727_125234 | gen4b3_s1015 | 2 | high | model error | 0.344 | 11/32 | 714 / 344 / 23747 | 73 s | $0.0604 | auncle Felixko Gustavko |
| 20260727_125234 | gen4b3_s1027 | 0 | high | model error | 0.219 | 7/32 | 661 / 352 / 14559 | 48 s | $0.0375 | n_children Anouksen 3 |
| 20260727_125234 | gen4b3_s1027 | 1 | high | model error | 0.219 | 7/32 | 661 / 494 / 18177 | 60 s | $0.0469 | n_children Anouksen 3 |
| 20260727_125234 | gen4b3_s1027 | 2 | high | malformed answer | 0.375 | 12/32 | 661 / 289 / 16356 | 50 s | $0.0418 |  |
| 20260727_125234 | gen4b3_s1031 | 0 | high | model error | 0.529 | 18/34 | 722 / 384 / 14153 | 46 s | $0.0366 | n_children Halimaina 2 |
| 20260727_125234 | gen4b3_s1031 | 1 | high | model error | 0.500 | 17/34 | 722 / 8365 / 1078 | 28 s | $0.0238 | either Anouk Arloard Nadiaette |
| 20260727_125234 | gen4b3_s1031 | 2 | high | unparseable output | – | –/– | 722 / 3028 / 916 | 13 s | $0.0101 |  |
| 20260727_125234 | gen4b3_s1039 | 0 | high | model error | 0.294 | 10/34 | 764 / 529 / 16393 | 50 s | $0.0425 | n_children Cyrusia 2 |
| 20260727_125234 | gen4b3_s1039 | 1 | high | model error | 0.324 | 11/34 | 764 / 515 / 19583 | 58 s | $0.0505 | n_children Petraov 4 |
| 20260727_125234 | gen4b3_s1039 | 2 | high | model error | 0.294 | 10/34 | 764 / 525 / 17531 | 51 s | $0.0454 | half Dario Piotrsen |
| 20260727_125234 | gen4b3_s1040 | 0 | high | model error | 0.471 | 16/34 | 746 / 528 / 21367 | 64 s | $0.0550 | auncle Gretael Mirako |
| 20260727_125234 | gen4b3_s1040 | 1 | high | model error | 0.265 | 9/34 | 746 / 526 / 16033 | 50 s | $0.0416 | auncle Gretael Mirako |
| 20260727_125234 | gen4b3_s1040 | 2 | high | model error | 0.235 | 8/34 | 746 / 420 / 17933 | 55 s | $0.0461 | auncle Gretael Mirako |
| 20260727_125234 | gen4b3_s1104 | 0 | high | model error | 0.353 | 12/34 | 744 / 330 / 18296 | 55 s | $0.0468 | n_children Ottoette 2 |
| 20260727_125234 | gen4b3_s1104 | 1 | high | model error | 0.441 | 15/34 | 744 / 519 / 18597 | 56 s | $0.0480 | n_children Halimaette 2 |
| 20260727_125234 | gen4b3_s1104 | 2 | high | model error | 0.265 | 9/34 | 744 / 593 / 23826 | 75 s | $0.0613 | n_children Halimaette 2 |
| 20260727_125234 | gen4b3_s1106 | 0 | high | model error | 0.406 | 13/32 | 719 / 501 / 16532 | 52 s | $0.0428 | n_children Hugosen 1 |
| 20260727_125234 | gen4b3_s1106 | 1 | high | model error | 0.375 | 12/32 | 719 / 542 / 12861 | 44 s | $0.0337 | n_children Hugosen 1 |
| 20260727_125234 | gen4b3_s1106 | 2 | high | model error | 0.375 | 12/32 | 719 / 517 / 17427 | 54 s | $0.0451 | n_children Nadiaov 3 |
| 20260727_125234 | gen4b3_s1112 | 0 | high | model error | 0.188 | 6/32 | 709 / 504 / 17753 | 58 s | $0.0459 | n_children Darioel 3 |
| 20260727_125234 | gen4b3_s1112 | 1 | high | model error | 0.250 | 8/32 | 709 / 505 / 18385 | 49 s | $0.0474 | grand Marcoard Biancasen |
| 20260727_125234 | gen4b3_s1112 | 2 | high | unparseable output | – | –/– | 709 / 227 / 1043 | 6 s | $0.0034 |  |
| 20260727_125234 | gen4b3_s1114 | 0 | high | model error | 0.438 | 14/32 | 751 / 516 / 13482 | 44 s | $0.0352 | n_children Viktoria 1 |
| 20260727_125234 | gen4b3_s1114 | 1 | high | model error | 0.344 | 11/32 | 751 / 324 / 23140 | 68 s | $0.0589 | sib Anoukina Gustavina |
| 20260727_125234 | gen4b3_s1114 | 2 | high | model error | 0.125 | 4/32 | 751 / 317 / 13627 | 42 s | $0.0351 | sib Anoukina Gustavina |
| 20260727_125234 | gen4b3_s1138 | 0 | high | model error | 0.233 | 7/30 | 659 / 517 / 15799 | 50 s | $0.0410 | n_children Dariosen 3 |
| 20260727_125234 | gen4b3_s1138 | 1 | high | model error | 0.200 | 6/30 | 659 / 374 / 19353 | 60 s | $0.0495 | either Lena Vera Piotria |
| 20260727_125234 | gen4b3_s1138 | 2 | high | model error | 0.300 | 9/30 | 659 / 498 / 14650 | 49 s | $0.0381 | either Lena Vera Piotria |
| 20260727_125234 | gen4b3_s1142 | 0 | high | model error | 0.125 | 4/32 | 679 / 499 / 17878 | 58 s | $0.0461 | grand Antonard Lena |
| 20260727_125234 | gen4b3_s1142 | 1 | high | model error | 0.250 | 8/32 | 679 / 491 / 16596 | 53 s | $0.0429 | n_children Freyael 1 |
| 20260727_125234 | gen4b3_s1142 | 2 | high | model error | 0.094 | 3/32 | 679 / 500 / 14914 | 50 s | $0.0387 | n_children Freyael 1 |
| 20260727_125234 | gen4b3_s1144 | 0 | high | model error | 0.300 | 9/30 | 723 / 352 / 19778 | 60 s | $0.0505 | n_children Halima 1 |
| 20260727_125234 | gen4b3_s1144 | 1 | high | model error | 0.333 | 10/30 | 723 / 354 / 21855 | 63 s | $0.0557 | n_children Halima 1 |
| 20260727_125234 | gen4b3_s1144 | 2 | high | model error | 0.233 | 7/30 | 723 / 471 / 20612 | 63 s | $0.0529 | n_children Halima 1 |
| 20260727_125234 | gen4b3_s1146 | 0 | high | malformed answer | 0.300 | 9/30 | 812 / 355 / 28577 | 84 s | $0.0726 |  |
| 20260727_125234 | gen4b3_s1146 | 1 | high | model error | 0.033 | 1/30 | 812 / 471 / 25348 | 75 s | $0.0648 | n_children Emilina 2 |
| 20260727_125234 | gen4b3_s1146 | 2 | high | model error | 0.167 | 5/30 | 812 / 472 / 22250 | 69 s | $0.0570 | n_children Emilina 2 |
| 20260727_125234 | gen4b3_s1149 | 0 | high | model error | 0.267 | 8/30 | 680 / 506 / 17211 | 54 s | $0.0445 | auncle Cyrusel Coraard |
| 20260727_125234 | gen4b3_s1149 | 1 | high | model error | 0.267 | 8/30 | 680 / 485 / 18915 | 60 s | $0.0487 | grand Cyrusel Brunosen |
| 20260727_125234 | gen4b3_s1149 | 2 | high | model error | 0.200 | 6/30 | 680 / 492 / 16702 | 55 s | $0.0432 | grand Cyrusel Brunosen |
| 20260727_125234 | gen4b3_s1165 | 0 | high | model error | 0.250 | 8/32 | 958 / 306 / 20722 | 64 s | $0.0529 | n_children Rafaelsen 3 |
| 20260727_125234 | gen4b3_s1165 | 1 | high | model error | 0.250 | 8/32 | 958 / 545 / 25384 | 82 s | $0.0651 | n_children Rafaelsen 3 |
| 20260727_125234 | gen4b3_s1165 | 2 | high | model error | 0.281 | 9/32 | 958 / 312 / 19860 | 55 s | $0.0507 | n_children Rafaelsen 3 |
| 20260727_125234 | gen4b3_s1166 | 0 | high | model error | 0.147 | 5/34 | 965 / 512 / 16009 | 50 s | $0.0416 | grand Petra Veraus |
| 20260727_125234 | gen4b3_s1166 | 1 | high | model error | 0.235 | 8/34 | 965 / 362 / 17105 | 59 s | $0.0440 | grand Petra Veraus |
| 20260727_125234 | gen4b3_s1166 | 2 | high | model error | 0.059 | 2/34 | 965 / 482 / 23421 | 76 s | $0.0600 | grand Petra Veraus |
| 20260727_125234 | gen4b3_s1169 | 0 | high | model error | 0.294 | 10/34 | 739 / 577 / 14843 | 49 s | $0.0388 | grand Ingridard Emil |
| 20260727_125234 | gen4b3_s1169 | 1 | high | model error | 0.588 | 20/34 | 739 / 445 / 20868 | 64 s | $0.0535 | auncle Viktorko Ingridette |
| 20260727_125234 | gen4b3_s1169 | 2 | high | model error | 0.088 | 3/34 | 739 / 586 / 16610 | 55 s | $0.0432 | grand Ingridard Emil |
| 20260727_125234 | gen4b3_s1206 | 0 | high | model error | 0.219 | 7/32 | 668 / 536 / 14766 | 46 s | $0.0385 | n_children Gretaia 4 |
| 20260727_125234 | gen4b3_s1206 | 1 | high | model error | 0.375 | 12/32 | 668 / 532 / 17516 | 55 s | $0.0453 | n_children Miraus 1 |
| 20260727_125234 | gen4b3_s1206 | 2 | high | model error | 0.188 | 6/32 | 668 / 303 / 19394 | 60 s | $0.0494 | grand Ingridko Svenko |

## Reading notes

- **edge_accuracy** = correctly found parent-child edges / all edges in that instance's true tree (the denominator is per instance — 30–34 here — not a fixed 34). **identical** = exact match with the unique solution.
- **scored** = runs that produced a parsable tree, out of all runs. **identical** is always out of *all* runs: an unparsable answer did not solve the puzzle. The mean ± sd covers the scored runs only, so read it next to the delivery rate.
- Basis: aggregate rows average **runs**, not per-instance means. For a puzzle-weighted figure use the per-instance table in `comparison.md`.
- Verdicts: `ok` (identical) · `model error` (legal assignment, violates ≥1 clue) · `malformed answer` (illegal structure) · `BENCH BUG` (valid but ≠ reference → discard, benchmark bug).
- Reasoning tokens: Anthropic/OpenAI include them in output_tokens (shown as detail); Gemini bills them on top of output_tokens.
- Cost from the PRICING table in model_card.py: $0.3/M in, $2.5/M out.
