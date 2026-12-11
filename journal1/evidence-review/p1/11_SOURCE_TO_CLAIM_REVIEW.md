# 11 — Source-to-Claim Review (P1-11, P1-12)

Task J1-P1 (J1_P1_TASK_v0.2) · agent-reported, awaiting independent review.
For each P0 v0.2 finding and claim that depends on the dataset, this file records what Pass 1 now shows about its **data basis**. Pass 1 does not approve any claim.

**Evidence levels used here:**
- **IC:** independently computed from the raw files by `10_INDEPENDENT_CHECK.py` (stdlib).
- **PR:** confirmed by the pandas replica (`10b`).
- **CO:** corroborated against a frozen artefact.
- **IM:** imported, not recomputed.
- **DO:** documented only.
- **NA:** not assessed in Pass 1.

| Item | Data-dependent part | What Pass 1 shows | Level | Remaining gap |
|---|---|---|---|---|
| FND-01 (PRIMARY Δ_L2 5.8128%) | Denominator 9,135 | 9,135 window rows rebuilt from D01+D02; matches A18.1 Step 4 and P0 | IC, PR, CO | Numerator 531 is IM; classification is Pass 2 and Pass 4 |
| FND-02 (RESOLUTION Δ_L2 4.4819%) | Denominator 5,935 | 5,935 rebuilt from D01+D03; complete case | IC, PR, CO | Numerator 266 is IM; complete-case qualifier must accompany it (DSC-12) |
| FND-03 (state counts) | Window denominators | Both denominators rebuilt; the SAFE, CAUTION and UNSAFE splits are not | IC (denominators) | Splits are classification output (NA) |
| FND-35 (decision-time availability unknown) | Retrospective inputs | Confirmed: hindcast or reanalysis endpoints per acquisition code; no issued-forecast records | DO | Unchanged limitation |
| FND-36 (provider identity documented only) | Provider claims | Confirmed: request parameters in code only; no acquisition logs (DSC-P1-08) | DO | Unchanged limitation |
| FND-37 (11 hours lost in RESOLUTION) | Join and drop | 11 NaN wave heights in one block, 2021-10-01 00:00–10:00; wind and precipitation valid there; 0 lost in PRIMARY | IC, PR, CO | None for the count |
| FND-38 (drop rule vs fail-safe) | Drop rule | Confirmed `dropna(wave, wind, precip)` behaviour; 5 dropped rows in the window; retained denominator 5,940 | IC, PR | Treatment of missing rows in reporting is a Pass 4 and Pass 5 decision |
| CLM-01 (activation rate with scope limits) | Population and denominators | Population basis reproduced; scope limits on hindsight and provider authenticity confirmed as necessary | IC, CO, DO | Numerators and classification not tested (NA) |
| CLM-03 (descriptive PRIMARY vs RESOLUTION contrast) | Co-location and record length | Record lengths (43,848 vs 28,512 hours) and co-location offsets (7.197 km vs 2.729 km) computed; wave products differ by documented model name | IC (lengths, offsets); DO (products) | The 6.4532% common-period figure is classification output (NA) |

## Reproduction boundary (P1-12)

| Check | How it was done | Shares canonical code? | Shares frozen inputs? | Tests provider authenticity? |
|---|---|---|---|---|
| P1-01 identity | Hash, size, git blob at base, HEAD and disk | No | Yes (the inputs themselves) | No |
| P1-02 schema and units | Header and value parsing (stdlib) | No | Yes | No |
| P1-03 coverage | Counting (stdlib) | No | Yes | No |
| P1-04 join | Stdlib reconstruction; pandas replica re-states the canonical calls | Parsing decisions only; replica restates the calls but imports nothing | Yes | No |
| P1-05 missingness, DSC-12 | Stdlib; numerator imported | No (numerator from a frozen artefact) | Yes | No |
| P1-06 window | Hour filter (stdlib) | No | Yes | No |
| P1-07 geography | Header coordinates and code constants; haversine | Reads code constants | Yes | No |
| P1-08 provider | Code and documentation reading; repository search | Reads code | n/a | **No: not testable offline** |
| P1-09 solar | Artefact description (stdlib); builder source read | Reads code; `g_t` not used | Yes (D04) | No |
| P1-10 exclusion | Static source reading; frozen log reading | Reads code | n/a | No |
| P1-11 traceability | Comparison with A18.1 Step 2 and 4 CSVs and P0 output | No | Same inputs as those artefacts | No |
| P1-12 boundary | This table | | | |
