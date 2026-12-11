# 12 Limitations

1. **Result provenance.** Window state numerators depend on the original code: Step 4 Path A, the Path B Step 3 transcription and the P2 canonical-code conformance recheck. Only the denominators were counted independently (P1). P3's 93 checks and P4's new arithmetic are arithmetic over saved results, not independent experimental reproduction (D-026 condition 9).
2. **Imported quantities:**
   - 383/5,935;
   - the all-hours state splits;
   - the P0-only all-daylight shares and all-hours g_w counts;
   - the fixed-upper slope endpoints;
   - the EXP-18 transitions;
   - the 201 days / 85-123 events (NOT_VERIFIED).
3. **Non-deployment.** There is no integrated pipeline, the operational fail-safe is not implemented, and the prototype output is synthetic.
4. **Not IID.** Hourly records are serially correlated. There is no confidence interval, test or effective-sample estimate.
5. **No ground truth.** There are no safety labels, incident data, AIS trips, fisher behaviour, issued-forecast archive or expert-confirmed thresholds.
6. **Threshold authority.**
   - The wave bands are LOA-sourced and applied to a GRT class.
   - The 10.0 mm/hr boundary is non-MET.
   - The 2.8 m boundary is ungrounded.
   - The night policy is researcher-defined.
   - The source-vs-designer inventory is withheld (N-017).
7. **Literature validation gap.** Gao 2024 and Rahim et al. 2024 were confirmed present as cited rationale only, in two documents (K4). They were not assessed.
8. **Partial reading.** Frozen code and documents were read only at the cited line ranges (01). Appendix C was read at theorem statements, not as full proofs.
9. **Supervisor RQ authority is unresolved** (D-007, D-010).
