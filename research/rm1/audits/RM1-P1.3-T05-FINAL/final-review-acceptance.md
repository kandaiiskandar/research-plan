# RM1-P1.3-T05 — Final Scientific Review Acceptance Record

**Date:** 2026-12-06 · **Recorded by:** Claude, on the researcher's instruction · **Review:** ChatGPT scientific review; separate researcher approval for registration and commit · **Decision ID:** D-RM1-011
**Subject:** `research/rm1/audits/RM1-P1.3-T05/` (40 files; manifest `SHA256SUMS.txt` = `b78d47248da9bea1bcba3f410e9b5e59f60eb3c5c15f175c9640b4ec16261636`, 39/39 entries OK).
**The original T05 audit reports are not altered by this record.** Where it qualifies their wording, this record governs (§7; `UNRESOLVED-REGISTER.csv` CX-08).

---

## 1. Decision

RM1-P1.3-T05 is **accepted with scientific qualifications T05-Q01 to T05-Q10**, as a controlled historical reproduction and SGR baseline-verification deliverable for M1d-Q v1.6. v1.4 and v1.5 were inspected statically.

**Not approved:** any operational safety claim, original mechanism or research novelty. **RM1 — Computational Limitation Established: NOT ACHIEVED.**

## 2. Independent verification scope

| Verifier | Scope | Result |
|---|---|---|
| Claude (T05) | Exact re-execution of v1.6 and its 14 tests; 1,392 comparison rows; 1,660 independently recomputed bounds; supplementary harness; iteration-convention index analysis (81 rows) | 693 / 694 leaves exact (the exception is `elapsed_seconds`); all bounds agree to ≤ 2.6 × 10⁻¹⁵ |
| ChatGPT (review) | 10 uploaded audit-file hashes; 3 archive hashes; 51 archive-member hashes (15 v1.4, 19 v1.5, 17 v1.6); the original SGR implementations; all 1,392 comparison rows; all 114 historical search-trace bounds; all 1,410 enumerated threshold bounds; the supplementary harness and its checksum; the 81-row iteration-convention analysis | Verified |
| ChatGPT (additional) | Corrected-convention replay of the SGR search from saved threshold-level counts (§3) | Reported values, independently confirmed by Claude (§3) |

## 3. Supplementary numerical analysis: corrected-convention replay

**Status:** supplementary numerical analysis over the **saved T05 threshold-level calibration counts only**. No experiment was re-run, no M1d-Q code was imported, and nothing here is a new historical experimental result.

**What is held fixed:** the synthetic environment, advisor, composite eligibility rule, calibration population (m = 650), sentinel index block, and the total δ = 0.0125 per configuration.

**What it is not:** the ceiling replay applies the **published index conventions** within the project's adapted selection structure. It is **not** a source-faithful reproduction of the complete published SGR method.

**Validation:** the floor replay reproduces all four saved historical v1.6 traces exactly (indices, n, k, bounds to 10⁻¹², pass flags).

| Convention | Iterations | Midpoint | Per-test δ |
|---|---|---|---|
| Historical v1.6 | ⌊log₂ 650⌋ = 9 | ⌊·⌋ | 0.0125/9 |
| Published index conventions (Algorithm 1, lines 4–5, arXiv:1705.08500v2 p. 4) | ⌈log₂ 650⌉ = 10 | ⌈·⌉ | 0.0125/10 |

**E2_cumulative, no_acquire.** ChatGPT's values are in brackets; Claude's are independent, to ≤ 4.2 × 10⁻⁸ against 7-figure rounding.

| Quantity | Floor (historical) | Ceiling (published conventions) |
|---|---|---|
| First candidate | n 326, k 6, U 0.0529852210 [≈ 0.0529852] | n 325, k 6, U 0.0535981903 [≈ 0.0535982] |
| Second candidate | n 164, k 2, U 0.0643 | n 163, k 2, U 0.0654303588 [≈ 0.0654304] |
| Final candidate | n 3, k 0, U 0.8884278417 [≈ 0.8884278] | n 1, k 0, U 0.99875 [0.99875] |
| Passing search iterate | none | none |
| Enumerated thresholds passing the individual numerical criterion | 80 (at 0.0125/9) | 74 (at 0.0125/10) |
| Maximum numerically passing coverage | 377/650 = 0.58 (n 377, k 7, U 0.049933) | 318/650 = 0.48923077 (n 318, k 5, U 0.0498813479 [≈ 0.04988135]) |
| Was the maximum visited by the search? | no | no |

