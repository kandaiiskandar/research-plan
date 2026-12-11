# J1-P2 Source-to-Claim Review (P2-12)

Classifications: VERIFIED_FROM_CODE · FORMAL_PROPERTY · RESEARCHER_DEFINED · DOCUMENTED_ONLY · UNVERIFIED. All claims remain unapproved.

| Item (P0 v0.2) | P2 verdict | Formal text | Code | Fixture / test / computation | Negative findings and conditions |
|---|---|---|---|---|---|
| **FND-24**, A18.1 reconstruction agrees 62/62 and 164/164 | VERIFIED (counts) with **wording correction** | — | `condition_comparison.py:153–166`, `historical_replay.py` | Step 3 06 (62 rows, all PASS, all synthetic) and 07 (164 MATCH, PRIMARY only) | Only 35/62 compare with original code (DSC-P2-06). The reconstruction targets the duplicate classifiers, not `canonical_figures.py`. The parity sample has no rain/wind CAUTION and no storm code |
| **FND-25**, C1 and C3 identical; 0 divergence | VERIFIED_FROM_CODE (structural) | experiment-report P4; lock §N | `condition_comparison.py:95,101` | 03 truth table | Identity by definition; the 0 replay value is harness consistency, not a discovery |
| **FND-26**, totality (C.1, C.1b) and fail-safe (C.1b.1) | C.1: FORMAL_PROPERTY, consistent with code for valid values. **C.1b / C.1b.1: FORMAL_PROPERTY, not implemented for w/r/o** | appendix-c 675–741 | `canonical_gt.py:97–104` (g_t only); `canonical_figures.py:127` (dropna) | 06 FS-01..FS-08 | DSC-P2-01, DSC-P2-02. Must not be stated as implemented behaviour |
| **FND-27**, nested admissible sets | FORMAL_PROPERTY and VERIFIED_FROM_CODE | appendix-c 840–876 | `rule_set_provider.py:35–48` | 03; TestGovernanceGateMapping | True by definition |
| **FND-28**, Safety Dominance under A1–A4 | FORMAL_PROPERTY; mechanism VERIFIED_FROM_CODE and TEST_ASSERTION | appendix-c 882–970 | `reasoning_episode.py:196`; `rule_set_provider.py:160–177, 207` | TestUNSAFEShortCircuit, TestA_AIContainmentViolation, TestRuleSetSelection: pass | Conditional on the supplied S (DSC-P2-04); `historical_replay.py:246` is vacuous (DSC-P2-09); the proof is definitional (DSC-P2-05) |
| **FND-29**, sourced versus researcher-defined separation | Code values match documented bands; source authority **not assessed** | lock §F, §Q; rq-finalisation §C | `canonical_figures.py:78–93` | 02 matrix | CLM-08 WITHHELD (N-017); 2.8 m open (N-018) |
| **FND-30**, wave inclusive onset; wind and rain strict; UNSAFE strict | VERIFIED_FROM_CODE | appendix-c C.1 proof intervals; line 512 | `canonical_figures.py:135–138` | 02; A18.1 Step 3 boundary fixtures (synthetic) | Exact-equality values were not observed in the P2 data checks (CE-10: NOT TESTED in P2) |
| **FND-33**, g_t judged at the hourly bucket start | VERIFIED_FROM_CODE and COMPUTED | appendix-c C.2 g_t | `canonical_gt.py:105` with `hours = d["hour"]` (`canonical_figures.py:139`) | 05: 06:00 SAFE on 55/1,827 (P) and 33/1,187 (R), exactly the days with sunrise ≤ 6.0; no equality day; 05:00 never SAFE | Interpretation of record timestamps as interval starts is a P1 matter |
| **FND-34**, prototype output degenerate (244 Delay, 48 none, of 292) | VERIFIED_FROM_CODE and IMPORTED_FROZEN_RESULT, **qualified** | layer3 spec §24 | `canonical_rules.py` (4 CAUTION rules → Delay; R-SAFE-001 deferred) | Batch 5 `fidelity-results.json`, `rule-activation-summary.csv` | The 292 are enumerated synthetic cases, not replay (DSC-P2-07) |
| **FND-38**, replay drops null rows instead of ⊥ → UNSAFE | VERIFIED_FROM_CODE | appendix-c C.2.0.7 | `canonical_figures.py:127`; `condition_comparison.py:148` | P1: 11 rows, 5 in window (RESOLUTION); P2 load() gives 28,501 rows | Also: NaN would classify SAFE if it were not dropped (DSC-P2-01) |
| **CLM-07**, G(S) and A_AI(S) specified separately; totality and containment hold | **Partially supported.** Separation and containment: VERIFIED_FROM_CODE and FORMAL_PROPERTY. Operational totality and fail-safe: FORMAL_PROPERTY only | appendix-c C.3–C.7 | `rule_set_provider.py`, `canonical_figures.py` | 03, 06, 08 | The claim text must not imply an implemented fail-safe for w/r/o, or startup refusal (DSC-P2-01..04) |
| **CLM-08**, source versus designer distinction | **WITHHELD**, unchanged | — | — | 02 lists source and design status per component for cross-reference only | Awaiting N-017 |
| **CLM-11**, prototype produces only Delay or nothing; DepartureTime and Duration need a forecast input | First part VERIFIED_FROM_CODE; second part DOCUMENTED_ONLY (canonical_rules OPEN-L3-1C/1D) | — | `canonical_rules.py:1–25` | CE-13, CE-20 | Limitation only |

## Cross-references
- **RQ2 C1/C2 identity.** Δ_L2 = P(S = CAUTION) for the evaluated masks (03). The canonical code reproduces 531/9,135 and 266/5,935 (05, P2C-01). This is a conformance recheck, not a new frozen figure.
- **RQ3 binding.** Window CAUTION binding is g_o 518 / g_r 13 (P) and g_o 253 / g_r 13 (R), with zero ties (P2C-02). This matches lock §K.
- **P1 DSC-P1-05.** The complete-case denominators used here are the P1-accepted populations (9,135 / 5,935; 1,827 / 1,187 days). The D-016 counterfactual (5,940) is not used as a replacement.

## What can proceed to Pass 3
- The contract tables (01–03), the g_t slot audit (05) and the conformance recheck can be used as **verified implementation facts with their conditions attached**.
- RQ1 wording must say: totality over the observation space and the missing-input fail-safe are **specified**; the implemented fail-safe covers **g_t only**; the replay is **complete-case**; Safety Dominance holds **for the state supplied to Layer 3**.
- Open before claim promotion: DSC-07 (A18.1 prose audit, N-025), N-017 (inventory review; CLM-08), N-018 (2.8 m), D-007/D-010 (RQ authority), and the researcher's decisions on DSC-P2-01..04.
