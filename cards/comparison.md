# Model comparison — mean edge_accuracy per instance

Generated 2026-09-02 18:42 UTC. First one table with every model side by side on the shared instance pool, then one section per campaign (tag). Apart from that first table, which states the campaign and reasoning parameter behind each column, campaigns are **not** pooled: they can differ in reasoning configuration and instance coverage. Per-model detail in `cards/<model>.md`.

## All models — the 20 shared instances

8 models, 20 instances, one column per model. Unlike every section below, this table **does** put different campaigns side by side — the only way to see all models at once.

⚠️ **The reasoning configuration is not identical across columns** (see the per-column basis below), and campaign `sweep36` measured that this setting moves `edge_accuracy` by up to +0.295 on a single model — comparable to the whole spread between models. So read differences between columns with different parameters as *configuration + model*, never as model alone. Columns sharing a parameter are directly comparable.

Basis of each column:

- `gemini-3.8-flash` — campaign `gen38`, parameter `{"thinking_level": "HIGH"}`, 60 runs
- `gemini-3.1-pro-preview` — campaign `study`, **parameter not recorded**, 60 runs
- `gemini-3.7-flash` — campaign `gen38`, parameter `{"thinking_level": "HIGH"}`, 60 runs
- `gemini-3.6-flash` — campaign `sweep36`, parameter `{"thinking_level": "HIGH"}`, 60 runs
- `gemini-3.5-flash` — campaign `study`, **parameter not recorded**, 60 runs
- `gemini-2.5-pro` — campaign `gen25`, parameter `{"thinking_budget": -1}`, 60 runs
- `gemini-2.5-flash` — campaign `gen25`, parameter `{"thinking_budget": -1}`, 60 runs
- `gemini-3.5-flash-lite` — campaign `study`, **parameter not recorded**, 60 runs

