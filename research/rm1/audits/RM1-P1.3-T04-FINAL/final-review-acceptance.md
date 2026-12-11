# RM1-P1.3-T04 — Final Scientific Review Acceptance Record

**Date:** 2026-12-06 · **Recorded by:** Claude, on the researcher's instruction · **Review:** ChatGPT scientific review; separate researcher approval for registration and commit · **Decision ID:** D-RM1-010
**Subject:** `research/rm1/audits/RM1-P1.3-T04/` (39 files; manifest `SHA256SUMS.txt` = `8e872224dfc952fce35cfd2d432a25f75ae864cc1ac4b25b88eaea8130bcabc1`, 38/38 entries OK).
**The original T04 audit reports are not altered by this record.** Where this record qualifies their wording, this record governs (see §6, and `UNRESOLVED-REGISTER.csv` CX-07).

---

## 1. Decision

RM1-P1.3-T04 is **accepted with scientific qualifications T04-Q01 to T04-Q09**, as a controlled historical reproduction and baseline-verification deliverable for M1d-Q v1.3.

**Not approved:** any original mechanism, any operational safety claim, any research novelty. **RM1 — Computational Limitation Established: NOT ACHIEVED.**

## 2. Independent verification scope

| Verifier | Scope | Result |
|---|---|---|
| Claude (T04) | Exact re-execution of v1.3 and its 12 original tests; field-by-field comparison (11,082 rows); independent recomputation of 980 candidates, 5 verification bounds and 16 minimum-n values; supplementary instrumentation of candidate-level counts | 5,533 / 5,534 JSON leaves exact (the exception is `elapsed_s`, wall-clock); 980 / 980 decisions agree (maximum CP difference 6.66 × 10⁻¹⁶) |
| ChatGPT (review) | All 11 deliverable files; the 9 uploaded audit evidence-file hashes; the v1.3 ZIP hash; all 14 bundle-member hashes; all 11,082 comparison rows; all 980 candidate calculations; all 5 verification bounds; all 16 minimum-n calculations; the original `evaluate_v13.py` | Agreement to ordinary floating-point precision |

## 3. Qualifications

**T04-Q01 — Calibration-dependent families.**
- The acquisition cutoffs of `boundary_50` and `uncertainty_50` are computed from calibration covariates.
- The rejection thresholds of `selective_reject` are calibration quantiles.
- This violates the fixed-policy, or independently constructed, candidate-family assumption of the T03-R01 conditional binomial proof.
- The fixed-family LTT guarantee is therefore **not established** for these three calibration procedures.
- It is **not** asserted that their actual FWER exceeds the target. A separate validity argument would be required.

**T04-Q02 — Numerical passes vs justified certificates.** Of the 28 adjusted E2 calibration passes:
- **19** belong to code-fixed families: `no_acquire` 2, `always_acquire` 8, `random_50` 9.
- **9** belong to calibration-dependent families: `boundary_50` 6, `uncertainty_50` 3.

The term **numerical certification-rule pass** is used wherever formal statistical validity has not been established. Historical pre-specification remains unverified for **all** policy families.

**T04-Q03 — Verification independence.**
- A calibration-dependent construction does not by itself invalidate a later fixed-policy test on genuinely independent verification data.
- However, historical verification-set reuse and cross-version design adaptivity (T04-X3) remain unresolved.
- Within-version split separation is distinguished from independence across the whole of research development.
- Historical verification is **not** described as unconditionally independent confirmatory evidence.

**T04-Q04 — Multiplicity diagnostics** (independently verified):

| Set | Adjusted passes | Unadjusted passes (α = 0.05) |
|---|---|---|
| M1c, all candidates | 0 / 490 | 4 / 490 |
| E2, all candidates | 28 / 490 | 117 / 490 |
| E2 `selective_reject` | 0 / 245 | 36 / 245 |

Unadjusted counts are exploratory diagnostics. They give no simultaneous familywise certification.

**T04-Q05 — Statistical power.**
- Different observed violation counts explain different test outcomes at comparable eligible sample sizes. They do **not** by themselves establish differences in statistical power.
- Power must be defined relative to an assumed population risk, eligibility distribution, sample size and testing procedure.

**T04-Q06 — Environment-specific attribution.**
- M1c and E2 differ in several components at once.
- No individual contributing factor is excluded solely on the basis of similar aggregate eligibility, AUC, candidate grid or resource-budget statistics.
- All causal explanations stay **untested hypotheses**.

