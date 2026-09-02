# Model Card — gemini-2.5-flash

- **Provider**: gemini
- **Data period**: 2026-07-27T13:53 → 2026-07-27T14:38 UTC
- **Served model version(s)**: gemini-2.5-flash — providers can retune a model behind a stable name (model drift); check periods and served versions before pooling or comparing runs
- **Benchmark**: Genealogy — 20 instances: 29–33 people, 30–54 clues (0 direct, 9–33 non-local), 30–34 edges to find; uniqueness SAT-proven per instance
- **Condition**: pure model via API, no tools, single turn
- **Runs**: 62 (0 errored) — generated 2026-09-02 18:27 UTC

## Summary by effort

⚠️ **This table pools campaigns and instance sets.** An effort row mixes every campaign that used that effort level, including runs made on different instances (e.g. the `xl_reference` grid alongside the 20 shared puzzles) and under different reasoning configurations. Do not quote a number from here — quote the per-campaign table below. Campaigns pooled: gen25, smoke25.

| effort | runs | scored | identical | edge_acc (mean ± sd) | min / max | out tokens (mean) | reasoning tokens (mean) | duration (mean) | total cost |
|---|---|---|---|---|---|---|---|---|---|
| high | 2 | 2/2 | 0/2 | 0.188 ± 0.045 | 0.156 / 0.219 | 484 | 16380 | 78 s | $0.042 |
| max | 60 | 60/60 | 0/60 | 0.292 ± 0.118 | 0.000 / 0.567 | 4019 | 47657 | 223 s | $3.882 |
| **all** | 62 | 62/62 | 0/62 | 0.289 ± 0.117 | 0.000 / 0.567 | 3905 | 46648 | 218 s | $3.925 |

## Summary by campaign

⚠️ Campaigns can differ in request configuration — check `thinking_param` in the run files before pooling.

| campaign (tag) | thinking param | runs | scored | identical | edge_acc (mean ± sd) | min / max | out tokens (mean) | reasoning tokens (mean) | duration (mean) | total cost |
|---|---|---|---|---|---|---|---|---|---|---|
| gen25 | `{"thinking_budget": -1}` | 60 | 60/60 | 0/60 | 0.292 ± 0.118 | 0.000 / 0.567 | 4019 | 47657 | 223 s | $3.882 |
| smoke25 | `{"thinking_budget": 16384}` | 2 | 2/2 | 0/2 | 0.188 ± 0.045 | 0.156 / 0.219 | 484 | 16380 | 78 s | $0.042 |

## Summary by instance

