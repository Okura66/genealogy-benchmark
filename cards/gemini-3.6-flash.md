# Model Card — gemini-3.6-flash

- **Provider**: gemini
- **Data period**: 2026-07-27T09:23 → 2026-07-27T17:57 UTC
- **Served model version(s)**: gemini-3.6-flash — providers can retune a model behind a stable name (model drift); check periods and served versions before pooling or comparing runs
- **Benchmark**: Genealogy — 21 instances: 29–33 people, 30–54 clues (0 direct, 9–33 non-local), 30–34 edges to find; uniqueness SAT-proven per instance
- **Condition**: pure model via API, no tools, single turn
- **Runs**: 314 (0 errored) — generated 2026-09-02 18:56 UTC

## Summary by effort

⚠️ **This table pools campaigns and instance sets.** An effort row mixes every campaign that used that effort level, including runs made on different instances (e.g. the `xl_reference` grid alongside the 20 shared puzzles) and under different reasoning configurations. Do not quote a number from here — quote the per-campaign table below. Campaigns pooled: baseline, effortcheck, smoke, study, sweep36, sweepsmoke.

| effort | runs | scored | identical | edge_acc (mean ± sd) | min / max | out tokens (mean) | reasoning tokens (mean) | duration (mean) | total cost |
|---|---|---|---|---|---|---|---|---|---|
| high | 128 | 128/128 | 4/128 | 0.566 ± 0.168 | 0.125 / 1.000 | 406 | 37671 | 166 s | $36.698 |
| low | 64 | 64/64 | 1/64 | 0.445 ± 0.185 | 0.000 / 1.000 | 394 | 13081 | 58 s | $5.951 |
| medium | 61 | 61/61 | 0/61 | 0.520 ± 0.151 | 0.176 / 0.767 | 404 | 31608 | 142 s | $14.714 |
| minimal | 61 | 61/61 | 0/61 | 0.278 ± 0.094 | 0.067 / 0.471 | 506 | – | 3 s | $0.300 |
| **all** | 314 | 314/314 | 5/314 | 0.477 ± 0.190 | 0.000 / 1.000 | 423 | 30400 | 108 s | $57.663 |

## Summary by campaign

⚠️ Campaigns can differ in request configuration — check `thinking_param` in the run files before pooling.

| campaign (tag) | thinking param | runs | scored | identical | edge_acc (mean ± sd) | min / max | out tokens (mean) | reasoning tokens (mean) | duration (mean) | total cost |
|---|---|---|---|---|---|---|---|---|---|---|
| baseline | not recorded | 5 | 5/5 | 0/5 | 0.612 ± 0.135 | 0.441 / 0.735 | 366 | 39072 | 174 s | $1.485 |
| effortcheck | `{"thinking_level": "HIGH"}, {"thinking_level": "LOW"}` | 6 | 6/6 | 0/6 | 0.531 ± 0.148 | 0.312 / 0.750 | 419 | 21719 | 102 s | $1.002 |
| smoke | not recorded | 1 | 1/1 | 0/1 | 0.324 | 0.324 / 0.324 | 376 | 31594 | 143 s | $0.241 |
| study | not recorded | 60 | 60/60 | 2/60 | 0.559 ± 0.171 | 0.125 / 1.000 | 404 | 37921 | 164 s | $17.314 |
| sweep36 | `{"thinking_level": "HIGH"}, {"thinking_level": "LOW"}, {"thinking_level": "MEDIUM"}, {"thinking_level": "MINIMAL"}` | 240 | 240/240 | 3/240 | 0.453 ± 0.191 | 0.000 / 1.000 | 429 | 27858 | 93 s | $37.395 |
| sweepsmoke | `{"thinking_level": "MEDIUM"}, {"thinking_level": "MINIMAL"}` | 2 | 2/2 | 0/2 | 0.438 ± 0.132 | 0.344 / 0.531 | 427 | 28971 | 74 s | $0.226 |

## Summary by instance

| instance | runs | scored | identical | edge_acc (mean ± sd) | min / max | out tokens (mean) | reasoning tokens (mean) | duration (mean) | total cost |
|---|---|---|---|---|---|---|---|---|---|
| gen4b3_s1002 | 23 | 23/23 | 0/23 | 0.482 ± 0.128 | 0.250 / 0.750 | 408 | 27053 | 103 s | $3.949 |
| gen4b3_s1006 | 15 | 15/15 | 0/15 | 0.414 ± 0.120 | 0.206 / 0.618 | 381 | 29372 | 102 s | $2.706 |
| gen4b3_s1015 | 15 | 15/15 | 0/15 | 0.433 ± 0.154 | 0.188 / 0.688 | 463 | 33323 | 113 s | $3.067 |
| gen4b3_s1027 | 15 | 15/15 | 0/15 | 0.362 ± 0.161 | 0.125 / 0.625 | 437 | 26578 | 98 s | $2.456 |
| gen4b3_s1031 | 15 | 15/15 | 1/15 | 0.486 ± 0.187 | 0.265 / 1.000 | 411 | 31250 | 111 s | $2.875 |
| gen4b3_s1039 | 15 | 15/15 | 0/15 | 0.408 ± 0.075 | 0.294 / 0.529 | 414 | 26583 | 96 s | $2.456 |
| gen4b3_s1040 | 15 | 15/15 | 1/15 | 0.576 ± 0.230 | 0.265 / 1.000 | 487 | 27005 | 92 s | $2.300 |
| gen4b3_s1104 | 15 | 15/15 | 0/15 | 0.484 ± 0.220 | 0.235 / 0.824 | 457 | 31928 | 108 s | $2.702 |
| gen4b3_s1106 | 15 | 15/15 | 0/15 | 0.467 ± 0.111 | 0.281 / 0.656 | 420 | 27501 | 102 s | $2.538 |
| gen4b3_s1112 | 15 | 15/15 | 0/15 | 0.448 ± 0.168 | 0.125 / 0.750 | 491 | 32120 | 98 s | $2.480 |
| gen4b3_s1114 | 15 | 15/15 | 1/15 | 0.494 ± 0.197 | 0.188 / 1.000 | 405 | 23549 | 80 s | $2.005 |
| gen4b3_s1138 | 15 | 15/15 | 0/15 | 0.518 ± 0.208 | 0.000 / 0.767 | 364 | 27721 | 93 s | $2.343 |
| gen4b3_s1142 | 15 | 15/15 | 0/15 | 0.373 ± 0.154 | 0.125 / 0.656 | 432 | 30060 | 109 s | $2.769 |
| gen4b3_s1144 | 15 | 15/15 | 0/15 | 0.453 ± 0.205 | 0.067 / 0.767 | 358 | 35158 | 125 s | $3.221 |
| gen4b3_s1146 | 15 | 15/15 | 0/15 | 0.518 ± 0.162 | 0.200 / 0.767 | 414 | 31390 | 115 s | $2.890 |
| gen4b3_s1149 | 15 | 15/15 | 0/15 | 0.391 ± 0.172 | 0.067 / 0.800 | 399 | 31292 | 112 s | $2.876 |
| gen4b3_s1165 | 15 | 15/15 | 1/15 | 0.669 ± 0.295 | 0.094 / 1.000 | 415 | 34406 | 125 s | $3.165 |
| gen4b3_s1166 | 15 | 15/15 | 1/15 | 0.441 ± 0.248 | 0.176 / 1.000 | 462 | 31775 | 115 s | $2.933 |
| gen4b3_s1169 | 15 | 15/15 | 0/15 | 0.567 ± 0.156 | 0.294 / 0.882 | 477 | 34778 | 122 s | $3.200 |
| gen4b3_s1206 | 15 | 15/15 | 0/15 | 0.508 ± 0.179 | 0.281 / 0.781 | 391 | 32728 | 116 s | $3.005 |
| xl_reference | 6 | 6/6 | 0/6 | 0.564 ± 0.169 | 0.324 / 0.735 | 368 | 37826 | 169 s | $1.726 |

## Runs