| instance | gemini-3.8-flash | gemini-3.1-pro-preview | gemini-3.7-flash | gemini-3.6-flash | gemini-3.5-flash | gemini-2.5-pro | gemini-2.5-flash | gemini-3.5-flash-lite |
|---|---|---|---|---|---|---|---|---|
| gen4b3_s1002 | 0.729 (n=3) | 0.791 (n=3) | 0.583 (n=3) | 0.542 (n=3) | 0.490 (n=3) | 0.427 (n=3) | 0.177 (n=3) | 0.271 (n=3) |
| gen4b3_s1006 | 0.598 (n=3) | 0.765 (n=3) | 0.627 (n=3) | 0.461 (n=3) | 0.402 (n=3) | 0.514 (n=2) | 0.353 (n=3) | 0.294 (n=2) |
| gen4b3_s1015 | 0.875 (n=3) | 0.792 (n=3) | 0.750 (n=3) | 0.563 (n=3) | 0.583 (n=3) | 0.406 (n=3) | 0.344 (n=3) | 0.386 (n=3) |
| gen4b3_s1027 | 0.698 (n=3) | 0.552 (n=3) | 0.666 (n=3) | 0.489 (n=3) | 0.365 (n=3) | 0.333 (n=3) | 0.208 (n=3) | 0.271 (n=3) |
| gen4b3_s1031 | 0.892 (n=3) | 0.520 (n=3) | 0.637 (n=3) | 0.598 (n=3) | 0.628 (n=3) | 0.471 (n=3) | 0.235 (n=3) | 0.514 (n=2) |
| gen4b3_s1039 | 0.490 (n=3) | 0.471 (n=3) | 0.510 (n=3) | 0.461 (n=3) | 0.490 (n=3) | 0.294 (n=3) | 0.392 (n=3) | 0.304 (n=3) |
| gen4b3_s1040 | 0.961 (n=3) | 0.706 (n=3) | 0.814 (n=3) | 0.755 (n=3) | 0.794 (n=3) | 0.480 (n=3) | 0.422 (n=3) | 0.324 (n=3) |
| gen4b3_s1104 | 1.000 (n=3) | 0.637 (n=3) | 0.647 (n=3) | 0.578 (n=3) | 0.814 (n=3) | 0.461 (n=3) | 0.304 (n=3) | 0.353 (n=3) |
| gen4b3_s1106 | 0.615 (n=3) | 0.542 (n=3) | 0.625 (n=3) | 0.521 (n=3) | 0.542 (n=3) | 0.458 (n=3) | 0.375 (n=3) | 0.385 (n=3) |
| gen4b3_s1112 | 0.917 (n=3) | 0.677 (n=3) | 0.636 (n=3) | 0.646 (n=3) | 0.479 (n=3) | 0.396 (n=3) | 0.219 (n=3) | 0.219 (n=2) |
| gen4b3_s1114 | 0.833 (n=3) | 0.625 (n=3) | 0.708 (n=3) | 0.625 (n=3) | 0.511 (n=3) | 0.531 (n=3) | 0.219 (n=3) | 0.302 (n=3) |
| gen4b3_s1138 | 0.817 (n=2) | 0.544 (n=3) | 0.622 (n=3) | 0.622 (n=3) | 0.500 (n=3) | 0.456 (n=3) | 0.300 (n=3) | 0.244 (n=3) |
| gen4b3_s1142 | 0.531 (n=3) | 0.479 (n=3) | 0.302 (n=3) | 0.437 (n=3) | 0.427 (n=3) | 0.333 (n=3) | 0.198 (n=3) | 0.156 (n=3) |
| gen4b3_s1144 | 0.833 (n=3) | 0.644 (n=3) | 0.422 (n=3) | 0.611 (n=3) | 0.533 (n=3) | 0.422 (n=3) | 0.200 (n=3) | 0.289 (n=3) |
| gen4b3_s1146 | 0.656 (n=3) | 0.633 (n=3) | 0.533 (n=3) | 0.544 (n=3) | 0.455 (n=3) | 0.400 (n=3) | 0.345 (n=3) | 0.167 (n=3) |
| gen4b3_s1149 | 0.656 (n=3) | 0.645 (n=3) | 0.467 (n=3) | 0.433 (n=3) | 0.356 (n=3) | 0.389 (n=3) | 0.311 (n=3) | 0.245 (n=3) |
| gen4b3_s1165 | 1.000 (n=3) | 0.948 (n=3) | 0.959 (n=3) | 0.854 (n=3) | 0.594 (n=3) | 0.552 (n=3) | 0.334 (n=3) | 0.260 (n=3) |
| gen4b3_s1166 | 0.892 (n=3) | 0.608 (n=3) | 0.598 (n=3) | 0.412 (n=3) | 0.588 (n=3) | 0.490 (n=3) | 0.265 (n=3) | 0.147 (n=3) |
| gen4b3_s1169 | 0.559 (n=3) | 0.598 (n=3) | 0.804 (n=3) | 0.696 (n=3) | 0.402 (n=3) | 0.647 (n=3) | 0.284 (n=3) | 0.323 (n=3) |
| gen4b3_s1206 | 0.948 (n=3) | 1.000 (n=3) | 0.958 (n=3) | 0.594 (n=3) | 0.604 (n=3) | 0.448 (n=3) | 0.354 (n=3) | 0.261 (n=3) |
| **mean of the cells above (± sd across instances)** | 0.775 ± 0.164 | 0.659 ± 0.142 | 0.643 ± 0.163 | 0.572 ± 0.113 | 0.528 ± 0.123 | 0.445 ± 0.082 | 0.292 ± 0.073 | 0.286 ± 0.086 |
| *exact solves, out of all runs* | 20/60 | 10/60 | 7/60 | 2/60 | 2/60 | 0/60 | 0/60 | 0/60 |
| *delivered (parsable answers)* | 59/60 | 60/60 | 60/60 | 60/60 | 60/60 | 59/60 | 60/60 | 57/60 |

## Campaign `baseline`

4 model(s), 1 instance(s). Reasoning parameter not recorded.

| instance | gemini-3.1-pro-preview | gemini-3.5-flash | gemini-3.5-flash-lite | gemini-3.6-flash |
|---|---|---|---|---|
| xl_reference | 0.606 (n=5) | 0.335 (n=5) | 0.235 (n=4) | 0.612 (n=5) |
| **mean of the cells above (± sd across instances)** | 0.606 | 0.335 | 0.235 | 0.612 |
| *for reference: mean ± sd over all scored runs* | 0.606 ± 0.142 | 0.335 ± 0.079 | 0.235 ± 0.041 | 0.612 ± 0.135 |

