# J1_DSC07_EVIDENCE_v0.1: A18.1 Steps 2–4 report-to-artifact audit

**Task:** J1_DSC07_TASK_v0.2 (ChatGPT; J1–J12 incorporated).
**Approval:** N-030 / **D-023**, by the researcher on 2026-11-22 at 20:19 +08:00. One local commit of new files under `journal1/evidence-review/dsc07/` is permitted. No push, merge or frozen change.
**Executor:** Claude (local agent). **Status:** submitted for ChatGPT independent review. **All scientific claims remain UNAPPROVED. Pass 3 remains HELD.**
**Base:** branch `j1/manuscript-v2-evidence-review`, HEAD `2b916aed49f9e30f991813c12f53432153143fb9`. The DSC-07 commit SHA is recorded in the Review Ledger; it cannot appear inside the files it commits.

## Scope
- **Claim-indexed (100% coverage):**
  - R2 `research_audits/A18_1_step2_20261121/10_A18_1_STEP2_AUDIT_REPORT.md`
  - R3 `research_audits/A18_1_step3_20261121/10_A18_1_STEP3_REPORT.md`
  - R4 `research_audits/A18_1_step4_20261121/11_A18_1_STEP4_REPORT.md`
- **Supporting:** every other file in the three folders, inventoried, hashed and consulted where a report relies on it, plus the cited sources (text only).
- **Verification basis:** saved A18.1 artefacts and accepted P1/P2 outputs only. No classifier, `g_t`, original audit script, raw-data reconstruction or import of any A18.1 Python file.

## Results
- **Coverage.** All three reports were read in full. 361 audit units cover 643/643 numeric tokens on claim-bearing lines; 0 non-structural lines are unindexed (05; outputs/dsc07_summary.json).
- **Outcomes.** 269 MATCH · 27 QUALIFY · 8 CONTRADICTED · 1 UNSUPPORTED · 2 INDETERMINATE · 54 NOT_CHECKABLE. R2: 86/8/2/0/0/19. R3: 87/8/3/0/1/20. R4: 96/11/3/1/1/15.
- **No headline figure is contradicted.**
  - 531/9,135 and 266/5,935, the identities, the attribution (518/13, 253/13), the daylight-only rates and the sensitivity envelope all match saved artefacts.
  - Window figures are also corroborated by P1/P2.
  - The daylight denominators 5,536 = 0 + 55 + 3 × 1,827 and 3,594 = 0 + 33 + 3 × 1,187 are derived from the P2 per-slot counts.
- **Common period.** 383/5,935 = 6.4532% is an IMPORTED_FROZEN_RESULT. It exists only in the Path B output; Path A's 6.45% is consistent only with 383.
- **Discrepancies.** 21 (3 Medium, 13 Low, 5 Info), all wording, scope or provenance:
  - **Medium:** Step 3 parity framing (35 original-code / 27 expectation fixtures, PRIMARY-only parity); Step 4 Path B reusing the Step 3 transcription; the common-period and decomposition status.
  - **Contradicted sentences:** "80 rows" (82); Table C total (rows sum to 61); "120 dates" (1,827); "every scalar fixture" (3 lack an original result); "≤ 0.05 km" (0.052); "two independent paths" for all 34 rows (6 single-path); "threshold sits above the observed range" (max 21.80 kn); the Step 2 manifest hashing outputs consistently (DSC-06).
- **Integrity.** 77 of 78 manifest entries match (the DSC-06 mismatch is preserved). The 755-file frozen tree and caches are identical before and after. This is BYTE-STABILITY_ONLY; RUN_PROVENANCE_UNVERIFIED.

## Files
| File | Content |
|---|---|
| 00_README.md | this file |
| 01_SOURCE_MANIFEST.csv | 61 files: role, bytes, SHA-256, Git blob, first and last commit, manifest status, access mode |
| 02_EXECUTION_LOG.md | commands, times, integrity and cache controls |
| 03_REPORT_CLAIM_INDEX.csv | 361 units: locator, ≤ 120-character excerpt, claim, type, tokens, outcome, tier |
| 04_CLAIM_VERIFICATION.csv | per unit: checks, results, outcome, override, tier, severity, RQ, note |
| 05_REPORT_COVERAGE_MATRIX.csv | every line of R2–R4: kind, coverage status, units, numeric-token coverage |
| 06_DISCREPANCIES.csv | DSC07-01..21 |
| 07_CORRECTED_WORDING_PROPOSALS.md | W-01..W-18 (proposals only) |
| 08_INDEPENDENT_RECOUNTS.csv | RC-01..RC-41 arithmetic over saved outputs |
| 09_MANIFEST_AND_HASH_CHECKS.csv | all 28 + 25 + 25 manifest entries, plus 5 uncovered files |
| 10_CROSS_REPORT_AND_RQ_MATRIX.csv | cross-report conflicts, P0/P1/P2 cross-checks, negative findings, RQ/CLM eligibility |
| 11_LIMITATIONS.md | limits, including unit granularity and imported results |
| 12_CLAIMS.json | D7C-01..09 candidate claims; withheld; prohibited extrapolations |
| 13_REPRODUCIBILITY.md | commands, determinism, 383 and daylight derivations |
| checks/ | dsc07_hash_tree.py, dsc07_facts.py, dsc07_build.py, dsc07_units_r2/r3/r4.py |
| logs/ | integrity before/after, caches before/after, git_provenance.tsv, build stdout/stderr/time |
| outputs/ | dsc07_summary.json, dsc07_units_evaluated.json, coverage_gaps.json |
| SHA256SUMS.txt | all files except itself |