| batch | instance | run | effort | verdict | edge_acc | correct | tokens in / out / reasoning | duration | cost | first violated clue |
|---|---|---|---|---|---|---|---|---|---|---|
| 20260727_092358 | xl_reference | 0 | low | model error | 0.324 | 11/34 | 787 / 376 / 31594 | 143 s | $0.2410 | grand Irisina Halimasen |
| 20260727_092801 | xl_reference | 0 | high | model error | 0.441 | 15/34 | 787 / 382 / 40380 | 173 s | $0.3069 | n_children Irisina 3 |
| 20260727_092801 | xl_reference | 1 | high | model error | 0.500 | 17/34 | 787 / 312 / 38957 | 178 s | $0.2957 | sib Junoina Tomasard |
| 20260727_092801 | xl_reference | 2 | high | model error | 0.647 | 22/34 | 787 / 375 / 44984 | 198 s | $0.3414 | grand Brunous Junosen |
| 20260727_092801 | xl_reference | 3 | high | model error | 0.735 | 25/34 | 787 / 384 / 32376 | 150 s | $0.2469 | n_children Irisette 2 |
| 20260727_092801 | xl_reference | 4 | high | model error | 0.735 | 25/34 | 787 / 377 / 38664 | 172 s | $0.2940 | grand Irisina Halimasen |
| 20260727_110415 | gen4b3_s1002 | 0 | high | model error | 0.406 | 13/32 | 676 / 379 / 35864 | 163 s | $0.2728 | n_children Norako 3 |
| 20260727_110415 | gen4b3_s1002 | 1 | high | model error | 0.594 | 19/32 | 676 / 383 / 38826 | 180 s | $0.2951 | grand Irisia Antonus |
| 20260727_110415 | gen4b3_s1002 | 2 | high | model error | 0.625 | 20/32 | 676 / 317 / 46461 | 213 s | $0.3518 | n_founders 16 |
| 20260727_110415 | gen4b3_s1006 | 0 | high | model error | 0.441 | 15/34 | 860 / 312 / 34807 | 163 s | $0.2647 | n_children Piotrette 3 |
| 20260727_110415 | gen4b3_s1006 | 1 | high | model error | 0.353 | 12/34 | 860 / 364 / 39555 | 181 s | $0.3007 | n_children Piotrette 3 |
| 20260727_110415 | gen4b3_s1006 | 2 | high | model error | 0.471 | 16/34 | 860 / 301 / 42776 | 164 s | $0.3244 | n_children Elsaov 4 |
| 20260727_110415 | gen4b3_s1015 | 0 | high | model error | 0.688 | 22/32 | 714 / 506 / 46956 | 205 s | $0.3570 | n_children Verasen 1 |
| 20260727_110415 | gen4b3_s1015 | 1 | high | model error | 0.406 | 13/32 | 714 / 504 / 45620 | 171 s | $0.3470 | auncle Olgako Delphineia |
| 20260727_110415 | gen4b3_s1015 | 2 | high | model error | 0.500 | 16/32 | 714 / 504 / 40350 | 172 s | $0.3075 | auncle Felixko Gustavko |
| 20260727_110415 | gen4b3_s1027 | 0 | high | model error | 0.594 | 19/32 | 661 / 484 / 29104 | 136 s | $0.2229 | auncle Svensen Gretako |
| 20260727_110415 | gen4b3_s1027 | 1 | high | model error | 0.375 | 12/32 | 661 / 490 / 37253 | 169 s | $0.2841 | grand Anouk Sofiael |
| 20260727_110415 | gen4b3_s1027 | 2 | high | malformed answer | 0.125 | 4/32 | 661 / 309 / 35340 | 159 s | $0.2684 |  |
| 20260727_110415 | gen4b3_s1031 | 0 | high | ok | 1.000 | 34/34 | 722 / 371 / 27000 | 122 s | $0.2064 |  |
| 20260727_110415 | gen4b3_s1031 | 1 | high | model error | 0.382 | 13/34 | 722 / 372 / 39819 | 179 s | $0.3025 | grand Antonia Coraov |
| 20260727_110415 | gen4b3_s1031 | 2 | high | model error | 0.500 | 17/34 | 722 / 376 / 42987 | 193 s | $0.3263 | either Anouk Arloard Nadiaette |
| 20260727_110415 | gen4b3_s1039 | 0 | high | model error | 0.382 | 13/34 | 764 / 313 / 36319 | 165 s | $0.2759 | either Lenako Leonel Anoukard |
| 20260727_110415 | gen4b3_s1039 | 1 | high | model error | 0.500 | 17/34 | 764 / 509 / 46208 | 187 s | $0.3515 | n_children Cyrusia 2 |
| 20260727_110415 | gen4b3_s1039 | 2 | high | model error | 0.529 | 18/34 | 764 / 375 / 27123 | 123 s | $0.2074 | n_children Cyrusia 2 |
| 20260727_110415 | gen4b3_s1040 | 0 | high | model error | 0.882 | 30/34 | 746 / 400 / 27721 | 117 s | $0.2120 | n_children Leonard 1 |
| 20260727_110415 | gen4b3_s1040 | 1 | high | model error | 0.412 | 14/34 | 746 / 399 / 27483 | 119 s | $0.2102 | grand Petraov Coraette |
| 20260727_110415 | gen4b3_s1040 | 2 | high | model error | 0.529 | 18/34 | 746 / 396 / 32326 | 151 s | $0.2465 | auncle Ottoel Nora |
| 20260727_110415 | gen4b3_s1104 | 0 | high | model error | 0.647 | 22/34 | 744 / 313 / 37446 | 169 s | $0.2843 | n_children Ottoette 2 |
| 20260727_110415 | gen4b3_s1104 | 1 | high | model error | 0.794 | 27/34 | 744 / 389 / 30468 | 144 s | $0.2325 | grand Nora Ivanard |
| 20260727_110415 | gen4b3_s1104 | 2 | high | model error | 0.824 | 28/34 | 744 / 390 / 39916 | 167 s | $0.3034 | n_children Ivansen 3 |
| 20260727_110415 | gen4b3_s1106 | 0 | high | model error | 0.531 | 17/32 | 719 / 362 / 42821 | 192 s | $0.3250 | n_founders 13 |
| 20260727_110415 | gen4b3_s1106 | 1 | high | model error | 0.656 | 21/32 | 719 / 363 / 36048 | 165 s | $0.2742 | n_founders 13 |
| 20260727_110415 | gen4b3_s1106 | 2 | high | model error | 0.531 | 17/32 | 719 / 358 / 37002 | 153 s | $0.2813 | either Felixina Nilsov Marcoette |
| 20260727_110415 | gen4b3_s1112 | 0 | high | model error | 0.531 | 17/32 | 709 / 506 / 35946 | 159 s | $0.2745 | auncle Marcoel Nadiaov |
| 20260727_110415 | gen4b3_s1112 | 1 | high | model error | 0.562 | 18/32 | 709 / 504 / 35630 | 161 s | $0.2721 | auncle Marcoel Nadiaov |
| 20260727_110415 | gen4b3_s1112 | 2 | high | model error | 0.500 | 16/32 | 709 / 503 / 38151 | 170 s | $0.2910 | grand Marcoard Biancasen |
| 20260727_110415 | gen4b3_s1114 | 0 | high | model error | 0.469 | 15/32 | 751 / 392 / 26862 | 122 s | $0.2055 | auncle Miraard Veraov |
| 20260727_110415 | gen4b3_s1114 | 1 | high | model error | 0.438 | 14/32 | 751 / 394 / 28675 | 134 s | $0.2191 | auncle Miraard Veraov |
| 20260727_110415 | gen4b3_s1114 | 2 | high | model error | 0.531 | 17/32 | 751 / 392 / 27813 | 114 s | $0.2127 | auncle Biancaov Ottoel |
| 20260727_110415 | gen4b3_s1138 | 0 | high | model error | 0.633 | 19/30 | 659 / 497 / 34031 | 134 s | $0.2599 | either Piotria Anouk Miraard |
| 20260727_110415 | gen4b3_s1138 | 1 | high | model error | 0.533 | 16/30 | 659 / 360 / 38073 | 175 s | $0.2892 | grand Emilard Felixina |
| 20260727_110415 | gen4b3_s1138 | 2 | high | model error | 0.533 | 16/30 | 659 / 292 / 36209 | 166 s | $0.2747 | grand Miraard Darioina |
| 20260727_110415 | gen4b3_s1142 | 0 | high | model error | 0.531 | 17/32 | 679 / 499 / 40850 | 188 s | $0.3111 | grand Iris Miraina |
| 20260727_110415 | gen4b3_s1142 | 1 | high | model error | 0.344 | 11/32 | 679 / 370 / 28369 | 132 s | $0.2166 | grand Iris Miraina |
| 20260727_110415 | gen4b3_s1142 | 2 | high | model error | 0.656 | 21/32 | 679 / 376 / 39510 | 150 s | $0.3002 | n_founders 16 |
| 20260727_110415 | gen4b3_s1144 | 0 | high | model error | 0.767 | 23/30 | 723 / 359 / 46602 | 213 s | $0.3533 | n_founders 15 |
| 20260727_110415 | gen4b3_s1144 | 1 | high | model error | 0.533 | 16/30 | 723 / 349 / 43825 | 194 s | $0.3324 | n_children Freyako 3 |
| 20260727_110415 | gen4b3_s1144 | 2 | high | model error | 0.467 | 14/30 | 723 / 354 / 53285 | 208 s | $0.4034 | n_children Otto 3 |
| 20260727_110415 | gen4b3_s1146 | 0 | high | model error | 0.667 | 20/30 | 812 / 478 / 34255 | 141 s | $0.2617 | n_children Emilina 2 |
| 20260727_110415 | gen4b3_s1146 | 1 | high | model error | 0.600 | 18/30 | 812 / 357 / 31516 | 131 s | $0.2403 | auncle Gretako Coraard |
| 20260727_110415 | gen4b3_s1146 | 2 | high | model error | 0.533 | 16/30 | 812 / 357 / 39643 | 178 s | $0.3012 | auncle Gretako Coraard |
| 20260727_110415 | gen4b3_s1149 | 0 | high | model error | 0.333 | 10/30 | 680 / 352 / 35315 | 161 s | $0.2685 | n_children Elsa 3 |
| 20260727_110415 | gen4b3_s1149 | 1 | high | model error | 0.400 | 12/30 | 680 / 361 / 36186 | 141 s | $0.2751 | either Viktorov Petrasen Marcoia |
| 20260727_110415 | gen4b3_s1149 | 2 | high | model error | 0.400 | 12/30 | 680 / 286 / 39837 | 153 s | $0.3019 | auncle Cyrusel Coraard |
| 20260727_110415 | gen4b3_s1165 | 0 | high | model error | 0.938 | 30/32 | 958 / 383 / 31969 | 127 s | $0.2441 | auncle Anoukko Darioel |
| 20260727_110415 | gen4b3_s1165 | 1 | high | model error | 0.625 | 20/32 | 958 / 383 / 52126 | 240 s | $0.3953 | n_children Felixard 2 |
| 20260727_110415 | gen4b3_s1165 | 2 | high | model error | 0.875 | 28/32 | 958 / 383 / 42506 | 163 s | $0.3231 | auncle Bruno Norasen |
| 20260727_110415 | gen4b3_s1166 | 0 | high | model error | 0.471 | 16/34 | 965 / 514 / 33984 | 133 s | $0.2602 | n_children Lena 3 |
| 20260727_110415 | gen4b3_s1166 | 1 | high | malformed answer | 0.412 | 14/34 | 965 / 536 / 37459 | 172 s | $0.2864 |  |
| 20260727_110415 | gen4b3_s1166 | 2 | high | ok | 1.000 | 34/34 | 965 / 516 / 43820 | 176 s | $0.3340 |  |
| 20260727_110415 | gen4b3_s1169 | 0 | high | model error | 0.412 | 14/34 | 739 / 545 / 38312 | 145 s | $0.2925 | grand Ingridard Emil |
| 20260727_110415 | gen4b3_s1169 | 1 | high | model error | 0.706 | 24/34 | 739 / 409 / 47881 | 181 s | $0.3633 | n_children Emilard 1 |
| 20260727_110415 | gen4b3_s1169 | 2 | high | model error | 0.559 | 19/34 | 739 / 561 / 40003 | 182 s | $0.3053 | n_founders 16 |
| 20260727_110415 | gen4b3_s1206 | 0 | high | model error | 0.500 | 16/32 | 668 / 379 / 38918 | 178 s | $0.2957 | sametwo Anouk Piotrette |
| 20260727_110415 | gen4b3_s1206 | 1 | high | model error | 0.594 | 19/32 | 668 / 379 / 39750 | 184 s | $0.3020 | auncle Marcoov Olgael |
| 20260727_110415 | gen4b3_s1206 | 2 | high | model error | 0.781 | 25/32 | 668 / 389 / 54357 | 209 s | $0.4116 | auncle Marcoov Olgael |
| 20260727_134915 | gen4b3_s1002 | 0 | low | model error | 0.594 | 19/32 | 676 / 331 / 7881 | 46 s | $0.0626 | n_founders 16 |
| 20260727_134915 | gen4b3_s1002 | 1 | low | malformed answer | 0.438 | 14/32 | 676 / 400 / 4847 | 32 s | $0.0404 |  |
| 20260727_134915 | gen4b3_s1002 | 2 | low | malformed answer | 0.562 | 18/32 | 676 / 379 / 14923 | 76 s | $0.1158 |  |
| 20260727_135033 | gen4b3_s1002 | 0 | high | model error | 0.531 | 17/32 | 676 / 508 / 36062 | 159 s | $0.2753 | sametwo Darious Miraus |
| 20260727_135033 | gen4b3_s1002 | 1 | high | model error | 0.312 | 10/32 | 676 / 388 / 33267 | 151 s | $0.2534 | n_founders 16 |
| 20260727_135033 | gen4b3_s1002 | 2 | high | model error | 0.750 | 24/32 | 676 / 508 / 33333 | 147 s | $0.2548 | either Miraette Miraus Leonina |
| 20260727_163845 | gen4b3_s1002 | 0 | medium | model error | 0.531 | 17/32 | 676 / 314 / 28971 | 143 s | $0.2207 | n_founders 16 |
| 20260727_164242 | gen4b3_s1002 | 0 | minimal | model error | 0.344 | 11/32 | 676 / 540 / None | 5 s | $0.0051 | either Rafaelov Karlia Norako |
| 20260727_164306 | gen4b3_s1002 | 0 | minimal | malformed answer | 0.250 | 8/32 | 676 / 372 / None | 4 s | $0.0038 |  |
| 20260727_164306 | gen4b3_s1002 | 1 | minimal | malformed answer | 0.312 | 10/32 | 676 / 512 / None | 6 s | $0.0049 |  |
| 20260727_164306 | gen4b3_s1002 | 2 | minimal | model error | 0.344 | 11/32 | 676 / 509 / None | 6 s | $0.0048 | n_children Dariosen 1 |
| 20260727_164306 | gen4b3_s1006 | 0 | minimal | model error | 0.382 | 13/34 | 860 / 526 / None | 5 s | $0.0052 | n_children Elsaov 4 |
| 20260727_164306 | gen4b3_s1006 | 1 | minimal | model error | 0.294 | 10/34 | 860 / 526 / None | 5 s | $0.0052 | n_children Elsaov 4 |
| 20260727_164306 | gen4b3_s1006 | 2 | minimal | model error | 0.206 | 7/34 | 860 / 387 / None | 3 s | $0.0042 | n_children Piotrette 3 |
| 20260727_164306 | gen4b3_s1015 | 0 | minimal | model error | 0.406 | 13/32 | 714 / 523 / None | 3 s | $0.0050 | auncle Felixko Gustavko |
| 20260727_164306 | gen4b3_s1015 | 1 | minimal | model error | 0.188 | 6/32 | 714 / 524 / None | 3 s | $0.0050 | either Olgaard Antonus Sofiael |
| 20260727_164306 | gen4b3_s1015 | 2 | minimal | malformed answer | 0.250 | 8/32 | 714 / 537 / None | 3 s | $0.0051 |  |
| 20260727_164306 | gen4b3_s1027 | 0 | minimal | model error | 0.219 | 7/32 | 661 / 530 / None | 3 s | $0.0050 | n_children Ottosen 2 |
| 20260727_164306 | gen4b3_s1027 | 1 | minimal | model error | 0.250 | 8/32 | 661 / 466 / None | 2 s | $0.0045 | sametwo Freyaina Noraard |
| 20260727_164306 | gen4b3_s1027 | 2 | minimal | model error | 0.250 | 8/32 | 661 / 483 / None | 2 s | $0.0046 | n_children Anouksen 3 |
| 20260727_164306 | gen4b3_s1031 | 0 | minimal | model error | 0.353 | 12/34 | 722 / 511 / None | 3 s | $0.0049 | n_children Halimaina 2 |
| 20260727_164306 | gen4b3_s1031 | 1 | minimal | model error | 0.382 | 13/34 | 722 / 538 / None | 3 s | $0.0051 | n_children Halimaina 2 |
| 20260727_164306 | gen4b3_s1031 | 2 | minimal | model error | 0.324 | 11/34 | 722 / 560 / None | 3 s | $0.0053 | n_children Halimaina 2 |
| 20260727_164306 | gen4b3_s1039 | 0 | minimal | model error | 0.294 | 10/34 | 764 / 559 / None | 4 s | $0.0053 | n_children Coraard 1 |
| 20260727_164306 | gen4b3_s1039 | 1 | minimal | model error | 0.324 | 11/34 | 764 / 526 / None | 3 s | $0.0051 | n_children Petraov 4 |
| 20260727_164306 | gen4b3_s1039 | 2 | minimal | model error | 0.353 | 12/34 | 764 / 557 / None | 4 s | $0.0053 | n_children Petraov 4 |
| 20260727_164306 | gen4b3_s1040 | 0 | minimal | model error | 0.412 | 14/34 | 746 / 531 / None | 3 s | $0.0051 | auncle Gretael Mirako |
| 20260727_164306 | gen4b3_s1040 | 1 | minimal | model error | 0.265 | 9/34 | 746 / 513 / None | 4 s | $0.0050 | auncle Gretael Mirako |
| 20260727_164306 | gen4b3_s1040 | 2 | minimal | model error | 0.265 | 9/34 | 746 / 549 / None | 3 s | $0.0052 | auncle Ottoel Nora |
| 20260727_164306 | gen4b3_s1104 | 0 | minimal | malformed answer | 0.235 | 8/34 | 744 / 537 / None | 3 s | $0.0051 |  |
| 20260727_164306 | gen4b3_s1104 | 1 | minimal | model error | 0.294 | 10/34 | 744 / 575 / None | 3 s | $0.0054 | n_children Halimaette 2 |
| 20260727_164306 | gen4b3_s1104 | 2 | minimal | model error | 0.265 | 9/34 | 744 / 613 / None | 3 s | $0.0057 | n_children Halimaette 2 |
| 20260727_164306 | gen4b3_s1106 | 0 | minimal | model error | 0.375 | 12/32 | 719 / 483 / None | 2 s | $0.0047 | n_children Hugosen 1 |
| 20260727_164306 | gen4b3_s1106 | 1 | minimal | model error | 0.281 | 9/32 | 719 / 532 / None | 3 s | $0.0051 | n_children Hugosen 1 |
| 20260727_164306 | gen4b3_s1106 | 2 | minimal | model error | 0.438 | 14/32 | 719 / 516 / None | 3 s | $0.0049 | childless Viktorsen |
| 20260727_164306 | gen4b3_s1112 | 0 | minimal | model error | 0.281 | 9/32 | 709 / 521 / None | 3 s | $0.0050 | sib Marcoel Tomas |
| 20260727_164306 | gen4b3_s1112 | 1 | minimal | model error | 0.125 | 4/32 | 709 / 541 / None | 3 s | $0.0051 | sib Marcoel Tomas |
| 20260727_164306 | gen4b3_s1112 | 2 | minimal | model error | 0.250 | 8/32 | 709 / 585 / None | 3 s | $0.0055 | sib Marcoel Tomas |
| 20260727_164306 | gen4b3_s1114 | 0 | minimal | model error | 0.312 | 10/32 | 751 / 453 / None | 3 s | $0.0045 | sib Anoukina Gustavina |
| 20260727_164306 | gen4b3_s1114 | 1 | minimal | model error | 0.438 | 14/32 | 751 / 455 / None | 2 s | $0.0045 | sib Anoukina Gustavina |
| 20260727_164306 | gen4b3_s1114 | 2 | minimal | model error | 0.250 | 8/32 | 751 / 457 / None | 3 s | $0.0046 | sib Anoukina Gustavina |
| 20260727_164306 | gen4b3_s1138 | 0 | minimal | model error | 0.333 | 10/30 | 659 / 374 / None | 2 s | $0.0038 | grand Emilard Felixina |
| 20260727_164306 | gen4b3_s1138 | 1 | minimal | model error | 0.400 | 12/30 | 659 / 405 / None | 3 s | $0.0040 | n_children Ingrid 2 |
| 20260727_164306 | gen4b3_s1138 | 2 | minimal | model error | 0.233 | 7/30 | 659 / 389 / None | 3 s | $0.0039 | either Piotria Anouk Miraard |
| 20260727_164306 | gen4b3_s1142 | 0 | minimal | model error | 0.125 | 4/32 | 679 / 578 / None | 4 s | $0.0054 | n_children Freyael 1 |
| 20260727_164306 | gen4b3_s1142 | 1 | minimal | model error | 0.219 | 7/32 | 679 / 561 / None | 3 s | $0.0052 | n_children Freyael 1 |
| 20260727_164306 | gen4b3_s1142 | 2 | minimal | model error | 0.188 | 6/32 | 679 / 543 / None | 3 s | $0.0051 | grand Antonard Lena |
| 20260727_164306 | gen4b3_s1144 | 0 | minimal | model error | 0.400 | 12/30 | 723 / 378 / None | 3 s | $0.0039 | n_children Halima 1 |
| 20260727_164306 | gen4b3_s1144 | 1 | minimal | model error | 0.267 | 8/30 | 723 / 393 / None | 2 s | $0.0040 | n_children Halima 1 |
| 20260727_164306 | gen4b3_s1144 | 2 | minimal | model error | 0.067 | 2/30 | 723 / 393 / None | 3 s | $0.0040 | n_children Halima 1 |
| 20260727_164306 | gen4b3_s1146 | 0 | minimal | model error | 0.333 | 10/30 | 812 / 492 / None | 2 s | $0.0049 | n_children Emilina 2 |
| 20260727_164306 | gen4b3_s1146 | 1 | minimal | model error | 0.200 | 6/30 | 812 / 461 / None | 2 s | $0.0047 | n_children Emilina 2 |
| 20260727_164306 | gen4b3_s1146 | 2 | minimal | model error | 0.400 | 12/30 | 812 / 473 / None | 3 s | $0.0048 | n_children Emilina 2 |
| 20260727_164306 | gen4b3_s1149 | 0 | minimal | model error | 0.300 | 9/30 | 680 / 506 / None | 3 s | $0.0048 | either Sofiaia Dario Leonette |
| 20260727_164306 | gen4b3_s1149 | 1 | minimal | model error | 0.100 | 3/30 | 680 / 485 / None | 2 s | $0.0047 | n_children Coraard 2 |
| 20260727_164306 | gen4b3_s1149 | 2 | minimal | model error | 0.067 | 2/30 | 680 / 517 / None | 3 s | $0.0049 | auncle Cyrusel Coraard |
| 20260727_164306 | gen4b3_s1165 | 0 | minimal | model error | 0.094 | 3/32 | 958 / 577 / None | 3 s | $0.0058 | n_children Halimaette 2 |
| 20260727_164306 | gen4b3_s1165 | 1 | minimal | model error | 0.125 | 4/32 | 958 / 588 / None | 3 s | $0.0058 | n_children Halimaette 2 |
| 20260727_164306 | gen4b3_s1165 | 2 | minimal | model error | 0.188 | 6/32 | 958 / 577 / None | 3 s | $0.0058 | n_children Rafaelsen 3 |
| 20260727_164306 | gen4b3_s1166 | 0 | minimal | model error | 0.235 | 8/34 | 965 / 503 / None | 3 s | $0.0052 | grand Petra Veraus |
| 20260727_164306 | gen4b3_s1166 | 1 | minimal | model error | 0.235 | 8/34 | 965 / 620 / None | 3 s | $0.0061 | grand Petra Veraus |
| 20260727_164306 | gen4b3_s1166 | 2 | minimal | model error | 0.176 | 6/34 | 965 / 623 / None | 3 s | $0.0061 | grand Petra Veraus |
| 20260727_164306 | gen4b3_s1169 | 0 | minimal | model error | 0.294 | 10/34 | 739 / 513 / None | 3 s | $0.0050 | either Junoia Delphinesen Ottous |
| 20260727_164306 | gen4b3_s1169 | 1 | minimal | model error | 0.471 | 16/34 | 739 / 562 / None | 3 s | $0.0053 | grand Ingridard Emil |
| 20260727_164306 | gen4b3_s1169 | 2 | minimal | model error | 0.294 | 10/34 | 739 / 576 / None | 3 s | $0.0054 | grand Ingridard Emil |
| 20260727_164306 | gen4b3_s1206 | 0 | minimal | model error | 0.312 | 10/32 | 668 / 381 / None | 3 s | $0.0039 | n_children Gretaia 4 |
| 20260727_164306 | gen4b3_s1206 | 1 | minimal | model error | 0.375 | 12/32 | 668 / 476 / None | 3 s | $0.0046 | n_children Gretaia 4 |
| 20260727_164306 | gen4b3_s1206 | 2 | minimal | model error | 0.312 | 10/32 | 668 / 383 / None | 3 s | $0.0039 | n_children Svenko 2 |
| 20260727_164345 | gen4b3_s1002 | 0 | low | model error | 0.531 | 17/32 | 676 / 305 / 26667 | 111 s | $0.2033 | n_children Norako 3 |
| 20260727_164345 | gen4b3_s1002 | 1 | low | model error | 0.438 | 14/32 | 676 / 390 / 4148 | 27 s | $0.0350 | n_children Dariosen 1 |
| 20260727_164345 | gen4b3_s1002 | 2 | low | model error | 0.562 | 18/32 | 676 / 306 / 3057 | 19 s | $0.0262 | grand Irisia Antonus |
| 20260727_164345 | gen4b3_s1006 | 0 | low | model error | 0.294 | 10/34 | 860 / 312 / 1731 | 15 s | $0.0166 | n_children Piotrette 3 |
| 20260727_164345 | gen4b3_s1006 | 1 | low | model error | 0.441 | 15/34 | 860 / 369 / 4576 | 28 s | $0.0384 | n_children Elsaov 4 |
| 20260727_164345 | gen4b3_s1006 | 2 | low | model error | 0.353 | 12/34 | 860 / 391 / 11229 | 58 s | $0.0884 | n_children Olgaette 3 |
| 20260727_164345 | gen4b3_s1015 | 0 | low | model error | 0.281 | 9/32 | 714 / 374 / 20257 | 87 s | $0.1558 | auncle Olgako Delphineia |
| 20260727_164345 | gen4b3_s1015 | 1 | low | model error | 0.406 | 13/32 | 714 / 393 / 25982 | 123 s | $0.1989 | n_children Biancaia 3 |
| 20260727_164345 | gen4b3_s1015 | 2 | low | malformed answer | 0.250 | 8/32 | 714 / 535 / 476 | 8 s | $0.0087 |  |
| 20260727_164345 | gen4b3_s1027 | 0 | low | model error | 0.250 | 8/32 | 661 / 291 / 26149 | 128 s | $0.1993 | n_children Ottosen 2 |
| 20260727_164345 | gen4b3_s1027 | 1 | low | malformed answer | 0.312 | 10/32 | 661 / 561 / 1336 | 11 s | $0.0152 |  |
| 20260727_164345 | gen4b3_s1027 | 2 | low | model error | 0.219 | 7/32 | 661 / 499 / 761 | 8 s | $0.0104 | n_children Anouksen 3 |
| 20260727_164345 | gen4b3_s1031 | 0 | low | model error | 0.265 | 9/34 | 722 / 369 / 20999 | 104 s | $0.1613 | sib Ingridia Ingridko |
| 20260727_164345 | gen4b3_s1031 | 1 | low | model error | 0.471 | 16/34 | 722 / 376 / 18222 | 91 s | $0.1406 | sib Ingridia Ingridko |
| 20260727_164345 | gen4b3_s1031 | 2 | low | model error | 0.412 | 14/34 | 722 / 305 / 2680 | 18 s | $0.0235 | n_children Halimaina 2 |
| 20260727_164345 | gen4b3_s1039 | 0 | low | malformed answer | 0.382 | 13/34 | 764 / 391 / 3029 | 18 s | $0.0268 |  |
| 20260727_164345 | gen4b3_s1039 | 1 | low | model error | 0.353 | 12/34 | 764 / 390 / 6505 | 36 s | $0.0529 | n_children Petraov 4 |
| 20260727_164345 | gen4b3_s1039 | 2 | low | model error | 0.471 | 16/34 | 764 / 403 / 5693 | 32 s | $0.0469 | n_children Coraard 1 |
| 20260727_164345 | gen4b3_s1040 | 0 | low | model error | 0.500 | 17/34 | 746 / 531 / 31595 | 150 s | $0.2421 | auncle Ottoel Nora |
| 20260727_164345 | gen4b3_s1040 | 1 | low | ok | 1.000 | 34/34 | 746 / 534 / 13205 | 69 s | $0.1042 |  |
| 20260727_164345 | gen4b3_s1040 | 2 | low | model error | 0.382 | 13/34 | 746 / 530 / None | 3 s | $0.0051 | childless Felixov |
| 20260727_164345 | gen4b3_s1104 | 0 | low | model error | 0.235 | 8/34 | 744 / 346 / 35 | 4 s | $0.0040 | n_children Halimaette 2 |
| 20260727_164345 | gen4b3_s1104 | 1 | low | model error | 0.235 | 8/34 | 744 / 463 / None | 3 s | $0.0046 | n_children Halimaette 2 |
| 20260727_164345 | gen4b3_s1104 | 2 | low | malformed answer | 0.324 | 11/34 | 744 / 556 / 3079 | 20 s | $0.0284 |  |
| 20260727_164345 | gen4b3_s1106 | 0 | low | model error | 0.312 | 10/32 | 719 / 310 / 10311 | 56 s | $0.0807 | n_children Nadiaov 3 |
| 20260727_164345 | gen4b3_s1106 | 1 | low | model error | 0.375 | 12/32 | 719 / 319 / 5060 | 25 s | $0.0414 | n_children Hugosen 1 |
| 20260727_164345 | gen4b3_s1106 | 2 | low | model error | 0.406 | 13/32 | 719 / 359 / 3028 | 20 s | $0.0265 | n_children Nadiaov 3 |
| 20260727_164345 | gen4b3_s1112 | 0 | low | model error | 0.500 | 16/32 | 709 / 520 / 4740 | 30 s | $0.0405 | sib Marcoel Tomas |
| 20260727_164345 | gen4b3_s1112 | 1 | low | model error | 0.312 | 10/32 | 709 / 565 / None | 3 s | $0.0053 | sib Marcoel Tomas |
| 20260727_164345 | gen4b3_s1112 | 2 | low | model error | 0.344 | 11/32 | 709 / 536 / None | 3 s | $0.0051 | n_children Darioel 3 |
| 20260727_164345 | gen4b3_s1114 | 0 | low | model error | 0.531 | 17/32 | 751 / 392 / 10151 | 53 s | $0.0802 | auncle Miraard Veraov |
| 20260727_164345 | gen4b3_s1114 | 1 | low | model error | 0.188 | 6/32 | 751 / 355 / None | 2 s | $0.0038 | either Felixard Biancaov Gustavina |
| 20260727_164345 | gen4b3_s1114 | 2 | low | model error | 0.594 | 19/32 | 751 / 380 / 20942 | 92 s | $0.1610 | auncle Biancaov Ottoel |
| 20260727_164345 | gen4b3_s1138 | 0 | low | model error | 0.567 | 17/30 | 659 / 378 / 3240 | 21 s | $0.0281 | either Lena Vera Piotria |
| 20260727_164345 | gen4b3_s1138 | 1 | low | model error | 0.000 | 0/30 | 659 / 246 / None | 2 s | $0.0028 | either Piotria Anouk Miraard |
| 20260727_164345 | gen4b3_s1138 | 2 | low | model error | 0.467 | 14/30 | 659 / 351 / 4362 | 24 s | $0.0363 | sametwo Antonko Hugous |
| 20260727_164345 | gen4b3_s1142 | 0 | low | model error | 0.250 | 8/32 | 679 / 304 / 2221 | 16 s | $0.0200 | n_children Freyael 1 |
| 20260727_164345 | gen4b3_s1142 | 1 | low | model error | 0.375 | 12/32 | 679 / 500 / 824 | 9 s | $0.0109 | n_children Freyael 1 |
| 20260727_164345 | gen4b3_s1142 | 2 | low | model error | 0.281 | 9/32 | 679 / 314 / 3226 | 19 s | $0.0276 | n_children Freyael 1 |
| 20260727_164345 | gen4b3_s1144 | 0 | low | model error | 0.333 | 10/30 | 723 / 354 / 18786 | 92 s | $0.1446 | sib Brunoko Felixov |
| 20260727_164345 | gen4b3_s1144 | 1 | low | model error | 0.400 | 12/30 | 723 / 369 / 7518 | 40 s | $0.0602 | n_children Freyako 3 |
| 20260727_164345 | gen4b3_s1144 | 2 | low | model error | 0.467 | 14/30 | 723 / 352 / 28636 | 138 s | $0.2185 | sametwo Anton Halimaette |
| 20260727_164345 | gen4b3_s1146 | 0 | low | model error | 0.500 | 15/30 | 812 / 357 / 28818 | 124 s | $0.2200 | auncle Gretako Coraard |
| 20260727_164345 | gen4b3_s1146 | 1 | low | model error | 0.300 | 9/30 | 812 / 461 / 5265 | 30 s | $0.0442 | n_children Emilina 2 |
| 20260727_164345 | gen4b3_s1146 | 2 | low | model error | 0.633 | 19/30 | 812 / 369 / 32706 | 155 s | $0.2493 | n_founders 15 |
| 20260727_164345 | gen4b3_s1149 | 0 | low | model error | 0.333 | 10/30 | 680 / 353 / 20501 | 85 s | $0.1574 | auncle Cyrusel Coraard |
| 20260727_164345 | gen4b3_s1149 | 1 | low | model error | 0.433 | 13/30 | 680 / 278 / 17818 | 78 s | $0.1367 | n_children Coraard 2 |
| 20260727_164345 | gen4b3_s1149 | 2 | low | model error | 0.800 | 24/30 | 680 / 361 / 29340 | 142 s | $0.2238 | n_founders 14 |
| 20260727_164345 | gen4b3_s1165 | 0 | low | model error | 0.875 | 28/32 | 958 / 383 / 16891 | 86 s | $0.1310 | n_children Felixard 2 |
| 20260727_164345 | gen4b3_s1165 | 1 | low | model error | 0.781 | 25/32 | 958 / 384 / 18096 | 78 s | $0.1400 | n_children Arloia 1 |
| 20260727_164345 | gen4b3_s1165 | 2 | low | model error | 0.844 | 27/32 | 958 / 318 / 23442 | 114 s | $0.1796 | n_founders 16 |
| 20260727_164345 | gen4b3_s1166 | 0 | low | malformed answer | 0.706 | 24/34 | 965 / 393 / 23244 | 116 s | $0.1787 |  |
| 20260727_164345 | gen4b3_s1166 | 1 | low | malformed answer | 0.559 | 19/34 | 965 / 525 / 6573 | 34 s | $0.0547 |  |
| 20260727_164345 | gen4b3_s1166 | 2 | low | model error | 0.765 | 26/34 | 965 / 380 / 19891 | 87 s | $0.1535 | half Ivanette Karlsen |
| 20260727_164345 | gen4b3_s1169 | 0 | low | model error | 0.588 | 20/34 | 739 / 444 / 19169 | 85 s | $0.1482 | n_founders 16 |
| 20260727_164345 | gen4b3_s1169 | 1 | low | malformed answer | 0.706 | 24/34 | 739 / 407 / 5395 | 27 s | $0.0446 |  |
| 20260727_164345 | gen4b3_s1169 | 2 | low | model error | 0.529 | 18/34 | 739 / 337 / 27713 | 132 s | $0.2115 | n_children Elsaov 4 |
| 20260727_164345 | gen4b3_s1206 | 0 | low | model error | 0.500 | 16/32 | 668 / 402 / 5929 | 30 s | $0.0485 | n_children Svenko 2 |
| 20260727_164345 | gen4b3_s1206 | 1 | low | model error | 0.281 | 9/32 | 668 / 387 / 22070 | 108 s | $0.1694 | n_children Gretaia 4 |
| 20260727_164345 | gen4b3_s1206 | 2 | low | model error | 0.344 | 11/32 | 668 / 380 / 22130 | 110 s | $0.1698 | n_children Gretaia 4 |
| 20260727_165554 | gen4b3_s1002 | 0 | medium | model error | 0.594 | 19/32 | 676 / 379 / 31827 | 151 s | $0.2426 | sametwo Biancaette Emilsen |
| 20260727_165554 | gen4b3_s1002 | 1 | medium | model error | 0.312 | 10/32 | 676 / 379 / 25144 | 106 s | $0.1924 | grand Leonina Elsaus |
| 20260727_165554 | gen4b3_s1002 | 2 | medium | model error | 0.438 | 14/32 | 676 / 508 / 34654 | 141 s | $0.2647 | n_children Dariosen 1 |
| 20260727_165554 | gen4b3_s1006 | 0 | medium | model error | 0.382 | 13/34 | 860 / 382 / 29316 | 144 s | $0.2240 | n_children Elsaov 4 |
| 20260727_165554 | gen4b3_s1006 | 1 | medium | model error | 0.588 | 20/34 | 860 / 367 / 42829 | 170 s | $0.3253 | n_children Elsaov 4 |
| 20260727_165554 | gen4b3_s1006 | 2 | medium | model error | 0.618 | 21/34 | 860 / 368 / 26994 | 130 s | $0.2065 | n_children Elsaov 4 |
| 20260727_165554 | gen4b3_s1015 | 0 | medium | model error | 0.500 | 16/32 | 714 / 385 / 31921 | 134 s | $0.2434 | auncle Felixko Gustavko |
| 20260727_165554 | gen4b3_s1015 | 1 | medium | model error | 0.344 | 11/32 | 714 / 386 / 32864 | 132 s | $0.2504 | auncle Felixko Gustavko |
| 20260727_165554 | gen4b3_s1015 | 2 | medium | model error | 0.594 | 19/32 | 714 / 505 / 37106 | 169 s | $0.2832 | auncle Felixko Gustavko |
| 20260727_165554 | gen4b3_s1027 | 0 | medium | model error | 0.625 | 20/32 | 661 / 355 / 28689 | 118 s | $0.2188 | n_children Anouksen 3 |
| 20260727_165554 | gen4b3_s1027 | 1 | medium | model error | 0.344 | 11/32 | 661 / 354 / 35088 | 162 s | $0.2668 | n_children Anouksen 3 |
| 20260727_165554 | gen4b3_s1027 | 2 | medium | model error | 0.406 | 13/32 | 661 / 482 / 16498 | 74 s | $0.1283 | n_children Anouksen 3 |
| 20260727_165554 | gen4b3_s1031 | 0 | medium | model error | 0.294 | 10/34 | 722 / 371 / 28968 | 122 s | $0.2211 | sib Ingridia Ingridko |
| 20260727_165554 | gen4b3_s1031 | 1 | medium | model error | 0.559 | 19/34 | 722 / 510 / 32425 | 134 s | $0.2481 | grand Biancaus Ottoette |
| 20260727_165554 | gen4b3_s1031 | 2 | medium | model error | 0.559 | 19/34 | 722 / 377 / 34313 | 157 s | $0.2613 | sib Ingridia Ingridko |
| 20260727_165554 | gen4b3_s1039 | 0 | medium | model error | 0.353 | 12/34 | 764 / 309 / 32759 | 134 s | $0.2492 | either Emilia Leonov Nadiaus |
| 20260727_165554 | gen4b3_s1039 | 1 | medium | model error | 0.324 | 11/34 | 764 / 383 / 28220 | 137 s | $0.2157 | n_children Coraard 1 |
| 20260727_165554 | gen4b3_s1039 | 2 | medium | model error | 0.471 | 16/34 | 764 / 376 / 28233 | 130 s | $0.2157 | either Ottoov Elsaia Petrako |
| 20260727_165554 | gen4b3_s1040 | 0 | medium | model error | 0.618 | 21/34 | 746 / 531 / 23240 | 112 s | $0.1794 | grand Petraov Coraette |
| 20260727_165554 | gen4b3_s1040 | 1 | medium | model error | 0.588 | 20/34 | 746 / 534 / 29537 | 124 s | $0.2267 | either Arloia Sofiael Irisov |
| 20260727_165554 | gen4b3_s1040 | 2 | medium | model error | 0.529 | 18/34 | 746 / 531 / 17140 | 73 s | $0.1337 | grand Petraov Coraette |
| 20260727_165554 | gen4b3_s1104 | 0 | medium | model error | 0.441 | 15/34 | 744 / 388 / 30059 | 143 s | $0.2295 | grand Freyaus Ottoette |
| 20260727_165554 | gen4b3_s1104 | 1 | medium | model error | 0.471 | 16/34 | 744 / 390 / 44248 | 199 s | $0.3359 | grand Freyaus Ottoette |
| 20260727_165554 | gen4b3_s1104 | 2 | medium | model error | 0.765 | 26/34 | 744 / 522 / 30141 | 146 s | $0.2311 | grand Freyaus Ottoette |
| 20260727_165554 | gen4b3_s1106 | 0 | medium | model error | 0.500 | 16/32 | 719 / 355 / 17813 | 86 s | $0.1373 | sametwo Nils Sofiaina |
| 20260727_165554 | gen4b3_s1106 | 1 | medium | model error | 0.500 | 16/32 | 719 / 483 / 39520 | 158 s | $0.3011 | either Felixina Nilsov Marcoette |
| 20260727_165554 | gen4b3_s1106 | 2 | medium | model error | 0.531 | 17/32 | 719 / 499 / 31395 | 145 s | $0.2403 | n_children Nadiaov 3 |
| 20260727_165554 | gen4b3_s1112 | 0 | medium | model error | 0.562 | 18/32 | 709 / 503 / 35001 | 160 s | $0.2673 | grand Marcoard Biancasen |
| 20260727_165554 | gen4b3_s1112 | 1 | medium | model error | 0.406 | 13/32 | 709 / 315 / 34846 | 160 s | $0.2648 | auncle Marcoel Nadiaov |
| 20260727_165554 | gen4b3_s1112 | 2 | medium | model error | 0.406 | 13/32 | 709 / 376 / 31457 | 149 s | $0.2398 | n_children Delphinesen 3 |
| 20260727_165554 | gen4b3_s1114 | 0 | medium | model error | 0.562 | 18/32 | 751 / 391 / 22474 | 106 s | $0.1726 | auncle Miraard Veraov |
| 20260727_165554 | gen4b3_s1114 | 1 | medium | model error | 0.750 | 24/32 | 751 / 388 / 20545 | 96 s | $0.1581 | auncle Miraard Veraov |
| 20260727_165554 | gen4b3_s1114 | 2 | medium | model error | 0.469 | 15/32 | 751 / 392 / 19890 | 95 s | $0.1532 | auncle Miraard Veraov |
| 20260727_165554 | gen4b3_s1138 | 0 | medium | model error | 0.700 | 21/30 | 659 / 362 / 32133 | 136 s | $0.2447 | grand Tomasel Emilina |
| 20260727_165554 | gen4b3_s1138 | 1 | medium | model error | 0.733 | 22/30 | 659 / 368 / 27759 | 134 s | $0.2119 | n_founders 16 |
| 20260727_165554 | gen4b3_s1138 | 2 | medium | model error | 0.767 | 23/30 | 659 / 360 / 28428 | 138 s | $0.2169 | n_children Ingrid 2 |
| 20260727_165554 | gen4b3_s1142 | 0 | medium | model error | 0.562 | 18/32 | 679 / 383 / 31140 | 149 s | $0.2374 | n_children Antonard 4 |
| 20260727_165554 | gen4b3_s1142 | 1 | medium | model error | 0.406 | 13/32 | 679 / 513 / 55845 | 253 s | $0.4237 | grand Iris Gretael |
| 20260727_165554 | gen4b3_s1142 | 2 | medium | model error | 0.344 | 11/32 | 679 / 372 / 26933 | 116 s | $0.2058 | grand Iris Miraina |
| 20260727_165554 | gen4b3_s1144 | 0 | medium | malformed answer | 0.400 | 12/30 | 723 / 354 / 38912 | 157 s | $0.2956 |  |
| 20260727_165554 | gen4b3_s1144 | 1 | medium | model error | 0.200 | 6/30 | 723 / 348 / 27840 | 135 s | $0.2125 | n_children Otto 3 |
| 20260727_165554 | gen4b3_s1144 | 2 | medium | model error | 0.667 | 20/30 | 723 / 357 / 26691 | 109 s | $0.2039 | n_children Brunoko 3 |
| 20260727_165554 | gen4b3_s1146 | 0 | medium | model error | 0.500 | 15/30 | 812 / 358 / 37035 | 169 s | $0.2817 | n_children Emilina 2 |
| 20260727_165554 | gen4b3_s1146 | 1 | medium | model error | 0.700 | 21/30 | 812 / 366 / 31497 | 137 s | $0.2402 | n_children Emilina 2 |
| 20260727_165554 | gen4b3_s1146 | 2 | medium | model error | 0.767 | 23/30 | 812 / 364 / 32290 | 156 s | $0.2461 | auncle Gretako Coraard |
| 20260727_165554 | gen4b3_s1149 | 0 | medium | model error | 0.533 | 16/30 | 680 / 473 / 33842 | 155 s | $0.2584 | auncle Cyrusel Coraard |
| 20260727_165554 | gen4b3_s1149 | 1 | medium | model error | 0.467 | 14/30 | 680 / 354 / 28407 | 136 s | $0.2167 | auncle Cyrusel Coraard |
| 20260727_165554 | gen4b3_s1149 | 2 | medium | model error | 0.400 | 12/30 | 680 / 359 / 29870 | 144 s | $0.2277 | n_children Coraard 2 |
| 20260727_165554 | gen4b3_s1165 | 0 | medium | model error | 0.750 | 24/32 | 958 / 386 / 38215 | 179 s | $0.2909 | n_children Halimaette 2 |
| 20260727_165554 | gen4b3_s1165 | 1 | medium | model error | 0.688 | 22/32 | 958 / 319 / 35415 | 165 s | $0.2694 | n_children Rafaelsen 3 |
| 20260727_165554 | gen4b3_s1165 | 2 | medium | model error | 0.688 | 22/32 | 958 / 381 / 37020 | 168 s | $0.2819 | n_children Felixard 2 |
| 20260727_165554 | gen4b3_s1166 | 0 | medium | model error | 0.176 | 6/34 | 965 / 390 / 33871 | 160 s | $0.2584 | grand Petra Veraus |
| 20260727_165554 | gen4b3_s1166 | 1 | medium | model error | 0.235 | 8/34 | 965 / 372 / 24413 | 122 s | $0.1873 | grand Petra Veraus |
| 20260727_165554 | gen4b3_s1166 | 2 | medium | model error | 0.412 | 14/34 | 965 / 373 / 31516 | 148 s | $0.2406 | grand Hugous Marco |
| 20260727_165554 | gen4b3_s1169 | 0 | medium | model error | 0.618 | 21/34 | 739 / 544 / 38896 | 174 s | $0.2969 | auncle Viktorko Ingridette |
| 20260727_165554 | gen4b3_s1169 | 1 | medium | model error | 0.559 | 19/34 | 739 / 546 / 32091 | 152 s | $0.2459 | n_children Antonia 3 |
| 20260727_165554 | gen4b3_s1169 | 2 | medium | model error | 0.676 | 23/34 | 739 / 409 / 48677 | 215 s | $0.3693 | sib Emil Ingridette |
| 20260727_165554 | gen4b3_s1206 | 0 | medium | model error | 0.375 | 12/32 | 668 / 387 / 27786 | 132 s | $0.2123 | sib Freyasen Gretaia |
| 20260727_165554 | gen4b3_s1206 | 1 | medium | model error | 0.750 | 24/32 | 668 / 381 / 41175 | 166 s | $0.3127 | grand Freyasen Lucia |
| 20260727_165554 | gen4b3_s1206 | 2 | medium | model error | 0.719 | 23/32 | 668 / 390 / 36266 | 144 s | $0.2759 | auncle Marcoov Olgael |
| 20260727_172525 | gen4b3_s1002 | 0 | high | model error | 0.500 | 16/32 | 676 / 380 / 36311 | 147 s | $0.2762 | n_children Norako 3 |
| 20260727_172525 | gen4b3_s1002 | 1 | high | model error | 0.500 | 16/32 | 676 / 378 / 35032 | 159 s | $0.2666 | grand Leonina Elsaus |
| 20260727_172525 | gen4b3_s1002 | 2 | high | model error | 0.625 | 20/32 | 676 / 509 / 36725 | 170 s | $0.2803 | n_children Norako 3 |
| 20260727_172525 | gen4b3_s1006 | 0 | high | model error | 0.618 | 21/34 | 860 / 377 / 37848 | 152 s | $0.2880 | n_children Olgaette 3 |
| 20260727_172525 | gen4b3_s1006 | 1 | high | model error | 0.382 | 13/34 | 860 / 369 / 41726 | 161 s | $0.3170 | n_children Piotrette 3 |
| 20260727_172525 | gen4b3_s1006 | 2 | high | model error | 0.382 | 13/34 | 860 / 367 / 39078 | 151 s | $0.2971 | n_children Olgaette 3 |
| 20260727_172525 | gen4b3_s1015 | 0 | high | model error | 0.625 | 20/32 | 714 / 377 / 43701 | 192 s | $0.3317 | n_children Hugoina 2 |
| 20260727_172525 | gen4b3_s1015 | 1 | high | model error | 0.438 | 14/32 | 714 / 378 / 36820 | 145 s | $0.2801 | auncle Felixko Gustavko |
| 20260727_172525 | gen4b3_s1015 | 2 | high | model error | 0.625 | 20/32 | 714 / 508 / 37825 | 149 s | $0.2886 | auncle Felixko Gustavko |
| 20260727_172525 | gen4b3_s1027 | 0 | high | model error | 0.312 | 10/32 | 661 / 289 / 36960 | 167 s | $0.2804 | n_children Anouksen 3 |
| 20260727_172525 | gen4b3_s1027 | 1 | high | model error | 0.625 | 20/32 | 661 / 487 / 39504 | 181 s | $0.3009 | grand Anouk Sofiael |
| 20260727_172525 | gen4b3_s1027 | 2 | high | model error | 0.531 | 17/32 | 661 / 482 / 32254 | 150 s | $0.2465 | n_children Ottosen 2 |
| 20260727_172525 | gen4b3_s1031 | 0 | high | model error | 0.706 | 24/34 | 722 / 374 / 46693 | 196 s | $0.3541 | grand Biancaus Ottoette |
| 20260727_172525 | gen4b3_s1031 | 1 | high | model error | 0.529 | 18/34 | 722 / 375 / 41776 | 178 s | $0.3172 | sib Ingridia Ingridko |
| 20260727_172525 | gen4b3_s1031 | 2 | high | model error | 0.559 | 19/34 | 722 / 373 / 39117 | 164 s | $0.2973 | sib Ingridia Ingridko |
| 20260727_172525 | gen4b3_s1039 | 0 | high | model error | 0.441 | 15/34 | 764 / 375 / 32837 | 148 s | $0.2502 | n_children Petraov 4 |
| 20260727_172525 | gen4b3_s1039 | 1 | high | model error | 0.441 | 15/34 | 764 / 375 / 32272 | 149 s | $0.2460 | n_children Petraov 4 |
| 20260727_172525 | gen4b3_s1039 | 2 | high | model error | 0.500 | 17/34 | 764 / 375 / 39800 | 178 s | $0.3025 | auncle Halimasen Elsaia |
| 20260727_172525 | gen4b3_s1040 | 0 | high | model error | 0.765 | 26/34 | 746 / 535 / 36072 | 182 s | $0.2757 | grand Petraov Coraette |
| 20260727_172525 | gen4b3_s1040 | 1 | high | model error | 0.559 | 19/34 | 746 / 398 / 26618 | 117 s | $0.2037 | auncle Ottoel Nora |
| 20260727_172525 | gen4b3_s1040 | 2 | high | model error | 0.941 | 32/34 | 746 / 398 / 32118 | 155 s | $0.2450 | grand Viktorard Freyaette |
| 20260727_172525 | gen4b3_s1104 | 0 | high | model error | 0.588 | 20/34 | 744 / 527 / 37200 | 171 s | $0.2841 | grand Freyaus Ottoette |
| 20260727_172525 | gen4b3_s1104 | 1 | high | model error | 0.441 | 15/34 | 744 / 526 / 54534 | 248 s | $0.4141 | grand Freyaus Ottoette |
| 20260727_172525 | gen4b3_s1104 | 2 | high | model error | 0.706 | 24/34 | 744 / 326 / 44083 | 196 s | $0.3342 | grand Felixette Emilina |
| 20260727_172525 | gen4b3_s1106 | 0 | high | model error | 0.594 | 19/32 | 719 / 357 / 38318 | 172 s | $0.2911 | grand Marcoette Sofia |
| 20260727_172525 | gen4b3_s1106 | 1 | high | model error | 0.594 | 19/32 | 719 / 484 / 35395 | 197 s | $0.2702 | n_children Nadiael 3 |
| 20260727_172525 | gen4b3_s1106 | 2 | high | model error | 0.375 | 12/32 | 719 / 518 / 33300 | 152 s | $0.2547 | n_founders 13 |
| 20260727_172525 | gen4b3_s1112 | 0 | high | model error | 0.750 | 24/32 | 709 / 379 / 33541 | 152 s | $0.2555 | n_children Marcoard 3 |
| 20260727_172525 | gen4b3_s1112 | 1 | high | model error | 0.688 | 22/32 | 709 / 507 / 37599 | 166 s | $0.2869 | auncle Piotr Sofia |
| 20260727_172525 | gen4b3_s1112 | 2 | high | model error | 0.500 | 16/32 | 709 / 508 / 34293 | 152 s | $0.2621 | n_children Delphinesen 3 |
| 20260727_172525 | gen4b3_s1114 | 0 | high | ok | 1.000 | 32/32 | 751 / 521 / 15837 | 74 s | $0.1238 |  |
| 20260727_172525 | gen4b3_s1114 | 1 | high | model error | 0.469 | 15/32 | 751 / 393 / 29420 | 136 s | $0.2247 | auncle Miraard Veraov |
| 20260727_172525 | gen4b3_s1114 | 2 | high | model error | 0.406 | 13/32 | 751 / 317 / 36427 | 165 s | $0.2767 | auncle Biancaov Ottoel |
| 20260727_172525 | gen4b3_s1138 | 0 | high | model error | 0.533 | 16/30 | 659 / 361 / 33089 | 149 s | $0.2519 | n_children Dariosen 3 |
| 20260727_172525 | gen4b3_s1138 | 1 | high | model error | 0.700 | 21/30 | 659 / 360 / 35014 | 158 s | $0.2663 | auncle Gretaus Anouk |
| 20260727_172525 | gen4b3_s1138 | 2 | high | model error | 0.633 | 19/30 | 659 / 359 / 32588 | 148 s | $0.2481 | auncle Gretaus Anouk |
| 20260727_172525 | gen4b3_s1142 | 0 | high | model error | 0.312 | 10/32 | 679 / 367 / 37173 | 167 s | $0.2826 | sametwo Halimako Nilsov |
| 20260727_172525 | gen4b3_s1142 | 1 | high | model error | 0.562 | 18/32 | 679 / 496 / 48783 | 223 s | $0.3706 | grand Iris Miraina |
| 20260727_172525 | gen4b3_s1142 | 2 | high | model error | 0.438 | 14/32 | 679 / 308 / 45840 | 209 s | $0.3471 | grand Antonard Lena |
| 20260727_172525 | gen4b3_s1144 | 0 | high | model error | 0.367 | 11/30 | 723 / 373 / 38054 | 169 s | $0.2893 | n_children Otto 3 |
| 20260727_172525 | gen4b3_s1144 | 1 | high | model error | 0.733 | 22/30 | 723 / 354 / 46273 | 207 s | $0.3508 | n_children Freyako 3 |
| 20260727_172525 | gen4b3_s1144 | 2 | high | model error | 0.733 | 22/30 | 723 / 284 / 45474 | 204 s | $0.3443 | n_children Freyako 3 |
| 20260727_172525 | gen4b3_s1146 | 0 | high | model error | 0.600 | 18/30 | 812 / 358 / 39070 | 175 s | $0.2969 | n_children Emilina 2 |
| 20260727_172525 | gen4b3_s1146 | 1 | high | model error | 0.633 | 19/30 | 812 / 477 / 30467 | 137 s | $0.2333 | auncle Gretako Coraard |
| 20260727_172525 | gen4b3_s1146 | 2 | high | model error | 0.400 | 12/30 | 812 / 477 / 34117 | 182 s | $0.2607 | auncle Gretako Coraard |
| 20260727_172525 | gen4b3_s1149 | 0 | high | model error | 0.367 | 11/30 | 680 / 473 / 31203 | 144 s | $0.2386 | auncle Cyrusel Coraard |
| 20260727_172525 | gen4b3_s1149 | 1 | high | model error | 0.500 | 15/30 | 680 / 352 / 37977 | 172 s | $0.2885 | n_children Coraard 2 |
| 20260727_172525 | gen4b3_s1149 | 2 | high | model error | 0.433 | 13/30 | 680 / 471 / 35213 | 154 s | $0.2686 | auncle Cyrusel Coraard |
| 20260727_172525 | gen4b3_s1165 | 0 | high | model error | 0.688 | 22/32 | 958 / 393 / 50926 | 228 s | $0.3863 | n_founders 16 |
| 20260727_172525 | gen4b3_s1165 | 1 | high | model error | 0.875 | 28/32 | 958 / 390 / 44486 | 217 s | $0.3380 | n_founders 16 |
| 20260727_172525 | gen4b3_s1165 | 2 | high | ok | 1.000 | 32/32 | 958 / 383 / 21774 | 98 s | $0.1676 |  |
| 20260727_172525 | gen4b3_s1166 | 0 | high | model error | 0.647 | 22/34 | 965 / 388 / 44502 | 199 s | $0.3381 | either Olgasen Noraard Luciaina |
| 20260727_172525 | gen4b3_s1166 | 1 | high | model error | 0.265 | 9/34 | 965 / 389 / 41956 | 192 s | $0.3190 | grand Hugous Marco |
| 20260727_172525 | gen4b3_s1166 | 2 | high | model error | 0.324 | 11/34 | 965 / 404 / 40070 | 182 s | $0.3050 | n_children Leonia 2 |
| 20260727_172525 | gen4b3_s1169 | 0 | high | model error | 0.882 | 30/34 | 739 / 410 / 41367 | 180 s | $0.3144 | grand Ingridard Arloette |
| 20260727_172525 | gen4b3_s1169 | 1 | high | model error | 0.588 | 20/34 | 739 / 563 / 40319 | 178 s | $0.3077 | n_children Ingridard 3 |
| 20260727_172525 | gen4b3_s1169 | 2 | high | model error | 0.618 | 21/34 | 739 / 333 / 37513 | 169 s | $0.2850 | n_children Antonia 3 |
| 20260727_172525 | gen4b3_s1206 | 0 | high | model error | 0.688 | 22/32 | 668 / 383 / 34634 | 156 s | $0.2636 | grand Ingridko Svenko |
| 20260727_172525 | gen4b3_s1206 | 1 | high | model error | 0.406 | 13/32 | 668 / 386 / 32991 | 155 s | $0.2513 | auncle Marcoov Olgael |
| 20260727_172525 | gen4b3_s1206 | 2 | high | model error | 0.688 | 22/32 | 668 / 383 / 36734 | 167 s | $0.2794 | n_children Gretaia 4 |

## Reading notes

- **edge_accuracy** = correctly found parent-child edges / all edges in that instance's true tree (the denominator is per instance — 30–34 here — not a fixed 34). **identical** = exact match with the unique solution.
- **scored** = runs that produced a parsable tree, out of all runs. **identical** is always out of *all* runs: an unparsable answer did not solve the puzzle. The mean ± sd covers the scored runs only, so read it next to the delivery rate.
- Basis: aggregate rows average **runs**, not per-instance means. For a puzzle-weighted figure use the per-instance table in `comparison.md`.
- Verdicts: `ok` (identical) · `model error` (legal assignment, violates ≥1 clue) · `malformed answer` (illegal structure) · `BENCH BUG` (valid but ≠ reference → discard, benchmark bug).
- Reasoning tokens: Anthropic/OpenAI include them in output_tokens (shown as detail); Gemini bills them on top of output_tokens.
- Cost from the PRICING table in model_card.py: $1.5/M in, $7.5/M out.
