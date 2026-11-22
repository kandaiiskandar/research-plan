# 10 RQ1-RQ3 findings synthesis

No novelty or performance inference is made here, and no claim is approved.

## RQ1: operational specification (led by P3D-10)
**There is no end-to-end demonstration of the safety contract.**

| Element | Status |
|---|---|
| Operational totality over observations (C.1b) | Specified only |
| w/r/o fail-safe (C.1b.1) | Specified only. The replay drops incomplete rows (canonical_figures.py:127) |
| Range and freshness validation | Not implemented |
| Startup refusal | Not implemented |
| Reasons annotations | Not implemented |
| Classifier-to-Layer-3 interface | Not connected |
| Ideal totality (C.1) and strict nesting (C.2) | Hold by construction (IDENTITY_ONLY / T-FORMAL) |
| The C0-C3 masks | Executed in the historical classification |
| Safety Dominance (C.3) | Holds only for a caller-supplied S. Consistent with 139/139 Layer 3 engine/rule tests and 0 violations over 292 synthetic Batch 5 episodes, in which only Delay is ever generated |

- The replay's own dominance check is vacuous (historical_replay.py:246).
- CLM-07 is PARTIALLY SUPPORTED (QUALIFY). CLM-08 is WITHHELD (N-017).
- The RQ1 status itself is unresolved (D-007, D-010).

## RQ2: empirical characterisation and robustness (led by P3D-09)
**Delta_L2 = P(S = CAUTION) by construction, and the same value results for any strict subset of FULL at CAUTION (15 of 16 subsets, including shutdown).**

The estimand therefore:
- cannot justify {Go, Delay};
- cannot distinguish graded restriction from CAUTION shutdown;
- shows no recommendation interception (there is no generator);
- implies no safety benefit or novelty.

What it does establish, descriptively and within the saved scope (VERIFIED_WITHIN_SAVED_SCOPE):

| Quantity | PRIMARY | RESOLUTION |
|---|---|---|
| Intermediate-state occupancy of complete-case window hours, small vessels | 531/9,135 = 5.8128% | 266/5,935 = 4.4819% |
| Sourced-threshold envelope | 5.6705-9.5567% | 4.2628-6.6386% |
| Daylight-only denominator (conditional on night => UNSAFE) | 9.5918% | 7.4012% |

- The wave CAUTION onset dominates.
- The rainfall boundary moves the share by under 0.8 pp, and the wind boundary has no effect in this record. Both are data-specific nulls.
- The common-period contrast (383/5,935 IMPORTED_FROZEN_RESULT) is descriptive and confounded.
- The numerators depend on the original code: Path A, the Step 3 transcription and P2 conformance (P3D-08). Only the denominators are independently recounted.
- Hours are autocorrelated, so no interval or test is valid.

## RQ3: structural warrant
- In window CAUTION hours g_o binds 97.55% / 95.11% and g_r the remainder (2.45% / 4.89%); there are no ties.
- g_w binds none. It enters window CAUTION once in PRIMARY, masked by UNSAFE.
- g_t and g_m are structural zeros (codomain and exclusion).
- The all-daylight shares 98.71% / 97.66% and the all-hours g_w activations 2 / 1 are IMPORTED_ONLY (P0 agent check).
- The record does not warrant equal importance of the five components at this site. It cannot show that the multi-component structure is useless, nor that the result transfers to other sites or vessels.

## Contribution test
The locked primary contribution, "empirical characterisation", is supported as description of occupancy, sensitivity and binding. Any interpretation crosses into novelty or safety benefit if it:
- treats Delta_L2 as the effect of the graded restriction;
- treats C1 = C3 as a baseline win;
- treats Layer 3 tests or Batch 5 as operational safety evidence.

Novelty and priority are reserved for P6 and the researcher.
