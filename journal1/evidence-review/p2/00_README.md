# J1_P2_EVIDENCE_v0.1: Algorithms, Architecture and Governance Contract

**Task:** J1_P2_TASK_v0.2 (ChatGPT, 22 Nov 2026), incorporating feasibility amendments G1–G9 (N-023, A-037 recheck).
**Approval:** N-024 / **D-021**, by the researcher at 2026-11-22 19:38 +08:00, with eight clarifications: canonical functions only; small vessel, 05:00–09:00 complete-case reconciliation to 531/9,135 and 266/5,935; separate 05:00/06:00 quantification with exact sunrise equality; DSC-12 specification versus implementation, with no new implementations or fixtures; only the authorised unittest module; `python3 -B` everywhere, with caches preserved and integrity checked before and after; no prohibited A18.1 scripts; this Drive package. One local commit of new files under `journal1/evidence-review/p2/` is authorised. No push, merge or frozen change is authorised.
**Executor:** Claude (local agent). **Status:** submitted for ChatGPT independent review. **All scientific claims remain unapproved**; only the researcher may mark P2 ACCEPTED.

**Repository:** branch `j1/manuscript-v2-evidence-review`, base HEAD `883ce920974e8446b48ac07ea1c6156cf0810957` (P1 commit), clean tree before execution. The P2 commit SHA is recorded in the Review Ledger and the handoff message. It cannot appear inside the files it commits.

## What ran
1. Integrity baseline: 755 files under data, docs, scripts, governance, tests and research_audits (tracked and ignored), plus a cache inventory.
2. `checks/p2_gt_slot_audit.py`: in-process calls to `canonical_figures.load/components/CONFIGS` and `canonical_gt.g_t/is_daylight`, giving the g_t slot audit and the frozen-CAUTION conformance recheck.
3. The authorised governance unittest module: 139 run, 139 passed.
4. A second integrity check: byte-identical hash table and identical cache inventory.
5. Read-only builders and inspection for the tables.

## What was withheld or not run
All canonical `__main__` programs; `condition_comparison.py` and `historical_replay.py` (read only); the sensitivity script; acquisition and solar builders; A18.1 `09_test_reconstruction.py` and `independent_reproduce.py`; the Step 3 reference module (read, not imported); the e5 benchmark, pytest and discovery; any synthetic fixture; any source change.

## Headline results (candidate, unapproved)
- **Conformance: MATCH.** 531/9,135 = 5.8128% (PRIMARY) and 266/5,935 = 4.4819% (RESOLUTION). Binding g_o 518 + g_r 13 and g_o 253 + g_r 13, with no ties.
- **05:00** is UNSAFE under g_t on every window day (1,827 / 1,187), so final S is always UNSAFE. **06:00** is SAFE on 55/1,827 and 33/1,187 days, exactly those with stored sunrise ≤ 6.0. No day has sunrise equal to 6.000000; the closest is 6.000260, which is UNSAFE. Final S is never CAUTION at 05:00 or 06:00. Night policy masks 184 + 174 (P) and 95 + 89 (R) weather-CAUTION hours.
- **DSC-12.** The missing-input fail-safe is implemented for g_t only. For wind, rain and wave it is FORMALLY SPECIFIED, NOT IMPLEMENTED: the replay is complete-case, and a NaN would classify SAFE if it were not dropped.
- **Tests.** 139/139 passed; 0 failures, errors or skips; no side effects. They cover Layer 3 only.
- **Discrepancies.** 11 (1 High, 3 Medium, 6 Low, 1 Info); see 11.

## Files
| File | Content |
|---|---|
| 00_README.md | this file |
| 01_SOURCE_AND_ARCHITECTURE_MAP.csv | L1–L4 components, contract and code locators, real versus conceptual |
| 02_CONTRACT_AND_RULE_MATRIX.csv | g_w/g_r/g_o/g_m/g_t thresholds, operators, missingness, source/design status |
| 03_POLICY_TRUTH_TABLE.csv | G(S), A_AI(S), C0–C3 masks, identities |
| 04_EXECUTION_LOG.md | commands, times, environment, hashes, side-effect checks |
| 05_GT_SLOT_AUDIT.csv | 05:00–09:00 g_t and final-S counts, sunrise ≤ / > / =, conformance |
| 06_FAILSAFE_AND_REPLAY_MATRIX.csv | formal versus implemented missing-input behaviour |
| 07_TEST_SIDE_EFFECT_AUDIT.md | pre-run inspection and controls |
| 08_TEST_RESULTS.json | actual unittest results |
| 09_FORMAL_PROPERTIES.md | properties, assumptions, vacuity, implementation status |
| 10_CONFORMANCE_AND_EDGE_CASES.csv | A18.1 artefact counts, edge cases, NOT TESTED items |
| 11_DISCREPANCIES.csv | DSC-P2-01..11 |
| 12_LIMITATIONS.md | scope and limits, including the document-reading deviation |
| 13_CLAIMS.json | candidate claims P2C-01..09, withheld claims, prohibited extrapolations |
| 14_SOURCE_TO_CLAIM_REVIEW.md | FND/CLM mapping; what can proceed to Pass 3 |
| checks/*.py | P2 check code (hash tree, slot audit, table builder) |
| outputs/* | machine outputs of the checks |
| logs/* | stdout/stderr, integrity tables, cache inventories, test times |
| SHA256SUMS.txt | hashes of all files above except itself |