**T04-Q07 — Information and resource parity.**
- The observed request rates and unequal acquisition budgets are preserved: 0, 1.0, 0.514 / 0.525, 0.500 / 0.489, 0.376 / 0.354, 0 (calibration / verification).
- No equal-cost superiority is claimed among acquisition methods.
- The historical 50 ms deadline is synthetic and inactive in this experiment.

**T04-Q08 — Source-aligned LTT baseline.**
- The **fixed-policy** components of v1.3 are mathematically consistent with LTT-Bonferroni under explicit assumptions.
- The **calibration-dependent** components need correction, or a separate validity proof, before adoption as a valid baseline.
- v1.3 is **not** a source-faithful reproduction of the published LTT experiments.

**T04-Q09 — Reproduction scope.**
- Exact numerical reproduction is distinct from mathematical validity and from external validity.
- The supplementary candidate-level outputs (`results/instrumented/`) are **newly instrumented results**, not recovered historical candidate-level outputs.

## 4. Registered numerical results

| Category | Result | Basis |
|---|---|---|
| **Supported under fixed-policy assumptions** (IID episodes; code-fixed family; per-problem Bonferroni FWER) | E2 calibration selections: `no_acquire` margin 0.000 (n 223, k 2, U(α/49) 4.922%); `always_acquire` −0.100 (342, 5, 4.723%); `random_50` −0.100 (323, 4, 4.496%) | T03-R01 proof adapted to episode level; LTT Theorem 1 + Proposition 2 |
| **Supported under fixed-policy assumptions** (fixed selected λ; within-version independent split; global Bonferroni over 12 checks) | Verification: `always_acquire` 685 / 17, U(α/12) 4.503%, **pass**. `no_acquire` 455 / 13, 5.600%, fail. `random_50` 667 / 20, 5.198%, fail. Both fails are insufficient evidence (unadjusted U 4.504% and 4.327%) | Exact binomial; subject to T04-Q03 on historical reuse |
| **Numerical certification-rule pass** (validity not established, T04-Q01) | E2 calibration: `boundary_50` −0.100 (318, 3, 4.035%); `uncertainty_50` −0.025 (253, 2, 4.349%) | Arithmetic exact; family calibration-dependent |
| **Fixed-policy test after a calibration-dependent selection** (T04-Q03) | Verification: `boundary_50` 638 / 16, 4.628%, pass; `uncertainty_50` 522 / 12, 4.634%, pass | The policy is fixed before verification. Historical reuse unresolved |
| **No selection** | **7 verification outcomes NOT_EXECUTED_NO_SELECTION**: M1c × 6 policies, and E2 `selective_reject`. These are not failed tests | Empty certified set |
| Minimum eligible n (one-sided exact test, target 5%) | k = 0…3: α 0.05 → 59 / 93 / 124 / 153; α/12 → 107 / 150 / 187 / 221; α/49 → 135 / 181 / 220 / 256; α/245 → 166 / 215 / 257 / 295 | Exact arithmetic (16 values) |

Failure to certify is not evidence that population conditional risk exceeds 5%.

## 5. Limitation-register extensions

These continue the numbering of `RM1-T01::CL-01…17` (defined in `audits/RM1-P1.3-T01/RM1-P1.3-T01-computational-readiness.md`, unchanged). The new entries are qualified as `RM1-T04::CL-18…25` and defined here. **None establishes an original mechanism-level computational limitation.**