## Campaign `effortcheck`

1 model(s), 1 instance(s). Reasoning parameter: `{"thinking_level": "HIGH"}, {"thinking_level": "LOW"}`.

| instance | gemini-3.6-flash |
|---|---|
| gen4b3_s1002 | 0.531 (n=6) |
| **mean of the cells above (± sd across instances)** | 0.531 |
| *for reference: mean ± sd over all scored runs* | 0.531 ± 0.148 |

## Campaign `gen25`

2 model(s), 20 instance(s). Reasoning parameter: `{"thinking_budget": -1}`.

| instance | gemini-2.5-flash | gemini-2.5-pro |
|---|---|---|
| gen4b3_s1002 | 0.177 (n=3) | 0.427 (n=3) |
| gen4b3_s1006 | 0.353 (n=3) | 0.514 (n=2) |
| gen4b3_s1015 | 0.344 (n=3) | 0.406 (n=3) |
| gen4b3_s1027 | 0.208 (n=3) | 0.333 (n=3) |
| gen4b3_s1031 | 0.235 (n=3) | 0.471 (n=3) |
| gen4b3_s1039 | 0.392 (n=3) | 0.294 (n=3) |
| gen4b3_s1040 | 0.422 (n=3) | 0.480 (n=3) |
| gen4b3_s1104 | 0.304 (n=3) | 0.461 (n=3) |
| gen4b3_s1106 | 0.375 (n=3) | 0.458 (n=3) |
| gen4b3_s1112 | 0.219 (n=3) | 0.396 (n=3) |
| gen4b3_s1114 | 0.219 (n=3) | 0.531 (n=3) |
| gen4b3_s1138 | 0.300 (n=3) | 0.456 (n=3) |
| gen4b3_s1142 | 0.198 (n=3) | 0.333 (n=3) |
| gen4b3_s1144 | 0.200 (n=3) | 0.422 (n=3) |
| gen4b3_s1146 | 0.345 (n=3) | 0.400 (n=3) |
| gen4b3_s1149 | 0.311 (n=3) | 0.389 (n=3) |
| gen4b3_s1165 | 0.334 (n=3) | 0.552 (n=3) |
| gen4b3_s1166 | 0.265 (n=3) | 0.490 (n=3) |
| gen4b3_s1169 | 0.284 (n=3) | 0.647 (n=3) |
| gen4b3_s1206 | 0.354 (n=3) | 0.448 (n=3) |
| **mean of the cells above (± sd across instances)** | 0.292 ± 0.073 | 0.445 ± 0.082 |
| *for reference: mean ± sd over all scored runs* | 0.292 ± 0.118 | 0.444 ± 0.130 |

## Campaign `gen38`

2 model(s), 20 instance(s). Reasoning parameter: `{"thinking_level": "HIGH"}`.

| instance | gemini-3.7-flash | gemini-3.8-flash |
|---|---|---|
| gen4b3_s1002 | 0.583 (n=3) | 0.729 (n=3) |
| gen4b3_s1006 | 0.627 (n=3) | 0.598 (n=3) |
| gen4b3_s1015 | 0.750 (n=3) | 0.875 (n=3) |
| gen4b3_s1027 | 0.666 (n=3) | 0.698 (n=3) |
| gen4b3_s1031 | 0.637 (n=3) | 0.892 (n=3) |
| gen4b3_s1039 | 0.510 (n=3) | 0.490 (n=3) |
| gen4b3_s1040 | 0.814 (n=3) | 0.961 (n=3) |
| gen4b3_s1104 | 0.647 (n=3) | 1.000 (n=3) |
| gen4b3_s1106 | 0.625 (n=3) | 0.615 (n=3) |
| gen4b3_s1112 | 0.636 (n=3) | 0.917 (n=3) |
| gen4b3_s1114 | 0.708 (n=3) | 0.833 (n=3) |
| gen4b3_s1138 | 0.622 (n=3) | 0.817 (n=2) |
| gen4b3_s1142 | 0.302 (n=3) | 0.531 (n=3) |
| gen4b3_s1144 | 0.422 (n=3) | 0.833 (n=3) |
| gen4b3_s1146 | 0.533 (n=3) | 0.656 (n=3) |
| gen4b3_s1149 | 0.467 (n=3) | 0.656 (n=3) |
| gen4b3_s1165 | 0.959 (n=3) | 1.000 (n=3) |
| gen4b3_s1166 | 0.598 (n=3) | 0.892 (n=3) |
| gen4b3_s1169 | 0.804 (n=3) | 0.559 (n=3) |
| gen4b3_s1206 | 0.958 (n=3) | 0.948 (n=3) |
| **mean of the cells above (± sd across instances)** | 0.643 ± 0.163 | 0.775 ± 0.164 |
| *for reference: mean ± sd over all scored runs* | 0.643 ± 0.202 | 0.774 ± 0.215 |