| instance | runs | scored | identical | edge_acc (mean ± sd) | min / max | out tokens (mean) | reasoning tokens (mean) | duration (mean) | total cost |
|---|---|---|---|---|---|---|---|---|---|
| gen4b3_s1002 | 5 | 5/5 | 0/5 | 0.181 ± 0.107 | 0.062 / 0.344 | 3002 | 33411 | 163 s | $0.228 |
| gen4b3_s1006 | 3 | 3/3 | 0/3 | 0.353 ± 0.059 | 0.294 / 0.412 | 4362 | 46730 | 221 s | $0.192 |
| gen4b3_s1015 | 3 | 3/3 | 0/3 | 0.344 ± 0.113 | 0.250 / 0.469 | 5508 | 50575 | 249 s | $0.211 |
| gen4b3_s1027 | 3 | 3/3 | 0/3 | 0.208 ± 0.072 | 0.125 / 0.250 | 3529 | 42919 | 210 s | $0.174 |
| gen4b3_s1031 | 3 | 3/3 | 0/3 | 0.235 ± 0.089 | 0.147 / 0.324 | 5413 | 51108 | 246 s | $0.212 |
| gen4b3_s1039 | 3 | 3/3 | 0/3 | 0.392 ± 0.034 | 0.353 / 0.412 | 1407 | 45520 | 201 s | $0.176 |
| gen4b3_s1040 | 3 | 3/3 | 0/3 | 0.422 ± 0.112 | 0.294 / 0.500 | 3413 | 48671 | 218 s | $0.196 |
| gen4b3_s1104 | 3 | 3/3 | 0/3 | 0.304 ± 0.112 | 0.176 / 0.382 | 3658 | 46655 | 213 s | $0.189 |
| gen4b3_s1106 | 3 | 3/3 | 0/3 | 0.375 ± 0.031 | 0.344 / 0.406 | 5183 | 52462 | 244 s | $0.216 |
| gen4b3_s1112 | 3 | 3/3 | 0/3 | 0.219 ± 0.063 | 0.156 / 0.281 | 3355 | 49118 | 220 s | $0.197 |
| gen4b3_s1114 | 3 | 3/3 | 0/3 | 0.219 ± 0.113 | 0.125 / 0.344 | 6238 | 47465 | 230 s | $0.202 |
| gen4b3_s1138 | 3 | 3/3 | 0/3 | 0.300 ± 0.146 | 0.200 / 0.467 | 4170 | 50018 | 227 s | $0.203 |
| gen4b3_s1142 | 3 | 3/3 | 0/3 | 0.198 ± 0.065 | 0.125 / 0.250 | 3958 | 49750 | 231 s | $0.202 |
| gen4b3_s1144 | 3 | 3/3 | 0/3 | 0.200 ± 0.058 | 0.133 / 0.233 | 1317 | 44888 | 203 s | $0.174 |
| gen4b3_s1146 | 3 | 3/3 | 0/3 | 0.345 ± 0.195 | 0.200 / 0.567 | 4900 | 44250 | 218 s | $0.185 |
| gen4b3_s1149 | 3 | 3/3 | 0/3 | 0.311 ± 0.070 | 0.233 / 0.367 | 3280 | 48685 | 232 s | $0.195 |
| gen4b3_s1165 | 3 | 3/3 | 0/3 | 0.334 ± 0.130 | 0.188 / 0.438 | 4013 | 43356 | 208 s | $0.178 |
| gen4b3_s1166 | 3 | 3/3 | 0/3 | 0.265 ± 0.241 | 0.000 / 0.471 | 4810 | 47760 | 225 s | $0.198 |
| gen4b3_s1169 | 3 | 3/3 | 0/3 | 0.284 ± 0.095 | 0.176 / 0.353 | 5522 | 50190 | 232 s | $0.209 |
| gen4b3_s1206 | 3 | 3/3 | 0/3 | 0.354 ± 0.073 | 0.312 / 0.438 | 1660 | 48252 | 209 s | $0.187 |

## Runs