| ID | Finding | Evidence | Classification |
|---|---|---|---|
| RM1-T04::CL-18 | Acquisition cutoffs of `boundary_50` / `uncertainty_50` are medians of calibration covariates | T04-X2; code `evaluate_v13.run` | Experimental design limitation; statistical validity not established (T04-Q01) |
| RM1-T04::CL-19 | The rejection grid of `selective_reject` is calibration quantiles of estimated σ | T04-X2; code `best_from_calibration` | Experimental design limitation; statistical validity not established (T04-Q01) |
| RM1-T04::CL-20 | Historical evaluation-split reuse: v1.0–v1.2 use the same seed and split keys, and at default sizes their verification sets overlap v1.3's | T04-X3; code `evaluate_v10/11/12.run` | Experimental design limitation; unresolved (whether defaults were used is unrecorded) |
| RM1-T04::CL-21 | Unmatched acquisition budgets ("50%" policies request 37.6–51.4%) | T04-X5; instrumented request rates | Experimental design limitation (T04-Q07) |
| RM1-T04::CL-22 | Multiplicity cost of larger candidate families: E2 `selective_reject` 0 / 245 adjusted vs 36 / 245 unadjusted; zero-event minimum n 166 vs 135 | TR-36, TR-39 | Statistical feasibility limitation (known property of Bonferroni) |
| RM1-T04::CL-23 | Environment-dependent certification outcomes (M1c 0 / 490 vs E2 28 / 490 adjusted) at comparable eligible n | TR-35; environment comparison | Observed outcome. Causes untested (T04-Q05, Q06) |
| RM1-T04::CL-24 | Historical E2 misdescription: E2 observations are computed from E2 loads, and only the policy's public forecasting parameters are M1c's | T04-X1; `e2_construction_check.json` | Documentation defect in the historical report |
| RM1-T04::CL-25 | E2 verification conditional risk (2.30–3.00%) is above calibration risk at the selected λ (0.79–1.46%) | Policy-level summary | Unresolved observation (split variation and/or selection optimism; untested) |

## 6. Wording in the T04 reports superseded by this record

| T04 location | Superseded wording | Governing qualification |
|---|---|---|
| Reproduction report §5 table, statistical audit §5.1 | "calibration certificate" / "guarantee applies to calibration (qualified)" for `boundary_50`, `uncertainty_50` | **Numerical certification-rule pass** (Q01, Q02) |
| Reproduction report §0 item 4, statistical audit §4 | "every verification certificate unaffected"; verification as independent confirmation | Within-version separation only; historical reuse unresolved (Q03) |
| Environment comparison §2–§3 | "Excluded" (action availability, grid, resource budgets) and "Not the explanation" (eligibility), based on aggregate statistics | No single factor excluded on aggregate statistics; all are hypotheses (Q06) |
| Environment comparison §2 | "Power is the mechanism through which…" | Observed counts explain the outcomes; power is not established (Q05) |
| Reproduction report §7 | "certification succeeds" (E2), unless qualified by family | Numerical passes, split by family (Q02) |

## 7. Future baseline requirements (recorded, not implemented)

| ID | Requirement |
|---|---|
| RM1-T04::FB-01 | Construct all acquisition and rejection cutoffs on independent training data, or pre-specify them |
| RM1-T04::FB-02 | Freeze candidate policies before calibration |
| RM1-T04::FB-03 | Introduce a fresh evaluation namespace after protocol approval |
| RM1-T04::FB-04 | Declare the estimand and the FWER scope |
| RM1-T04::FB-05 | Match acquisition budgets, or account for them explicitly |
| RM1-T04::FB-06 | Define statistically adequate calibration populations by power calculations |
| RM1-T04::FB-07 | Preserve the synthetic-reference limitations |
| RM1-T04::FB-08 | Compare existing valid testing procedures under matched guarantees |

## 8. Evidence status — M1DQ-E::v1.3

| Dimension | Status |
|---|---|
| Computational reproduction | **YES**: exact (T04) |
| Arithmetic verification | **YES**: Claude T04 and ChatGPT review |
| Mathematical validity | **PARTIAL**, qualified by policy family: supported under assumptions for `no_acquire`, `always_acquire`, `random_50`; **not established** for `boundary_50`, `uncertainty_50`, `selective_reject` calibration |
| Historical pre-specification | **UNVERIFIED** |
| External validity | **UNVERIFIED** (synthetic generator and researcher-defined labels) |
| Scientific claim approval | **NO** |

## 9. Preserved artefacts

| Directory | Manifest | SHA-256 of manifest |
|---|---|---|
| `audits/RM1-P1.3-T04/` | 38 / 38 OK, 0 unlisted | `8e872224dfc952fce35cfd2d432a25f75ae864cc1ac4b25b88eaea8130bcabc1` |
| `audits/RM1-P1.3-T04-FINAL/` | this record | see its `SHA256SUMS.txt` |
| `evidence/m1dq/` (incl. v1.3 bundle `c14f4a84…ba52`) | 22 / 22 OK | unchanged |

## 10. Not started

T05 has not been started, v1.6 has not been executed, and no new experiment has been run. Awaiting separate instructions.
