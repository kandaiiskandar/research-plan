# 10 — Change Log: P0 v0.1 → v0.2

Prepared 2026-11-22 by Claude (local agent). Agent-reported; not independently reviewed.
**Basis:** ChatGPT review `J1_P0_REVIEW_CHATGPT_v0.1` (recommendation REVISE, corrections C-01 to C-10) and the researcher's decisions of 22 Nov 2026 (D-012 REVISE; D-003 and D-004 baseline and branch; D-008 slope; DSC-04 inventory; C-08 Drive check). The ledger entries for these decisions are pending the researcher's confirmation.
**v0.1** is unchanged in `../p0/` at commit `cdb096f`. To see every textual difference:

```
git diff --no-index journal1/evidence-review/p0 journal1/evidence-review/p0_v0.2
```

All amendments to existing files were applied by `checks/v02_build.py`. Each edit is an exact replacement that must match once, or the script stops before writing. The full machine-readable record is `checks/v02_build_changes.csv` (78 records). The table at the end of this file lists every record. Files in that record are named by their v0.1 source; the three dossiers are written to `_v0.2.md` names.

## Summary by correction

### C-01 — Verification tiers
- **Before:** five findings (FND-01, 02, 03, 14, 18) carried `REPRODUCED_3_PATHS`, without saying which paths, or that the P0 recount imports canonical `g_t`.
- **After:** that label is replaced by "T1 original script, T2b A18.1 Step 4 Path B, T3 P0 CHK-05 (T3 imports canonical g_t)". A `verification_tier` column is added to every finding. Tiers T1, T2a, T2b, T3 and T4 are defined in `00_README.md`, including what each is and is not independent of. T4 (ChatGPT, inspected not executed) is marked on the findings the review confirmed: FND-01, 02, 03, 15, 18, 20, 37. The dossier verification columns use the same codes.
- **Not changed:** the v0.1 labels in `../p0/`, which are frozen.

### C-02 — RQ1 designer-choice enumeration (DSC-04)
- **New file** `08_Source_vs_Designer_Inventory.csv`: 34 elements (SD-01 to SD-34). Each has a source class (SOURCED_OFFICIAL, SOURCED_LITERATURE, DESIGNER_DERIVED, RESEARCHER_DEFINED, INHERITED_MECHANISM, IMPLEMENTATION_DEFINED, DATA_CONFIGURATION, OPEN_PARAMETER), an authority or basis, source and code locators, four yes/no effect columns (formal contract, classification, evaluation, reporting), and the measured effect on the headline where a sensitivity result exists.
- Many elements are mixed: a sourced value applied through a designer choice (for example SD-08, the Jeong & Im onset for ≤ 10 m LOA applied to a < 10 GRT class). The source class records that mix in words rather than forcing a binary.
- **No count of load-bearing choices is asserted**, as the researcher instructed.
- **CLM-08 is now WITHHELD** and rewritten to point at the inventory. The RQ1 dossier's candidate answer for the second clause now describes the inventory instead of the inconsistent v0.1 counts. FND-29 points to the inventory.

### C-03 — Wave-onset slope (DSC-02, decided as D-008)
- **Before:** the slope was "−1.2 or −1.4 depending on sweep", and CLM-02 was blocked until one was chosen.
- **After:** both are preserved with their definitions. (i) Secant between endpoint configurations (O_C, O_U) = (0.75, 1.25) m and (1.25, 1.5) m, which moves both boundaries: −1.221 (PRIMARY) / −1.252 (RESOLUTION) pp per 0.05 m of O_C. (ii) O_C swept from 0.80 to 1.25 m with O_U fixed at 1.25 m: −1.422 / −1.378. The lock's −1.4 is (ii); the AAI paper's −1.2 is (i). Neither is a universal slope.
- CLM-02's block is lifted. The range (5.67–9.56% / 4.26–6.64%) is the reported result, and a per-step figure may only be quoted with its sweep. The RQ2 candidate answer now leads with the range.

