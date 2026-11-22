# J1-P1 Evidence Package v0.1: Dataset and Evidence Inventory

**Task:** `J1_P1_TASK_v0.2` (https://docs.google.com/document/d/19lYg7DfWW5Uj-KCp7r1YZw7b0MMfa-gxf4AZHv-YPqE/edit), approved by the researcher on 2026-11-22 at 18:18 +08:00 (ledger D-017, N-016).
**Executed:** 2026-11-22, 18:19–18:30 +08:00 by Claude (local agent). **Status: agent-reported. Not independently reviewed, not accepted, no scientific finding approved.**
**Git:** branch `j1/manuscript-v2-evidence-review`; base `9e8b73b2113503b25e75e46ea69db412b984cfea` (P0 v0.2), above the frozen baseline `bb0dfc9`. This package is one local commit restricted to `journal1/evidence-review/p1/`. Its SHA is in the handoff and the ledger. Not pushed.

## Scope
Pass 1 rebuilds the Journal 1 study populations from the four frozen raw files and traces them to the canonical artefacts and P0 claims. It does not classify: CAUTION numerators are `IMPORTED_FROZEN_RESULT`. No canonical, acquisition or builder script was executed, and no existing file was changed (all 735 files under `data/`, `scripts/`, `research_audits/` and `docs/` are byte-identical before and after).

## Outcomes by check

| Check | Result |
|---|---|
| P1-01 identity | D01–D04 SHA-256 equal to P0; git blob identical at `bb0dfc9`, at HEAD and on disk |
| P1-02 schema and units | Columns and units as used by the canonical code (kn, mm, WMO code, m, s). Only missing token: `NaN`, in D03. Zone metadata recorded as DOCUMENTED_ONLY; value-interval semantics documented in `data-provenance.md` (DSC-P1-02) |
| P1-03 coverage | D01, D02: 43,848 hourly rows, 2020-01-01T00:00 to 2024-12-31T23:00. D03: 28,512 rows from 2021-10-01T00:00. D04: 1,827 days. No gaps, duplicates or ordering faults |
| P1-04 join | Inner join 1:1. PRIMARY 43,848 joined, 0 dropped. RESOLUTION 28,512 joined, 11 dropped, 28,501 usable. pandas replica agrees exactly |
| P1-05 missingness, DSC-12 | 11 NaN wave heights, one block 2021-10-01 00:00–10:00; wind and precipitation valid there; 5 in the window. Denominators 5,935 (complete case) and 5,940 (retained). 266 imported, giving a 4.4781% illustration. Also a second wave-period gap of 24 hours, in a field the classifier does not use (DSC-P1-01) |
| P1-06 window | 9,135 = 1,827 × 5 (PRIMARY); 5,935 = 1,187 × 5 (RESOLUTION). Earliest stored sunrise 05:59:49, handed to Pass 2 (DSC-P1-05) |
| P1-07 geography | One requested site (5.98 N, 116.01 E) and three provider grid centres. Weather to ERA5 7.197 km; weather to MFWAM 2.729 km |
| P1-08 provider | Request parameters only; no acquisition logs; DOCUMENTED_ONLY (DSC-P1-08) |
| P1-09 solar | Complete daily coverage, single location (the requested site), single version; USNO reference captured at the same coordinates (DSC-P1-04 naming only) |
| P1-10 exclusion | Canonical figure scripts reference no superseded file. Land and tide files are reachable only behind `--v1-historical`. Run-level flag use unknown from logs (DSC-P1-06) |
| P1-11 traceability | `03_COMPUTED_RESULTS.csv` has 34 comparisons and all match: 32 against A18.1 Step 4, P0 and the task's stated expectations, plus 2 pandas-agreement checks. The A18.1 Step 2 missingness values (11 total, 5 in the window) also match (`p1_results.json` comparison) |
| P1-12 boundary | `11_SOURCE_TO_CLAIM_REVIEW.md`: no check tests provider authenticity; none uses `g_t` |

**Agent assessment against the task's PASS criteria (§7):** every criterion appears to be met. All four inputs match their frozen identity. The denominators are reproduced independently. Provenance is recorded without inventing authentication. DSC-12 is quantified and kept separate. Every claim carries a tier. The scripts are read-only and re-runnable, and the manifest is complete. That judgement belongs to the independent review and to you, not to this package.

## Files
`01_SOURCE_MANIFEST.csv` · `02_EXECUTION_LOG.md` · `03_COMPUTED_RESULTS.csv` · `04_DISCREPANCIES.csv` (8 items) · `05_LIMITATIONS.md` · `06_CLAIMS.json` (9 candidate statements) · `07_DATA_LINEAGE.csv` · `08_MISSINGNESS_AND_DSC12.csv` · `09_TEMPORAL_SPATIAL_METADATA.md` · `10_INDEPENDENT_CHECK.py` (stdlib; the independent check) · `10b_PANDAS_SEMANTICS_CHECK.py` (pandas behaviour, P1-04) · `10c_BUILD_TABLES.py` (builds tables 01, 03, 07 and 08 from the outputs) · `10_outputs/` (`p1_results.json`, `p1_computed_rows.csv`, `p1_pandas_semantics.json`) · `11_SOURCE_TO_CLAIM_REVIEW.md` · `SHA256SUMS.txt`.
Raw inputs are **not** included; they are LOCAL_ONLY in the repository and identified by hash.

**To reproduce** (from the repository root, read-only apart from `p1/`): run `10_INDEPENDENT_CHECK.py`, then `10b_PANDAS_SEMANTICS_CHECK.py`, then `10c_BUILD_TABLES.py`, each with `python3 -I`.

## Next decisions
1. ChatGPT independent review of this package.
2. Researcher decision: accept, revise or hold Pass 1.
3. Handoffs: DSC-P1-05 (05:00 slot before sunrise) to Pass 2 and Pass 5; DSC-12 reporting to Pass 4 and Pass 5; DSC-07 (A18.1 report audit) still open.
