# J1_P3_EVIDENCE_v0.1: experimental evidence, baselines and RQ traceability

**Status:** agent-reported evidence package, 2026-11-22. Executed under D-025 (N-038) against J1_P3_TASK_v0.2 with binding corrections R1-R4. Awaiting ChatGPT independent review (N-041) and the researcher's decision.

No scientific claim is approved by this package (D-025); acceptance of P3 would not approve paper claims or operational safety.

## Scope
- This package audits evidence eligibility for locked RQ1-RQ3 (`docs/analysis/final-research-chain-lock.md` section E). It is not an experimental rerun.
- Supervisor authority over the RQs remains open (DSC-01; D-007, D-010). P3 does not decide which RQ set is authoritative.
- Inputs were saved artefacts only: P0 v0.2 registers, accepted P1/P2/DSC-07 outputs, A18.1 Step 2-4 saved CSV/JSON/logs, and saved outputs of A18.2, A18.2-R, non-degeneracy, Batch 5, E5, A18.4 and the consistency-sync record.
- Pre-existing Python was read as text only.
- No raw dataset rows were opened. Raw files were hashed for integrity only, as permitted by R4.
- No classifier, `g_t`, generator, benchmark or test was run.

## New scripts (stdlib only, `python3 -I -B`, import no repository code)
- `checks/p3_hash_tree.py`: before/after integrity snapshot over the full R1/R2 scope.
- `checks/p3_facts.py`: 93 arithmetic and consistency checks over saved artefacts. Results: 93 MATCH, 0 MISMATCH.
- `checks/p3_build.py`: builds deliverables 00-16.
- `checks/p3_finalise.py`: execution log, integrity comparison and SHA256SUMS.

## Evidence-tier vocabulary
| Tier | Meaning |
|---|---|
| T-P1 | Independent stdlib recount in Pass 1 (denominators, populations, missingness) |
| T-P2 | Pass 2 canonical-code conformance recheck (D-021) or P2-executed test. Not independent of the original implementation |
| T-DSC07 | DSC-07 report-to-saved-artefact reconciliation |
| T-S4 | A18.1 Step 4 saved artefact. Path A is the original script; Path B depends on the Step 3 transcription (DSC07-02) |
| IMPORTED_FROZEN_RESULT | Saved number with no independent trace (for example 383/5,935) |
| IMPORTED_P0_AGENT_CHECK / P0_SCOPING_EVIDENCE | Computed only by the P0 agent check (`p0_small_checks.py`, which imported canonical_gt). Accepted for scoping only (D-015) |
| IDENTITY_BY_CONSTRUCTION | Fixed by the mask table; not measured |
| T-FORMAL | Documented proof, not re-derived |
| T-DOC | Documentary trace only |
| P3-ARITH | P3 arithmetic over saved artefacts. Not a new experiment |

## Evaluation types (task section 1)
- **a.** Formal identity or contract conformance.
- **b.** Retrospective computed descriptive quantity.
- **c.** Synthetic prototype or simulated proposal result.
- **d.** Engineering test.
- **e.** Unsupported or held.

## Coverage
- **Experiments:** all 21 classified. DEVELOPMENTAL_CONDITIONAL 2, EXCLUDED 4, IN_SCOPE_CORE 11, IN_SCOPE_SUPPORTING 3, UNVERIFIED 1.
- **Findings** (38): ELIGIBLE_FOR_LATER_REVIEW 23, QUALIFY 13, WITHHOLD 2.
- **Claims** (13): ELIGIBLE_FOR_LATER_REVIEW 3, NOT_SUPPORTED 2, QUALIFY 6, WITHHOLD 2.
- **Researcher approval:** NO for every record.

## Files
| File | Contents |
|---|---|
| 01 | Source manifest |
| 02 | Execution log |
| 03 | Experiment scope and eligibility |
| 04 | Estimand and baseline matrix |
| 05 | RQ1 specification vs implementation |
| 06 | RQ2 results and denominators |
| 07 | RQ2 sensitivity and confounds |
| 08 | RQ3 component attribution |
| 09 | Evidence chain for claims |
| 10 | Negative, degenerate and limitation findings |
| 11 | Baseline and novelty boundary |
| 12 | Discrepancies |
| 13 | RQ synthesis |
| 14 | Claims JSON |
| 15 | Limitations |
| 16 | Reproducibility |

`outputs/` holds `p3_facts.json`, `p3_arithmetic_checks.csv` and `p3_summary.json`. `logs/` holds the integrity, cache, git and stdout records.

## Observed vs synthetic
- **Observed reanalysis:** EXP-01..08 and EXP-14.
- **Synthetic fixtures or prototype:** EXP-09, EXP-12 and EXP-13.
- **Simulated:** EXP-15..17.
- **Documentary:** EXP-18 and EXP-19.
- **No artefact:** EXP-20.
- **HOLD:** EXP-21.