### C-04 — PRIMARY vs RESOLUTION decomposition
- **Before:** CLM-03 said the wave-model change "contributes +1.97 points" and the shorter record "−0.64 points". FND-12 called them a "wave-model effect" and a "record-length effect". EXP-03 aimed to "separate" the two.
- **After:** all three are described as sequential, order-dependent descriptive contrasts under the stated alignment. Wave product, model grid and wind-wave co-location change together, so neither term is a causal attribution to resolution or an isolated wave-model effect. The numbers are unchanged: +1.9713, −0.6404, net 1.3309 pp.

### C-05 — RQ3 transferability
- **Before:** FND-18, CLM-06 and the RQ3 dossier said the five-component structure "stays/remains defensible as a transferable specification" or "does not refute transferability".
- **After:** transfer to other sites or vessel classes was **not evaluated**. The specification is designed to accommodate other conditions, but the record neither supports nor refutes transfer, and no general redundancy conclusion follows.

### C-06 — Provenance limits carried with claims
- CLM-01 to CLM-06 now carry the limit that hashes establish byte integrity only, not provider authenticity, issued-forecast availability, timestamp meaning, ground truth or safety. FND-35 and FND-36 and the three dossiers' limitation sections carry the same statement.

### C-07 — Scope gaps
- CLM-10's blocking item now cites decision D-009. DSC-09 (A18.3 absent) and the A18.4 hold are unchanged. **No gap was filled.**

### C-08 — Integrity and Git
- **New file** `09_Drive_Byte_Verification.csv`: all 22 Drive files of v0.1 were downloaded and hashed, and all 22 are byte-identical to the committed files. The native Google Sheet `06_Claims_Register` is recorded as a CONVENIENCE_COPY: outside the manifest, bytes not comparable, CSV export cell-identical to the canonical CSV (0 of 126 cells differ).
- Git: branch `j1/manuscript-v2-evidence-review` was created from `bb0dfc9`. v0.1 was committed as `cdb096f`, the re-check record as `a681090`, and v0.2 is committed separately. Nothing was pushed.

### C-09 — A18.1 report-to-artefact audit
- **Unchanged and still open (DSC-07, high priority).** v0.2 does not perform it.

### C-10 — RQ authority
- The RQ1 dossier now states that locked RQ1–RQ3 are provisional, that the older CLAUDE.md and RQ-J sets are superseded for this research chain, and that supervisor approval is not evidenced. `01_RQ_Authority_Matrix.md` is unchanged.

### New items found while preparing v0.2 (not requested by the review)
- **FND-38 / DSC-12 / SD-23:** the canonical replay drops rows with a null input after the join (`canonical_figures.py:127`) instead of resolving them to ⊥ → UNSAFE, which is what the fail-safe contract does in deployment. This removes 11 RESOLUTION hours from every denominator. It is recorded as a replay design choice, not a defect.

## Unresolved after v0.2
DSC-01 and C-10 (RQ authority) · DSC-03 (lock wording "structural zero") · DSC-05 (2.8 m) · DSC-06 (two audit-manifest mismatches) · DSC-07 and C-09 (A18.1 report audit) · DSC-09 (A18.3) · DSC-10 (duplicate A18.4) · DSC-11 (configuration of the `g_w` count) · DSC-12 (drop rule) · D-009 (A18.2 inclusion) · CLM-08 withheld pending review of the inventory.

## Every change record

