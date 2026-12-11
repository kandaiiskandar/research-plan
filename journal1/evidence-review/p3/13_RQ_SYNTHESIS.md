# 13 RQ1-RQ3 evidence synthesis

This synthesis is not manuscript prose and approves nothing. Every statement below remains a candidate.

## RQ1: operational specification
**Answer: partially supported.**

| What | Status | Evidence |
|---|---|---|
| Totality over ideal domains (C.1), strict containment (C.2) and Safety Dominance (C.3) | Formally specified | T-FORMAL |
| The three-state gate and masks | Executed in the historical classification | condition_comparison.py, A02 |
| Layer 3 rule sets | Tested | 139/139 unittest (P2) |
| Batch 5 prototype | 0 F1/F2 violations | 292 enumerated synthetic episodes |
| Operational totality over observations, the w/r/o missing-input fail-safe, range and freshness validation, startup refusal, and the classifier-to-Layer-3 interface | Not implemented and not tested | DSC-P2-01..04 |

- Safety Dominance holds only for a caller-supplied S.
- There is no empirical end-to-end demonstration of the safety contract.
- The part of RQ1 asking which elements are designer-decided is withheld with CLM-08 (N-017).
- Whether RQ1 remains an RQ is undecided (D-007, D-010).

## RQ2: empirical characterisation and robustness
**Answer: supported as description, with mandatory qualifiers.**

| Quantity | PRIMARY | RESOLUTION |
|---|---|---|
| Intermediate state, share of complete-case 05:00-09:00 hours (small vessels) | 531/9,135 = 5.8128% | 266/5,935 = 4.4819% |
| Sourced-threshold envelope | 5.6705-9.5567% | 4.2628-6.6386% |
| Daylight-only denominator | 9.5918% (5,536 = 0 + 55 + 3 x 1,827) | 7.4012% (3,594 = 0 + 33 + 3 x 1,187) |

- The 531/266 figures are cross-checked against P1 denominators and the P2 conformance recheck.
- The envelope is dominated by the wave onset. The rainfall boundary moves it by under 0.8 pp, and the wind boundary has no effect.
- The headline is conditional on the night policy, which the daylight-only denominator shows.
- The common-period contrast (+1.97 / -0.64 pp; 383/5,935 IMPORTED_FROZEN_RESULT) is descriptive, order-dependent and confounded.
- By construction, the frequency equals P(CAUTION) and cannot speak to recommendation effectiveness, interception, safety or utility.
- **Mandatory qualifiers:**
  - hindsight reanalysis, not issued forecasts
  - hours are autocorrelated
  - provider identity unverified
  - g_m pinned SAFE (lower bound)
  - complete-case denominator; a 5,940 counterfactual is reported separately

## RQ3: structural warrant of the multi-component classifier
**Answer: a site-specific negative characterisation is supported.**
- In window CAUTION hours, g_o binds 97.55% / 95.11% and g_r binds 2.45% / 4.89%. g_w, g_t and g_m bind none, and there are no ties.
- g_t cannot emit CAUTION, and g_m is structurally pinned.
- g_w enters window CAUTION once (PRIMARY, masked by UNSAFE). The all-hours activations (2 / 1) and all-daylight g_o shares (98.71% / 97.66% over 2,091 / 1,110) are P0-only imported evidence.
- The record does not warrant equal importance of the five components at this site. It neither establishes nor refutes transfer. Non-binding does not establish redundancy elsewhere.

## Contribution test
- **What survives** is the empirical characterisation of intermediate-state occurrence and its threshold dependence (RQ2) and the binding profile (RQ3), both as descriptions.
- **What does not** is any claim that the graduated design outperforms participation-only gating. Delta_L2 is invariant to the CAUTION vocabulary (see 11).
- **Mechanisms** are conceded to prior work.

## Open items
D-007 / D-010 (RQ authority), D-009 (A18.2), N-017 (CLM-08), N-018 (2.8 m), DSC-P2-01..04, DSC07-01/02/17, and P3D-01..17.