## Campaign `probe38`

1 model(s), 1 instance(s). Reasoning parameter: `{"thinking_level": "HIGH"}`.

| instance | gemini-3.8-flash |
|---|---|
| xl_reference | 0.559 (n=1) |
| **mean of the cells above (± sd across instances)** | 0.559 |
| *for reference: mean ± sd over all scored runs* | 0.559 |

## Campaign `smoke`

1 model(s), 1 instance(s). Reasoning parameter not recorded.

| instance | gemini-3.6-flash |
|---|---|
| xl_reference | 0.324 (n=1) |
| **mean of the cells above (± sd across instances)** | 0.324 |
| *for reference: mean ± sd over all scored runs* | 0.324 |

## Campaign `smoke25`

1 model(s), 1 instance(s). Reasoning parameter: `{"thinking_budget": 16384}`.

| instance | gemini-2.5-flash |
|---|---|
| gen4b3_s1002 | 0.188 (n=2) |
| **mean of the cells above (± sd across instances)** | 0.188 |
| *for reference: mean ± sd over all scored runs* | 0.188 ± 0.045 |

## Campaign `smoke37`

1 model(s), 1 instance(s). Reasoning parameter: `{"thinking_level": "LOW"}`.

| instance | gemini-3.7-flash |
|---|---|
| xl_reference | 0.559 (n=1) |
| **mean of the cells above (± sd across instances)** | 0.559 |
| *for reference: mean ± sd over all scored runs* | 0.559 |

## Campaign `smoke38`

1 model(s), 1 instance(s). Reasoning parameter: `{"thinking_level": "LOW"}`.

| instance | gemini-3.8-flash |
|---|---|
| xl_reference | 0.265 (n=1) |
| **mean of the cells above (± sd across instances)** | 0.265 |
| *for reference: mean ± sd over all scored runs* | 0.265 |

## Campaign `study`

4 model(s), 20 instance(s). Reasoning parameter not recorded.

