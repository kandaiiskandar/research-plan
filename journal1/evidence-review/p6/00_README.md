scientific_approval: false | eligibility_is_not_approval: true | No statement in this document is an approved scientific claim.

# J1_P6_EVIDENCE_v0.1: Journal 1 contribution eligibility and RQ mapping (Pass 6)

**Status:** agent-reported. Executed under D-035 against J1_P6_TASK_v0.3. Awaiting the N-066 independent review and the researcher's decision.

## Audit outcome (C1)
**Agent-proposed outcome: ACCEPT_WITH_PRIOR_ART_LIMITATION** (contribution-eligibility audit only).
- All 15 planned passages of B1-B4 were read and checked.
- The non-identification wording for Gap A and Gap B still rests on project summaries plus four targeted PDFs, not on a systematic review.
- This outcome classifies the audit only. It does **not** verify the wider literature, and it approves no claim.

## Prior-art status (C1, section 7.1; reported separately)
- **(a) Passage results:** {"CONFIRMED_IN_PASSAGE": 9, "CONTRADICTED_BY_PASSAGE": 1, "QUALIFIED_BY_PASSAGE": 5} (07; `outputs/p6_passage_results.csv`).
  - PC-11 is CONTRADICTED: Indykov et al. Table 3 has no Safety row, so "AT11 -> Safety = 0" is unsupported (P6D-01).
  - PC-02, PC-06, PC-08, PC-09 and PC-14 are QUALIFIED (P6D-02..P6D-04).
- **(b) Standing statement:** "Prior-art review in Pass 6 is limited to targeted passages of four approved PDFs plus project summaries. It is not a systematic or complete literature review; the wider literature has not been verified."
- **(c) Unresolved, carried open:**
  - TSO-C151c, Bauer 2011, Taleb 2023, Manski 1990/1997 and Manski & Pepper 2000 are NOT_LOCATED.
  - AC 20-151C is SECONDARY_SUMMARY_ONLY.
  - Four comparison categories are NOT_LOCATED.
  - Summary-only and citation-only works.
  - F-065.
  - P6D-01..P6D-06.
- **(d) Novelty ceiling:** SOURCE_LIMITED_GAP. Every lock section A mechanism is KNOWN_MECHANISM.

## Coverage
- **Claims:** 13 CLM (04, 11, 15).
- **Findings and experiments:** 38 FND and 21 EXP (05).
- **Locked RQs:** three, verbatim (03).
- **Assumptions:** 66-row effective P5 view, with P5R supersession and D-032 conditions (`outputs/p6_effective_p5_view.csv`).
- **Negative and null results:** 31 P4 entries carried by reference (13).
- **Discrepancies:** all P5 10 discrepancies carried by reference, plus new P6D-01..06 (10).

## Eligibility summary
- **CLM:** {"CLM-01": "EVIDENCE_SUPPORTED_DESCRIPTIVE", "CLM-02": "EVIDENCE_SUPPORTED_DESCRIPTIVE", "CLM-03": "IMPORTED_OR_UNVERIFIED", "CLM-04": "DOMAIN_CONTEXT_CONDITIONAL", "CLM-05": "EVIDENCE_SUPPORTED_DESCRIPTIVE", "CLM-06": "EVIDENCE_SUPPORTED_DESCRIPTIVE", "CLM-07": "FORMAL_OR_STRUCTURAL_ONLY", "CLM-08": "WITHHELD_PENDING_DECISION", "CLM-09": "FORMAL_OR_STRUCTURAL_ONLY", "CLM-10": "WITHHELD_PENDING_DECISION", "CLM-11": "IMPLEMENTATION_LIMITED", "CLM-12": "NOT_SUPPORTED", "CLM-13": "NOT_SUPPORTED"}
- **FND:** eligibility {"DOMAIN_CONTEXT_CONDITIONAL": 3, "EVIDENCE_SUPPORTED_DESCRIPTIVE": 20, "FORMAL_OR_STRUCTURAL_ONLY": 9, "IMPLEMENTATION_LIMITED": 2, "IMPORTED_OR_UNVERIFIED": 2, "WITHHELD_PENDING_DECISION": 2}; placement {"LIMITATION_OR_NEGATIVE_RESULT": 12, "METHODS_OR_SPECIFICATION": 9, "PRIMARY_RESULT": 7, "SECONDARY_RESULT": 8, "WITHHOLD": 2}
- **EXP:** eligibility {"DOMAIN_CONTEXT_CONDITIONAL": 1, "EVIDENCE_SUPPORTED_DESCRIPTIVE": 6, "EXCLUDED_OR_FUTURE": 4, "FORMAL_OR_STRUCTURAL_ONLY": 2, "IMPLEMENTATION_LIMITED": 3, "IMPORTED_OR_UNVERIFIED": 2, "NOT_SUPPORTED": 1, "WITHHELD_PENDING_DECISION": 2}; placement {"EXCLUDED": 3, "FUTURE_WORK": 2, "LIMITATION_OR_NEGATIVE_RESULT": 3, "METHODS_OR_SPECIFICATION": 4, "PRIMARY_RESULT": 3, "SECONDARY_RESULT": 4, "WITHHOLD": 2}

## C2 approval-field schema
| Applies to | Rule |
|---|---|
| CSVs 03, 04, 05, 07, 09, 10, 11 | `scientific_approval=false` and `eligibility_is_not_approval=true` on every row; 11 also has `approved=false` |
| 15 | Both fields as JSON booleans on every claim, plus `scientific_claims_approved: 0` |
| Markdown 00, 06, 08, 12, 13 | Header line |
| Exempt (provenance and integrity records) | 01, 02, 07b, 14, 16, 17, SHA256SUMS.txt, checks/, logs/, outputs/ |

The builder validated these fields (check C2-schema). The finaliser checks the 00 header.

## Open decisions (not resolved)
- D-007/D-010
- D-009
- N-017
- N-018
- Decision requests DR-01..DR-03 (10).

**No scientific claim is approved.** No algorithmic novelty is inferred. Δ_L2 = P(CAUTION) is not interpreted as a governance or safety effect.

## Files
| File | Contents |
|---|---|
| 01 | Sources |
| 02 | Execution log and deviations |
| 03 | RQ clauses |
| 04 | CLM eligibility |
| 05 | FND/EXP inclusion |
| 06 | Baseline identity |
| 07 / 07b | Prior art / passage plan |
| 08 | Stress test |
| 09 | Domain boundary |
| 10 | Open decisions and barriers |
| 11 | Claim release |
| 12 | Synthesis |
| 13 | Limitations and non-claims |
| 14 | Reproducibility |
| 15 | Claims JSON |
| 16 | Integrity |
| 17 | External working files |