| batch | instance | run | effort | verdict | edge_acc | correct | tokens in / out / reasoning | duration | cost | first violated clue |
|---|---|---|---|---|---|---|---|---|---|---|
| 20260727_135312 | gen4b3_s1002 | 0 | high | malformed answer | 0.156 | 5/32 | 676 / 496 / 16381 | 78 s | $0.0212 |  |
| 20260727_135312 | gen4b3_s1002 | 1 | high | malformed answer | 0.219 | 7/32 | 676 / 471 / 16380 | 79 s | $0.0212 |  |
| 20260727_135610 | gen4b3_s1002 | 0 | max | model error | 0.125 | 4/32 | 676 / 4539 / 47334 | 228 s | $0.0649 | n_children Dariosen 1 |
| 20260727_135610 | gen4b3_s1002 | 1 | max | malformed answer | 0.062 | 2/32 | 676 / 7477 / 42552 | 220 s | $0.0626 |  |
| 20260727_135610 | gen4b3_s1002 | 2 | max | model error | 0.344 | 11/32 | 676 / 2026 / 44406 | 211 s | $0.0581 | n_children Dariosen 1 |
| 20260727_135610 | gen4b3_s1006 | 0 | max | model error | 0.294 | 10/34 | 860 / 397 / 52032 | 220 s | $0.0657 | n_children Piotrette 3 |
| 20260727_135610 | gen4b3_s1006 | 1 | max | malformed answer | 0.412 | 14/34 | 860 / 7407 / 41660 | 209 s | $0.0615 |  |
| 20260727_135610 | gen4b3_s1006 | 2 | max | model error | 0.353 | 12/34 | 860 / 5281 / 46498 | 233 s | $0.0649 | n_children Elsaov 4 |
| 20260727_135610 | gen4b3_s1015 | 0 | max | malformed answer | 0.469 | 15/32 | 714 / 7585 / 47633 | 243 s | $0.0691 |  |
| 20260727_135610 | gen4b3_s1015 | 1 | max | model error | 0.312 | 10/32 | 714 / 5310 / 47455 | 237 s | $0.0661 | auncle Felixko Gustavko |
| 20260727_135610 | gen4b3_s1015 | 2 | max | malformed answer | 0.250 | 8/32 | 714 / 3628 / 56637 | 267 s | $0.0754 |  |
| 20260727_135610 | gen4b3_s1027 | 0 | max | malformed answer | 0.250 | 8/32 | 661 / 264 / 41259 | 183 s | $0.0520 |  |
| 20260727_135610 | gen4b3_s1027 | 1 | max | model error | 0.125 | 4/32 | 661 / 7051 / 38436 | 206 s | $0.0570 | n_children Ottosen 2 |
| 20260727_135610 | gen4b3_s1027 | 2 | max | model error | 0.250 | 8/32 | 661 / 3271 / 49062 | 241 s | $0.0655 | n_children Anouksen 3 |
| 20260727_135610 | gen4b3_s1031 | 0 | max | model error | 0.235 | 8/34 | 722 / 5028 / 42727 | 209 s | $0.0598 | n_children Halimaina 2 |
| 20260727_135610 | gen4b3_s1031 | 1 | max | model error | 0.147 | 5/34 | 722 / 7797 / 54587 | 264 s | $0.0781 | either Anouk Arloard Nadiaette |
| 20260727_135610 | gen4b3_s1031 | 2 | max | model error | 0.324 | 11/34 | 722 / 3413 / 56009 | 265 s | $0.0744 | n_children Nadiaette 2 |
| 20260727_135610 | gen4b3_s1039 | 0 | max | model error | 0.412 | 14/34 | 764 / 2948 / 46972 | 216 s | $0.0625 | n_children Petraov 4 |
| 20260727_135610 | gen4b3_s1039 | 1 | max | model error | 0.412 | 14/34 | 764 / 603 / 60396 | 256 s | $0.0764 | n_children Petraov 4 |
| 20260727_135610 | gen4b3_s1039 | 2 | max | model error | 0.353 | 12/34 | 764 / 670 / 29193 | 130 s | $0.0374 | n_children Petraov 4 |
| 20260727_135610 | gen4b3_s1040 | 0 | max | model error | 0.471 | 16/34 | 746 / 3782 / 44862 | 207 s | $0.0609 | n_children Gretael 3 |
| 20260727_135610 | gen4b3_s1040 | 1 | max | malformed answer | 0.294 | 10/34 | 746 / 4231 / 53248 | 241 s | $0.0720 |  |
| 20260727_135610 | gen4b3_s1040 | 2 | max | malformed answer | 0.500 | 17/34 | 746 / 2226 / 47904 | 206 s | $0.0628 |  |
| 20260727_135610 | gen4b3_s1104 | 0 | max | malformed answer | 0.176 | 6/34 | 744 / 5892 / 40409 | 193 s | $0.0580 |  |
| 20260727_135610 | gen4b3_s1104 | 1 | max | model error | 0.382 | 13/34 | 744 / 1917 / 46165 | 198 s | $0.0602 | n_children Ottoette 2 |
| 20260727_135610 | gen4b3_s1104 | 2 | max | model error | 0.353 | 12/34 | 744 / 3164 / 53390 | 248 s | $0.0708 | notparent Leonard Hugo |
| 20260727_135610 | gen4b3_s1106 | 0 | max | model error | 0.344 | 11/32 | 719 / 6807 / 56841 | 266 s | $0.0797 | n_children Hugosen 1 |
| 20260727_135610 | gen4b3_s1106 | 1 | max | malformed answer | 0.406 | 13/32 | 719 / 4699 / 53939 | 252 s | $0.0734 |  |
| 20260727_135610 | gen4b3_s1106 | 2 | max | model error | 0.375 | 12/32 | 719 / 4042 / 46606 | 214 s | $0.0634 | n_children Hugosen 1 |
| 20260727_135610 | gen4b3_s1112 | 0 | max | malformed answer | 0.156 | 5/32 | 709 / 3135 / 52858 | 233 s | $0.0701 |  |
| 20260727_135610 | gen4b3_s1112 | 1 | max | malformed answer | 0.219 | 7/32 | 709 / 4384 / 42294 | 189 s | $0.0585 |  |
| 20260727_135610 | gen4b3_s1112 | 2 | max | model error | 0.281 | 9/32 | 709 / 2545 / 52202 | 239 s | $0.0685 | sib Marcoel Tomas |
| 20260727_135610 | gen4b3_s1114 | 0 | max | malformed answer | 0.188 | 6/32 | 751 / 5334 / 43821 | 209 s | $0.0616 |  |
| 20260727_135610 | gen4b3_s1114 | 1 | max | malformed answer | 0.125 | 4/32 | 751 / 4624 / 46230 | 216 s | $0.0637 |  |
| 20260727_135610 | gen4b3_s1114 | 2 | max | malformed answer | 0.344 | 11/32 | 751 / 8755 / 52344 | 264 s | $0.0765 |  |
| 20260727_135610 | gen4b3_s1138 | 0 | max | model error | 0.467 | 14/30 | 659 / 4939 / 52689 | 241 s | $0.0721 | n_children Ingrid 2 |
| 20260727_135610 | gen4b3_s1138 | 1 | max | model error | 0.200 | 6/30 | 659 / 3414 / 48125 | 219 s | $0.0645 | sametwo Antonko Hugous |
| 20260727_135610 | gen4b3_s1138 | 2 | max | malformed answer | 0.233 | 7/30 | 659 / 4156 / 49239 | 221 s | $0.0668 |  |
| 20260727_135610 | gen4b3_s1142 | 0 | max | malformed answer | 0.219 | 7/32 | 679 / 2525 / 44774 | 201 s | $0.0592 |  |
| 20260727_135610 | gen4b3_s1142 | 1 | max | model error | 0.125 | 4/32 | 679 / 5810 / 46090 | 231 s | $0.0650 | auncle Luciaette Viktorel |
| 20260727_135610 | gen4b3_s1142 | 2 | max | malformed answer | 0.250 | 8/32 | 679 / 3539 / 58385 | 260 s | $0.0775 |  |
| 20260727_135610 | gen4b3_s1144 | 0 | max | model error | 0.233 | 7/30 | 723 / 383 / 44261 | 193 s | $0.0559 | n_children Otto 3 |
| 20260727_135610 | gen4b3_s1144 | 1 | max | model error | 0.133 | 4/30 | 723 / 3217 / 43726 | 213 s | $0.0588 | n_children Ingridus 1 |
| 20260727_135610 | gen4b3_s1144 | 2 | max | model error | 0.233 | 7/30 | 723 / 350 / 46677 | 204 s | $0.0589 | n_children Halima 1 |
| 20260727_135610 | gen4b3_s1146 | 0 | max | model error | 0.200 | 6/30 | 812 / 6656 / 42276 | 217 s | $0.0613 | sametwo Leonko Veraus |
| 20260727_135610 | gen4b3_s1146 | 1 | max | model error | 0.567 | 17/30 | 812 / 4762 / 47372 | 232 s | $0.0653 | n_children Emilina 2 |
| 20260727_135610 | gen4b3_s1146 | 2 | max | model error | 0.267 | 8/30 | 812 / 3283 / 43103 | 205 s | $0.0581 | either Tomasette Coraard Brunoel |
| 20260727_135610 | gen4b3_s1149 | 0 | max | model error | 0.233 | 7/30 | 680 / 2512 / 48819 | 229 s | $0.0643 | auncle Cyrusel Coraard |
| 20260727_135610 | gen4b3_s1149 | 1 | max | model error | 0.333 | 10/30 | 680 / 3701 / 48912 | 240 s | $0.0659 | grand Elsa Irisov |
| 20260727_135610 | gen4b3_s1149 | 2 | max | model error | 0.367 | 11/30 | 680 / 3628 / 48325 | 229 s | $0.0650 | n_children Coraard 2 |
| 20260727_135610 | gen4b3_s1165 | 0 | max | model error | 0.375 | 12/32 | 958 / 4422 / 34998 | 178 s | $0.0494 | n_children Rafaelsen 3 |
| 20260727_135610 | gen4b3_s1165 | 1 | max | model error | 0.188 | 6/32 | 958 / 385 / 47297 | 208 s | $0.0597 | n_children Halimaette 2 |
| 20260727_135610 | gen4b3_s1165 | 2 | max | model error | 0.438 | 14/32 | 958 / 7231 / 47774 | 238 s | $0.0689 | n_children Rafaelsen 3 |
| 20260727_135610 | gen4b3_s1166 | 0 | max | model error | 0.471 | 16/34 | 965 / 3042 / 42727 | 204 s | $0.0574 | grand Hugous Marco |
| 20260727_135610 | gen4b3_s1166 | 1 | max | model error | 0.324 | 11/34 | 965 / 6657 / 46087 | 224 s | $0.0661 | grand Petra Veraus |
| 20260727_135610 | gen4b3_s1166 | 2 | max | model error | 0.000 | 0/34 | 965 / 4730 / 54467 | 246 s | $0.0741 | n_children Lena 3 |
| 20260727_135610 | gen4b3_s1169 | 0 | max | model error | 0.353 | 12/34 | 739 / 3895 / 51592 | 228 s | $0.0695 | n_children Elsaov 4 |
| 20260727_135610 | gen4b3_s1169 | 1 | max | model error | 0.324 | 11/34 | 739 / 5941 / 47764 | 226 s | $0.0672 | n_children Elsaov 4 |
| 20260727_135610 | gen4b3_s1169 | 2 | max | malformed answer | 0.176 | 6/34 | 739 / 6731 / 51215 | 242 s | $0.0725 |  |
| 20260727_135610 | gen4b3_s1206 | 0 | max | malformed answer | 0.312 | 10/32 | 668 / 2334 / 48044 | 219 s | $0.0631 |  |
| 20260727_135610 | gen4b3_s1206 | 1 | max | model error | 0.438 | 14/32 | 668 / 2376 / 46366 | 200 s | $0.0610 | n_children Svenko 2 |
| 20260727_135610 | gen4b3_s1206 | 2 | max | malformed answer | 0.312 | 10/32 | 668 / 269 / 50347 | 208 s | $0.0634 |  |

## Reading notes

- **edge_accuracy** = correctly found parent-child edges / all edges in that instance's true tree (the denominator is per instance — 30–34 here — not a fixed 34). **identical** = exact match with the unique solution.
- **scored** = runs that produced a parsable tree, out of all runs. **identical** is always out of *all* runs: an unparsable answer did not solve the puzzle. The mean ± sd covers the scored runs only, so read it next to the delivery rate.
- Basis: aggregate rows average **runs**, not per-instance means. For a puzzle-weighted figure use the per-instance table in `comparison.md`.
- Verdicts: `ok` (identical) · `model error` (legal assignment, violates ≥1 clue) · `malformed answer` (illegal structure) · `BENCH BUG` (valid but ≠ reference → discard, benchmark bug).
- Reasoning tokens: Anthropic/OpenAI include them in output_tokens (shown as detail); Gemini bills them on top of output_tokens.
- Cost from the PRICING table in model_card.py: $0.15/M in, $1.25/M out.
