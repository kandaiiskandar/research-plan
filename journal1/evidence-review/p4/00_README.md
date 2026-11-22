# J1_P4_EVIDENCE_v0.1: established findings and negative-results verification

**Status:** agent-reported. Executed under D-027 (N-045) against J1_P4_TASK_v0.2 with amendments M1-M12 and binding corrections K1-K6. Awaiting ChatGPT review (N-047) and the researcher's decision.

**No scientific claim is approved.** A verdict is a statement about traceability to saved evidence, not approval of a manuscript claim. No formal identity, mask divergence, synthetic result or engineering test is evidence of operational safety improvement.

## Controlling decisions (carried verbatim)
- **D-018:** P1 dataset lineage only; provider/original observation provenance not independently authenticated.
- **D-022:** P2 frozen code conformance, formal-implementation gaps and engineering tests; DSC-P2-01..04 OPEN; scientific claims unapproved.
- **D-024:** DSC-07 reports versus saved artifacts accepted, qualified findings; original run provenance unapproved; DSC07-01/02/17 and 18 wording proposals preserved, not applied retroactively.
- **D-026:** P3 frozen experimental inventory and RQ1-RQ3 evidence eligibility accepted within limits; 17 P3 discrepancies carried forward; scientific claims, end-to-end safety and novelty unapproved.
- **Standing:** N-032, N-039 and N-043. F-053 is carried.
- **Outstanding:** D-007/D-010, N-017/CLM-08, N-018, D-009, DSC-09, DSC-11.

## Verdicts (M3 / K1)
| Verdict | Meaning |
|---|---|
| VERIFIED_WITHIN_SAVED_SCOPE | Traceable against preserved results. Not independently reproduced classifier output |
| QUALIFY | Supported only with corrected wording or scope |
| IDENTITY_ONLY | By-definition rule equality. Not empirical improvement |
| NEGATIVE_SUPPORTED | Bounded observed or formal negative. Not universal absence |
| IMPORTED_ONLY | Saved computation or report not independently verified |
| NOT_VERIFIED | Claimed primary computation or authority unavailable for permitted verification |
| WITHHOLD | Unresolved decision or validation gap blocks use |
| NOT_SUPPORTED | Evidence does not establish the claim |
| UNDETERMINABLE | Conflicting or insufficient source basis |

## Evidence tiers (M4 / K2)
P3-ARITH, T-P1, T-P2, T-DSC07, IDENTITY_BY_CONSTRUCTION, T-S4, IMPORTED_FROZEN_RESULT, IMPORTED_P0_AGENT_CHECK / P0_SCOPING_EVIDENCE, SYNTHETIC_OR_SIMULATED, SOURCE_OR_DESIGNER_CHOICE, T-FORMAL, T-DOC, WITHHOLD_OR_UNSUPPORTED.

P4 additionally uses:
- **NEW_P4_ARITH:** arithmetic for values P3 did not check.
- **text locator:** confirms that a cited statement exists at the cited line of frozen text.

The verdict and the tier are kept in separate columns.

## Method
- **P3 checks reused.** The 93 checks are reused by ID, not repeated. The source hash `f334dd5445588bc712fa3c3019aa3a4ec71003e0dcdbcb18a308e95c3cf53d42` was confirmed equal to K3.
- **New checks:**
  - 14 NEW_P4_ARITH checks, all MATCH;
  - 32 text-locator checks, 32 FOUND;
  - 11 saved register-row lookups, all FOUND.
- **New scripts.** Stdlib only, run with `python3 -I -B`, importing no repository code: `checks/p4_hash_tree.py`, `checks/p4_facts.py`, `checks/p4_build.py` and `checks/p4_finalise.py`.
- **Nothing else was run.** No pre-existing Python was run or imported, no raw rows were read, no classifier was run, and there was no web or literature review.
- **Gao/Rahim context** was read only in the two M8 files (K4).

## Results
- **Findings (38):** IDENTITY_ONLY 4, IMPORTED_ONLY 1, NEGATIVE_SUPPORTED 5, QUALIFY 10, VERIFIED_WITHIN_SAVED_SCOPE 16, WITHHOLD 2.
- **Claims (13):** IDENTITY_ONLY 1, NOT_SUPPORTED 2, QUALIFY 7, VERIFIED_WITHIN_SAVED_SCOPE 1, WITHHOLD 2.
- **Negative/null register:** 31 rows.
- **Discrepancies:** 25 inherited (17 P3D, 3 DSC07, 4 DSC-P2, F-053), statuses kept verbatim; 4 new P4D.
- **Leading discrepancies:** P3D-09 leads the RQ2 interpretation and P3D-10 leads RQ1.

## Files
| File | Contents |
|---|---|
| 01 | Sources |
| 02 | Execution log |
| 03 | FND master verification |
| 04 | Numeric checks |
| 05 | Formal and structural findings |
| 06 | Negative and null results |
| 07 | Threshold and component matrix |
| 08 | Claims |
| 09 | Discrepancies |
| 10 | Synthesis |
| 11 | Wording proposals |
| 12 | Limitations |
| 13 | Reproducibility |
| 14 | Claims JSON |
| 15 | Integrity comparison |

`checks/`, `logs/` and `outputs/` hold the supporting material.