**Other configurations:**

| Configuration | Floor | Ceiling |
|---|---|---|
| M1c (both modes) | 0 numerical passes | 0 numerical passes |
| E2 always-acquire | returns the sentinel candidate (n 448, k 6) | returns the sentinel candidate (n 448, k 6) |

Repeated bound evaluations in E2 always-acquire, beyond the first evaluation of each distinct threshold value: **7 of 9** under floor (2 distinct values) and **8 of 10** under ceiling (2 distinct values).

Files: `corrected-search-replay.csv` (76 rows), `corrected-threshold-summary.csv` (8 rows), `corrected_search_replay.py`. The script regenerates both CSVs byte for byte.

## 4. Qualifications

**T05-Q01 — Source fidelity.** Historical v1.6 is an **adapted** SGR implementation, not a literal reproduction. The published iteration and midpoint conventions use ceiling operations; v1.6 uses floor operations.

**T05-Q02 — Search limitation.** The corrected-convention replay **also** misses passing threshold values in E2 no-acquire. This supports a potential bisection-search limitation beyond the historical rounding discrepancy. Its generality across other environments, advisors and candidate families is **unverified**.

**T05-Q03 — Enumeration is not certification.** The 80 and 74 numerical passes are exploratory. Applying a per-iteration significance allocation to every enumerated threshold gives **no simultaneous statistical validity** across the enumerated family. These thresholds are **not** formally certified policies.

**T05-Q04 — Adaptive validity.** Allocating δ correctly over the executed tests does not by itself establish validity for adaptively selected thresholds. The validity of the published Theorem 3.2 stays **unresolved** in this review. It has **not** been disproved.

**T05-Q05 — Threshold values vs distinct admission sets.** The sentinel threshold (−1e100) and the minimum admitted calibration confidence can induce identical calibration admission sets. In E2 always-acquire, SGR's sentinel and the grid's θ = 0.00292 both admit 448 / 6 on calibration, but 580 and 572 respectively on verification. Threshold values, distinct calibration sets and deployment policies are distinguished.

**T05-Q06 — Repeated evaluations.** The historical E2 always-acquire search executes nine bound evaluations over two distinct threshold values, so seven are redundant beyond the first evaluation of each. Caching is an implementation improvement, not an independent novelty claim.

**T05-Q07 — Historical evaluation reuse.** Confirmed from saved results: v1.6's verification indices 0–849 of `selection` were used as verification in v1.3, v1.4 and v1.5 (n = 1,000 each). Calibration, train and test splits overlap similarly. Within-version split separation is distinct from independence across research development.

**T05-Q08 — Zero admission.** A zero-coverage fallback is not a conditional-risk certificate and does not establish operational safety. Where the code evaluates a fallback that admits nothing, the record is: **no selected substantive policy was available for verification**. This applies to M1c × 2 modes and E2 no_acquire under SGR, and to M1c × 2 modes under the grid.

**T05-Q09 — Strong exhaustive-search comparator.** A future benchmark must consider optimised threshold enumeration (sorting plus cumulative counts) and must not assume that a naive repeated scan is the strongest exhaustive implementation. Search complexity, statistical bound-evaluation cost and simultaneous statistical validity are to be separated.

**T05-Q10 — Baseline readiness.** Historical v1.6 stays in **Category E**: an implementation requiring correction before adoption, with an unresolved adaptive statistical guarantee. It is **not** to be adopted as a guarantee-matched baseline without a separate approved specification.

## 5. Limitation-register extensions

These continue `RM1-T01::CL-01…17` and `RM1-T04::CL-18…25`, and are qualified as `RM1-T05::CL-26…32`. **None establishes an original research gap.**

