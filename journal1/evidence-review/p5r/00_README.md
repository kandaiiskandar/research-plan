# J1_P5_RECONCILIATION_v0.1: bounded overlay corrections to Pass 5

**Status:** agent-reported. Executed under D-031 (N-056) against J1_P5_RECONCILIATION_TASK_v0.1, with safeguards S1-S3 and container option E1. Awaiting ChatGPT review (N-058) and the researcher's final Pass 5 decision.

**This is an overlay.**
- `J1_P5_EVIDENCE_v0.1` and commit `a72a6244e497ec37fbd13959823cdb2ab776de47` are unchanged (check C5: every P5 file matches P5 SHA256SUMS).
- Rows A5-035, A5-036 and A5-043 of P5 03 are superseded by reference. Their original text is quoted verbatim in 03.
- No other P5 row, P4 verdict, discrepancy or approval status changed.
- No scientific claim is approved. N-017, N-018, D-009 and D-007/D-010 remain open.

## Corrections
| Original | New rows |
|---|---|
| A5-035 | **A5-035a** missing-record facts: DIRECTLY_VERIFIED_WITHIN_RECORD. **A5-035b** absence of selection bias: UNVERIFIED (S1 wording) |
| A5-036 | **A5-036a** date coverage: DIRECTLY_VERIFIED_WITHIN_RECORD. **A5-036b** statistical comparability: UNVERIFIED |
| A5-043 | **A5-043a** synthetic Delay generation: DIRECTLY_VERIFIED_WITHIN_RECORD, preserved synthetic results only (S2). **A5-043b** usefulness without a forecast of improvement: UNVERIFIED |

R5-04 disclosure is in 04.

## Counts (06)
- **Rows:** 63 → 66.
- **Status delta:** DIRECTLY_VERIFIED_WITHIN_RECORD +1, NOT_IMPLEMENTED -1, UNVERIFIED +3.

## Checks
17 checks; 17 MATCH. See `outputs/p5r_checks.csv`.

## Files
| File | Contents |
|---|---|
| 01 | Sources |
| 02 | Execution log |
| 03 | Corrections |
| 04 | Disclosure addendum |
| 05 | Reconciliation register |
| 06 | Count overlay |
| 16 | Integrity comparison |

`checks/`, `logs/` and `outputs/` hold the supporting material.