| # | File (v0.1 source name) | Change ID | Description |
|---|---|---|---|
| 1 | `J1_RQ1_Evidence_Dossier_v0.1.md` | HDR | version in title |
| 2 | `J1_RQ1_Evidence_Dossier_v0.1.md` | HDR | v0.2 note; SD register added |
| 3 | `J1_RQ1_Evidence_Dossier_v0.1.md` | C-02 | FND-29 points to the itemised inventory |
| 4 | `J1_RQ1_Evidence_Dossier_v0.1.md` | NEW | FND-38 added |
| 5 | `J1_RQ1_Evidence_Dossier_v0.1.md` | C-06 | limits carried; DSC-12 noted |
| 6 | `J1_RQ1_Evidence_Dossier_v0.1.md` | C-02/C-10 | contradictions updated |
| 7 | `J1_RQ1_Evidence_Dossier_v0.1.md` | C-02 | candidate answer uses the inventory, no forced count |
| 8 | `J1_RQ1_Evidence_Dossier_v0.1.md` | C-02 | CLM-08 withheld |
| 9 | `J1_RQ1_Evidence_Dossier_v0.1.md` | C-02 | gap row updated |
| 10 | `J1_RQ2_Evidence_Dossier_v0.1.md` | HDR | version in title |
| 11 | `J1_RQ2_Evidence_Dossier_v0.1.md` | HDR | v0.2 note |
| 12 | `J1_RQ2_Evidence_Dossier_v0.1.md` | C-01 | explicit tiers |
| 13 | `J1_RQ2_Evidence_Dossier_v0.1.md` | C-01 | explicit tiers |
| 14 | `J1_RQ2_Evidence_Dossier_v0.1.md` | C-01 | explicit tiers |
| 15 | `J1_RQ2_Evidence_Dossier_v0.1.md` | C-04 | decomposition requalified |
| 16 | `J1_RQ2_Evidence_Dossier_v0.1.md` | C-06 | limits carried |
| 17 | `J1_RQ2_Evidence_Dossier_v0.1.md` | C-03 | both sweeps preserved with definitions |
| 18 | `J1_RQ2_Evidence_Dossier_v0.1.md` | C-03/C-04 | candidate answer leads with the range; decomposition descriptive |
| 19 | `J1_RQ2_Evidence_Dossier_v0.1.md` | C-03/C-04 | claims line |
| 20 | `J1_RQ2_Evidence_Dossier_v0.1.md` | C-07 | decision reference |
| 21 | `J1_RQ2_Evidence_Dossier_v0.1.md` | C-03 | gap closed |
| 22 | `J1_RQ3_Evidence_Dossier_v0.1.md` | HDR | version in title |
| 23 | `J1_RQ3_Evidence_Dossier_v0.1.md` | HDR | v0.2 note |
| 24 | `J1_RQ3_Evidence_Dossier_v0.1.md` | C-01 | explicit tiers |
| 25 | `J1_RQ3_Evidence_Dossier_v0.1.md` | C-05/C-06 | transferability restated as not evaluated |
| 26 | `J1_RQ3_Evidence_Dossier_v0.1.md` | C-05 | candidate answer |
| 27 | `J1_RQ3_Evidence_Dossier_v0.1.md` | C-05 | candidate claim |
| 28 | `03_Experiment_to_RQ_Matrix.csv` | C-04 | EXP-03 purpose requalified |
| 29 | `04_Findings_Register.csv` | C-01 | FND-01 vague label replaced |
| 30 | `04_Findings_Register.csv` | C-01 | FND-02 vague label replaced |
| 31 | `04_Findings_Register.csv` | C-01 | FND-03 vague label replaced |
| 32 | `04_Findings_Register.csv` | C-01 | FND-14 vague label replaced |
| 33 | `04_Findings_Register.csv` | C-01 | FND-18 vague label replaced |
| 34 | `04_Findings_Register.csv` | C-01 | verification_tier column added to all rows |
| 35 | `04_Findings_Register.csv` | C-03 | FND-09.statement: both sweeps with definitions |
| 36 | `04_Findings_Register.csv` | C-03 | FND-09.verification_status: status |
| 37 | `04_Findings_Register.csv` | C-01 | FND-09.verification_tier: tier |
| 38 | `04_Findings_Register.csv` | C-04 | FND-12.statement: requalified as descriptive |
| 39 | `04_Findings_Register.csv` | C-05 | FND-18.assumptions_and_limitations: transferability not evaluated |
| 40 | `04_Findings_Register.csv` | C-02 | FND-29.assumptions_and_limitations: points to inventory |
| 41 | `04_Findings_Register.csv` | C-06 | FND-35.assumptions_and_limitations: carried with claims |
| 42 | `04_Findings_Register.csv` | C-06 | FND-36.assumptions_and_limitations: carried with claims |
| 43 | `04_Findings_Register.csv` | NEW | FND-38 added |
| 44 | `06_Claims_Register.csv` | C-06 | CLM-01.scope_limits_that_must_accompany_it: replay limits carried |
| 45 | `06_Claims_Register.csv` | C-06 | CLM-02.scope_limits_that_must_accompany_it: replay limits carried |
| 46 | `06_Claims_Register.csv` | C-06 | CLM-03.scope_limits_that_must_accompany_it: replay limits carried |
| 47 | `06_Claims_Register.csv` | C-06 | CLM-04.scope_limits_that_must_accompany_it: replay limits carried |
| 48 | `06_Claims_Register.csv` | C-06 | CLM-05.scope_limits_that_must_accompany_it: replay limits carried |
| 49 | `06_Claims_Register.csv` | C-06 | CLM-06.scope_limits_that_must_accompany_it: replay limits carried |
| 50 | `06_Claims_Register.csv` | C-03 | CLM-02.scope_limits_that_must_accompany_it: slope rule |
| 51 | `06_Claims_Register.csv` | C-03 | CLM-02.readiness: slope block lifted by D-008 |
| 52 | `06_Claims_Register.csv` | C-03 | CLM-02.blocking_items: blocking |
| 53 | `06_Claims_Register.csv` | C-04 | CLM-03.candidate_claim: descriptive wording |
| 54 | `06_Claims_Register.csv` | C-04 | CLM-03.scope_limits_that_must_accompany_it: scope |
| 55 | `06_Claims_Register.csv` | C-05 | CLM-06.candidate_claim: transferability sentence removed |
| 56 | `06_Claims_Register.csv` | C-02 | CLM-08.candidate_claim: rewritten on the inventory |
| 57 | `06_Claims_Register.csv` | C-02 | CLM-08.readiness: withheld |
| 58 | `06_Claims_Register.csv` | C-02 | CLM-08.blocking_items: blocking |
| 59 | `06_Claims_Register.csv` | C-02 | CLM-08.supporting_findings: inventory linked |
| 60 | `06_Claims_Register.csv` | C-07 | CLM-10.blocking_items: decision reference |
| 61 | `05_Discrepancies_and_Limitations.md` | C-03 | DSC-02 status |
| 62 | `05_Discrepancies_and_Limitations.md` | C-02 | DSC-04 status |
| 63 | `05_Discrepancies_and_Limitations.md` | NEW | DSC-12 added |
| 64 | `05_Discrepancies_and_Limitations.md` | HDR | version |
| 65 | `05_Discrepancies_and_Limitations.md` | C-01..C-10 | sections E and F added |
| 66 | `01_RQ_Authority_Matrix.md` | COPY | unchanged from v0.1 |
| 67 | `02_Research_Evidence_Inventory.csv` | COPY | unchanged from v0.1 |
| 68 | `checks/cited_file_hashes.csv` | COPY | unchanged from v0.1 |
| 69 | `checks/git_status.log` | COPY | unchanged from v0.1 |
| 70 | `checks/icf_recount.log` | COPY | unchanged from v0.1 |
| 71 | `checks/manifest_check.log` | COPY | unchanged from v0.1 |
| 72 | `checks/p0_icf_recount.py` | COPY | unchanged from v0.1 |
| 73 | `checks/p0_rq_text_compare.py` | COPY | unchanged from v0.1 |
| 74 | `checks/p0_small_checks.py` | COPY | unchanged from v0.1 |
| 75 | `checks/p0_small_checks_output.json` | COPY | unchanged from v0.1 |
| 76 | `checks/p0_verify_manifests.py` | COPY | unchanged from v0.1 |
| 77 | `checks/rq_compare.log` | COPY | unchanged from v0.1 |
| 78 | `07_Execution_Log.md` | COPY | v0.1 log kept; v0.2 section appended |

Files added outside the build script: `00_README.md` (rewritten for v0.2), `08_Source_vs_Designer_Inventory.csv`, `09_Drive_Byte_Verification.csv`, this change log, the v0.2 section of `07_Execution_Log.md`, and `SHA256SUMS.txt` (regenerated).