| ID | Finding | Evidence | Classification |
|---|---|---|---|
| RM1-T05::CL-26 | Historical reversed binary-search direction (v1.4; corrected in v1.5; preserved in v1.6) | v1.4 saved trace; v1.5 toy audit; T05 historical audit C1 | Implementation defect (historical, superseded) |
| RM1-T05::CL-27 | Iteration and midpoint conventions that differ from the published ones (⌊log₂ m⌋, ⌊·⌋ midpoint), with the floor rule attributed to the paper | Source correspondence S1, S2, S12; Algorithm 1 lines 4–5 | Implementation deviation and documentation defect |
| RM1-T05::CL-28 | Repeated evaluation of identical threshold policies (sentinel block; 7 / 9 redundant in E2 always-acquire) | Saved trace; T05-Q06 | Implementation inefficiency (conservative for δ) |
| RM1-T05::CL-29 | Unresolved validity for adaptive, order-statistic thresholds (Theorem 3.2's sketch treats g_i as fixed) | Statistical audit §2; arXiv v2 p. 5 | Unresolved (mathematical clarification required) |
| RM1-T05::CL-30 | Binary-search miss under non-monotone certification bounds (E2 no-acquire; also under the published-convention replay) | Saved trace; threshold enumeration; §3 replay | **Potential mechanism-level limitation**, supported by one reproduced synthetic configuration and a corrected-convention numerical replay. **Not established; not an original research gap** |
| RM1-T05::CL-31 | Calibration-dependent finite-grid threshold construction (32 quantiles of calibration κ) | `v14.finite_grid`; baseline comparison §1 | Experimental design limitation (cf. CL-18/19) |
| RM1-T05::CL-32 | Cross-version evaluation reuse (confirmed from saved sizes) | Statistical audit §3; T05-Q07 | Experimental design limitation (cf. CL-20) |

## 6. Provisional research candidate

**RM1::D5 — Efficient Non-Monotonic Risk-Constrained Policy Search. Status: PROVISIONAL.**

> Research investigation question: Can an AI admission mechanism efficiently locate useful risk-admissible policies under non-monotonic empirical certification bounds while preserving a valid statistical guarantee and controlling calibration and computational costs?

D5 complements D1, D2 and D4. **It is not the selected PhD contribution.** It is motivated by CL-30 and is subject to T05-Q02, Q03, Q04 and Q09. D4 remains undefined in the research register (AI-01).

## 7. Wording in the T05 reports superseded or qualified by this record

| T05 location | Wording | Governing qualification |
|---|---|---|
| Statistical audit §4.2; reproduction report §0 | "80 passing thresholds" / "passing candidates" | **Numerically passing (exploratory)**, not certified (Q03) |
| Statistical audit §4.1; reproduction report | "0 / 0, U = 1 (vacuous)" verification rows | **No selected substantive policy was available for verification** (Q08) |
| Baseline readiness §6 | the bisection-miss argument "under both conventions" by logic | Now also supported by the numerical corrected-convention replay (§3; Q02) |
| Baseline readiness §2 | lists the update direction and other components as reusable | Subject to Q09 (exhaustive-search comparator) and Q10 (no adoption without a specification) |

## 8. Evidence status — M1DQ-E::v1.6

| Dimension | Status |
|---|---|
| Computational reproduction | **YES** (exact, T05) |
| Arithmetic verification | **YES** (Claude T05 and ChatGPT review) |
| Source fidelity | **ADAPTED** (Q01) |
| Mathematical validity | **PARTIAL**: fixed-policy calculations supported; adaptive guarantee unresolved (Q04) |
| Historical pre-specification | **UNVERIFIED** |
| External validity | **UNVERIFIED** |
| Scientific claim approval | **NO** |

## 9. Preserved artefacts

| Directory | Manifest |
|---|---|
| `audits/RM1-P1.3-T05/` | 39 / 39 OK, 0 unlisted; `b78d4724…261636` |
| `audits/RM1-P1.3-T05-FINAL/` | see its `SHA256SUMS.txt` |
| `evidence/m1dq/` (v1.4 `e3425e2e…`, v1.5 `83ebfcd7…`, v1.6 `100b1614…`) | 22 / 22 OK, unchanged |

## 10. Status of P1.3

The P1.3 historical reproduction tasks (T03, T04, T05) are **completed with qualifications**. P1.3 consolidation remains subject to final scientific review. T06 has not been started. No search algorithm was implemented.