| instance | gemini-3.1-pro-preview | gemini-3.5-flash | gemini-3.5-flash-lite | gemini-3.6-flash |
|---|---|---|---|---|
| gen4b3_s1002 | 0.791 (n=3) | 0.490 (n=3) | 0.271 (n=3) | 0.542 (n=3) |
| gen4b3_s1006 | 0.765 (n=3) | 0.402 (n=3) | 0.294 (n=2) | 0.422 (n=3) |
| gen4b3_s1015 | 0.792 (n=3) | 0.583 (n=3) | 0.386 (n=3) | 0.531 (n=3) |
| gen4b3_s1027 | 0.552 (n=3) | 0.365 (n=3) | 0.271 (n=3) | 0.365 (n=3) |
| gen4b3_s1031 | 0.520 (n=3) | 0.628 (n=3) | 0.514 (n=2) | 0.627 (n=3) |
| gen4b3_s1039 | 0.471 (n=3) | 0.490 (n=3) | 0.304 (n=3) | 0.470 (n=3) |
| gen4b3_s1040 | 0.706 (n=3) | 0.794 (n=3) | 0.324 (n=3) | 0.608 (n=3) |
| gen4b3_s1104 | 0.637 (n=3) | 0.814 (n=3) | 0.353 (n=3) | 0.755 (n=3) |
| gen4b3_s1106 | 0.542 (n=3) | 0.542 (n=3) | 0.385 (n=3) | 0.573 (n=3) |
| gen4b3_s1112 | 0.677 (n=3) | 0.479 (n=3) | 0.219 (n=2) | 0.531 (n=3) |
| gen4b3_s1114 | 0.625 (n=3) | 0.511 (n=3) | 0.302 (n=3) | 0.479 (n=3) |
| gen4b3_s1138 | 0.544 (n=3) | 0.500 (n=3) | 0.244 (n=3) | 0.566 (n=3) |
| gen4b3_s1142 | 0.479 (n=3) | 0.427 (n=3) | 0.156 (n=3) | 0.510 (n=3) |
| gen4b3_s1144 | 0.644 (n=3) | 0.533 (n=3) | 0.289 (n=3) | 0.589 (n=3) |
| gen4b3_s1146 | 0.633 (n=3) | 0.455 (n=3) | 0.167 (n=3) | 0.600 (n=3) |
| gen4b3_s1149 | 0.645 (n=3) | 0.356 (n=3) | 0.245 (n=3) | 0.378 (n=3) |
| gen4b3_s1165 | 0.948 (n=3) | 0.594 (n=3) | 0.260 (n=3) | 0.813 (n=3) |
| gen4b3_s1166 | 0.608 (n=3) | 0.588 (n=3) | 0.147 (n=3) | 0.628 (n=3) |
| gen4b3_s1169 | 0.598 (n=3) | 0.402 (n=3) | 0.323 (n=3) | 0.559 (n=3) |
| gen4b3_s1206 | 1.000 (n=3) | 0.604 (n=3) | 0.261 (n=3) | 0.625 (n=3) |
| **mean of the cells above (± sd across instances)** | 0.659 ± 0.142 | 0.528 ± 0.123 | 0.286 ± 0.086 | 0.559 ± 0.110 |
| *for reference: mean ± sd over all scored runs* | 0.659 ± 0.200 | 0.528 ± 0.167 | 0.283 ± 0.116 | 0.559 ± 0.171 |

## Campaign `sweep36`

1 model(s), 20 instance(s). Reasoning parameter: `{"thinking_level": "HIGH"}, {"thinking_level": "LOW"}, {"thinking_level": "MEDIUM"}, {"thinking_level": "MINIMAL"}`.

| instance | gemini-3.6-flash |
|---|---|
| gen4b3_s1002 | 0.451 (n=12) |
| gen4b3_s1006 | 0.412 (n=12) |
| gen4b3_s1015 | 0.409 (n=12) |
| gen4b3_s1027 | 0.362 (n=12) |
| gen4b3_s1031 | 0.451 (n=12) |
| gen4b3_s1039 | 0.392 (n=12) |
| gen4b3_s1040 | 0.569 (n=12) |
| gen4b3_s1104 | 0.417 (n=12) |
| gen4b3_s1106 | 0.440 (n=12) |
| gen4b3_s1112 | 0.427 (n=12) |
| gen4b3_s1114 | 0.497 (n=12) |
| gen4b3_s1138 | 0.505 (n=12) |
| gen4b3_s1142 | 0.339 (n=12) |
| gen4b3_s1144 | 0.419 (n=12) |
| gen4b3_s1146 | 0.497 (n=12) |
| gen4b3_s1149 | 0.394 (n=12) |
| gen4b3_s1165 | 0.633 (n=12) |
| gen4b3_s1166 | 0.395 (n=12) |
| gen4b3_s1169 | 0.569 (n=12) |
| gen4b3_s1206 | 0.479 (n=12) |
| **mean of the cells above (± sd across instances)** | 0.453 ± 0.074 |
| *for reference: mean ± sd over all scored runs* | 0.453 ± 0.191 |

## Campaign `sweepsmoke`

1 model(s), 1 instance(s). Reasoning parameter: `{"thinking_level": "MEDIUM"}, {"thinking_level": "MINIMAL"}`.

| instance | gemini-3.6-flash |
|---|---|
| gen4b3_s1002 | 0.438 (n=2) |
| **mean of the cells above (± sd across instances)** | 0.438 |
| *for reference: mean ± sd over all scored runs* | 0.438 ± 0.132 |

The two bottom rows differ whenever a model has an unscorable run: the first weighs every instance equally (this is the basis quoted in `README.md`), the second weighs every run equally. Always state which one a figure comes from.
