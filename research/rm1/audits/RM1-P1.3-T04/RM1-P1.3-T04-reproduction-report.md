# RM1-P1.3-T04 — LTT-Bonferroni Baseline Verification: Reproduction Report

**Task:** RM1-P1.3-T04 · **Date:** 2026-12-06 · **Executor:** Claude (cloud workspace) · **Status:** deliverables produced; awaiting ChatGPT scientific review and separate researcher approval. **Not committed.**
**Checkpoint:** branch `j1/manuscript-v2-evidence-review`, commit `08fb64c202f9513e479d46673e3967ab46ab4186`. Milestone RM1 — Computational Limitation Established: **NOT ACHIEVED**.

## 0. Summary

1. **Reproduction.**
   - M1d-Q v1.3 was re-executed from the preserved bundle with the source unmodified.
   - The bundle SHA-256 `c14f4a84…ba52` matches the committed manifest.
   - **5,533 of 5,534 JSON leaves are identical.** The only difference is `elapsed_s` (wall-clock time).
   - A rerun without `PYTHONHASHSEED` is identical, and the stdout matches the archived `run.log` on all 14 lines.
   - All 12 original tests pass on both the historical and the reproduced results.
2. **Statistics.** All 980 candidate-level calibration decisions were recomputed independently:
   - exact rational binomial p-values;
   - Clopper–Pearson bounds by bisection on the binomial CDF;
   - the Bonferroni rule.

   The bounds agree with v1.3's own `cp_up` to within 6.7 × 10⁻¹⁶, and the certification decision matches on **all 980 candidates**. The selected configurations, and all calibration and verification bounds, reproduce exactly.
3. **LTT correspondence.** Within each (environment, policy) problem, v1.3 is mathematically an **LTT-Bonferroni conditional-risk procedure** (LTT Theorem 1 and Proposition 2, with the exact binomial p-value of LTT §3.2), followed by an extra independent verification test that is not part of LTT. This holds under the stated assumptions and with the qualifications in §5. **It is not a source-faithful reproduction of the published LTT experiments, and v1.3 does not claim to be one.** Its source code does not cite LTT.
4. **Outcomes.**
   - **M1c:** 0 of 6 policies have a certified candidate.
   - **E2_cumulative:** 5 of 6 policies have a certified calibration candidate. 3 of those 5 (`always_acquire`, `boundary_50`, `uncertainty_50`) also pass the separate 12-check verification. `no_acquire` and `random_50` pass calibration but fail verification on insufficient evidence; they would pass the same test unadjusted. `selective_reject` has no certified candidate.
5. **The M1c failures are not explained by sample size alone.**
   - Every M1c policy has 14–36 candidates with enough eligible episodes to certify if no violations were observed. All of them observed more violations than certification allows.
   - Even with **no** multiplicity correction, only 4 of the 490 M1c candidates pass at α = 0.05.
   - At matched margins, M1c's admitted violation rate (4.4–8.4% at margin 0) is roughly 5–10 times E2's (0.8–0.9%), while eligibility is similar.
   - Failure to certify is **not** evidence that population risk exceeds 5%.
6. **Discrepancies with the historical report and code:** five are documented in §4. The most consequential are:
   - the E2 environment is mis-described: observations *are* derived from E2 loads, and only the policy's public model parameters are M1c's;
   - the acquisition cutoffs and reject options are computed from calibration covariates;
   - with their code-default sizes, earlier versions (v1.0–v1.2) used the same seed and split keys, so the v1.3 "untouched verification" episodes overlap their verification sets.
7. **No scientific claim is approved. RM1 is not established. T05 has not been started and v1.6 has not been executed.**

## 1. Input verification

| Item | Value |
|---|---|
| Bundle | `research/rm1/evidence/m1dq/m1dq-risk-coverage-information-parity-v1.3.zip` (53,071 bytes, tracked, unchanged against HEAD) |
| SHA-256 (device) | `c14f4a84c0111f40482eb1d99bb4a3d2a5db493afdc23b40dfd8281ac697ba52`, which matches `evidence/m1dq/SHA256SUMS.txt` and the task's expected value |
| SHA-256 (staged copy in workspace) | identical |
| Members | 14 files (per-file hashes in the environment manifest). Unchanged after all runs |
| LR14 | `papers/sources/Learn then Test- Calibrating Predictive Algorithms to Achieve Risk Control.pdf` and its markdown conversion (read-only) |

## 2. Controlled reproduction (Task A)

The environment is the T03 venv: Python 3.13.18, numpy 2.5.5, scipy 1.18.1, jsonschema 4.26.0, Ubuntu 24.04.5 x86_64, with `OPENBLAS_NUM_THREADS=1`. The original environment (`/mnt/data/phd_synthesis/m1dq_v13/`) is not described in the bundle, so differences from it cannot be enumerated beyond "unknown versions".

| # | Command (in a copy of the bundle) | Exit | Result |
|---|---|---|---|
| 01 | `python -m unittest -v test_v13.py` (historical results file) | 0 | 12/12 OK |
| 02 | `python -c "import evaluate_v13 as v; v.run(n_cal=500,n_ver=1000,n_test=400)"` | 0 | 20.3 s, peak RSS 113,508 KiB; stdout matches `run.log` |
| 03 | `python -m unittest -v test_v13.py` (reproduced results) | 0 | 12/12 OK |
| 04 | as 02, `PYTHONHASHSEED` unset, separate copy | 0 | identical to 02 except `elapsed_s` |
| 05 | `python evaluate_v13.py` (documented default entry point) | 0 | 80/180/80 smoke run |
| 06 | `python -m unittest -v test_v13.py` (smoke results) | 1 | 11/12. `test_report_scopes` fails because the smoke file has 180 verification episodes, not 1,000. This is expected and not a reproduction failure |
| 07 | supplementary instrumentation harness (§6) | 0 | 980 candidates. Source hashes unchanged |

The effective seed is **71027**, inherited from `evaluate_v10.SEED` and recorded in `results_v13.json`.

**Deviations:**
- **D1** — the T03 timing wrapper replaces the missing `/usr/bin/time`.
- **D2** — the reported experiment is invoked with `python -c`, as report §8 states.
- **D3** — the smoke entry point was also executed, for documentation only.
- **D4** — a supplementary harness was used.
- **D5** — the historical output was renamed in the run copies, so the reproduction cannot read it.

## 3. Field-by-field comparison

`RM1-P1.3-T04-result-comparison.csv` has 11,082 rows.

| Comparison | EXACT | Tolerance (≤1e-12) | Machine-dependent | Missing | Unexplained |
|---|---|---|---|---|---|
| `results_v13.json`: historical vs reproduction | 5,533 | 0 | 1 (`/elapsed_s`: 20.319 → 19.582 s) | 0 | 0 |
| reproduction vs rerun without `PYTHONHASHSEED` | 5,533 | 0 | 1 (`/elapsed_s`) | 0 | 0 |
| `run.log` (historical) vs reproduced stdout | 14 lines | — | — | 0 | 0 |

## 4. Methodological discrepancies found

| ID | Discrepancy | Effect on outcomes | Classification |
|---|---|---|---|
| T04-X1 | The report (§1, §2, §9) says E2 keeps "primary sensor observations inherited from an episode initially generated under M1c". In the code, `observation()` and the secondary provider read `e.loads` *after* `episode_for_environment` has replaced loads, capacity and hazards. In the 20 calibration episodes checked, the E2 observation equals the value recomputed from E2 loads. What E2 inherits is the noise, sigma, age and fault streams, plus the policy's **public model parameters** (α=0.85, μ=0.55, σ=0.08). The mismatch is a forecasting-model mismatch, not an observation mismatch | None on computed numbers; changes the interpretation of E2 | Documentation defect (historical report) |
| T04-X2 | The acquisition cutoffs (`boundary_50`, `uncertainty_50`: median of a public score) and the five reject options (`selective_reject`: quantiles of estimated σ) are computed from **calibration** covariates, not labels. The `train` split is unused | The candidate family is not fixed independently of the calibration data. Calibration validity for these three policies is qualified (statistical audit §4). Verification is unaffected | Experimental design limitation (acknowledged in the report's §2 qualification) |
| T04-X3 | v1.0–v1.2 use the same seed (71027) and split keys (`calibration`, `selection`, `evaluation`) with default sizes 700/850/900 for `selection`, so the episodes are identical. v1.3's "untouched verification" (indices 0–999) is untouched *within v1.3*, but with default sizes it overlaps sets that earlier versions had already evaluated. Whether the historical runs used the defaults is not recorded in this bundle | Cross-version design adaptivity cannot be excluded. Historical pre-specification is unverifiable | Experimental design limitation / unresolved |
| T04-X4 | `evaluate_v13.SEED = 71313` is declared but never used. The default entry point runs 80/180/80, which fails the original test suite | None on reported numbers | Implementation defect (cosmetic / usability) |
| T04-X5 | `uncertainty_50` requests evidence for 37.6% of calibration episodes (35.4% verification), not 50%: the trigger score has ties at the median and the rule uses a strict `>`. `random_50` is 51.4% / 52.5%; `boundary_50` is 50.0% / 48.9% (M1c) | Acquisition budgets differ across the "50%" policies. The report already says no equal-cost claim is made | Labelling / design limitation |

No defect was found in the statistical computation, the selection rule, zero-eligibility handling or empty-set handling.

## 5. Results by task (details in the companion documents)

- **Task B** (design and information parity): `RM1-P1.3-T04-statistical-audit.md` §1–§2.
- **Task C** (statistical verification): statistical audit §3–§6. Candidate table: `RM1-P1.3-T04-candidate-certification-analysis.csv`.
- **Task D** (LTT): `RM1-P1.3-T04-ltt-correspondence.md`.
- **Task E** (successful and unsuccessful certificates): statistical audit §5. Policy table: `results/independent-checks/policy_level_certification_summary.csv`.
- **Task F** (environments): `RM1-P1.3-T04-environment-comparison.md`.
- **Task G** (v1.3 vs v1.9): `RM1-P1.3-T04-v13-v19-comparison.md`.

### Certification outcomes

U is the one-sided Clopper–Pearson bound; all quantities were independently recomputed.

| Env | Policy | Calibration: margin, n, k, U(α/49) | Verification: n, k, U(α/12) | Verification pass | Guarantee status |
|---|---|---|---|---|---|
| M1c | all 6 | no certified candidate | not executed (no selection) | — | none |
| E2 | no_acquire | 0.000, 223, 2, 4.922% | 455, 13, 5.600% | No (unadjusted U 4.504%) | calibration RCP only |
| E2 | always_acquire | −0.100, 342, 5, 4.723% | 685, 17, 4.503% | **Yes** | calibration and verification, separately |
| E2 | random_50 | −0.100, 323, 4, 4.496% | 667, 20, 5.198% | No (unadjusted U 4.327%) | calibration RCP only |
| E2 | boundary_50 | −0.100, 318, 3, 4.035% | 638, 16, 4.628% | **Yes** | calibration (qualified, T04-X2) and verification |
| E2 | uncertainty_50 | −0.025, 253, 2, 4.349% | 522, 12, 4.634% | **Yes** | calibration (qualified, T04-X2) and verification |
| E2 | selective_reject | no certified candidate (best p = 0.00118 > 0.05/245) | not executed | — | none |

Verification outcomes for the seven configurations without a selection (6 in M1c, plus E2 `selective_reject`) are **NOT_EXECUTED_NO_SELECTION**, not failed tests.

## 6. Supplementary instrumentation (newly instrumented execution)

v1.3 saves only the winning calibration candidate. `results/harness/candidate_harness.py` imports the **unmodified** v1.3 modules from a separate copy and calls their own functions (`data`, `public_arrays`, `eval_margin`, `cp_up`, `best_from_calibration`) to emit:

- calibration counts for all 980 candidates (6 policies × 2 environments; 49 margins, or 245 margin × reject combinations);
- per-split label diagnostics;
- an E2 construction check.

It asserts that source hashes are unchanged before and after. Its outputs (`results/instrumented/`) are **newly instrumented**, not historical. Quantities derived only from the saved historical JSON are marked as such in the CSVs. The independent statistics (`results/independent-checks/`) do not import v1.3 code. Their script reproduces all four of its output tables byte for byte.

## 7. Scientific interpretation (classification)

| Finding | Class |
|---|---|
| v1.3 outputs reproduced exactly; tests pass | Reproduced computational evidence |
| CP / exact-binomial equivalence, Bonferroni rule, selection rule, zero-eligibility and empty-set handling all match code and independent calculation | Verified mathematical property |
| Per-problem Bonferroni-FWER control with exact binomial p-values, under IID episodes and a fixed family | Verified mathematical property, under assumptions (statistical audit §4) |
| Zero-event minimum eligible n: 135 (49 candidates), 166 (245), 107 (12 checks) | Verified mathematical property |
| `selective_reject` (245 candidates) never certifies; E2 best p = 0.00118 against a threshold of 0.000204 | Statistical feasibility limitation (multiplicity cost) |
| M1c: 0 of 490 candidates certify; 107 have adequate n but too many violations; 4 pass even unadjusted | Statistical feasibility limitation combined with observed reference violations. Not evidence that risk exceeds 5% |
| E2 calibration passes that fail verification (`no_acquire`, `random_50`) | Insufficient evidence at α/12, not exceedance |
| Calibration-covariate cutoffs; overlap of verification splits across versions; E2 mis-description | Experimental design limitation |
| Unused seed constant; default entry point fails the tests | Implementation defect (cosmetic) |
| Whether M1c vs E2 differences come from the transition law, hazards, capacity, reference definition or score quality | Unsupported / unresolved (hypotheses, environment comparison §4) |
| Bonferroni over large grids as an obstacle to certification | Potential mechanism limitation, **only relative to untested alternatives**. Not established |
| Historical pre-registration of the grids, policies or 12-check family | Unsupported / unverified |

## 8. Is v1.3 a suitable starting point for a source-aligned LTT baseline?

**Partly.**

**Reusable without change:**
- the keyed-RNG generator and split discipline;
- the episode-level estimand with one decision per episode (cleaner than v1.9's sequence estimand);
- the exact binomial / CP test (`cp_up`);
- the zero-eligibility and empty-set conventions;
- the separation of calibration, verification and test;
- the 12-check verification layer, as an *additional* check.

**Needs formal correction or a new specification before reuse:**
1. Fit acquisition cutoffs and reject options on the unused `train` split, or fix them in code, so that the family is data-independent.
2. Use a fresh seed or split namespace for verification and test, so they are untouched across versions.
3. State the FWER scope (per problem vs global) and the family in advance (AI-11).
4. Correct the E2 description, and specify E2's physical consistency as a design choice.
5. Either equalise or explicitly declare acquisition budgets.
6. For a *source-aligned* LTT baseline, follow LTT's own options: Bonferroni and the fixed-sequence variants (not implemented here, per the task constraints), the clipping convention (n < 25), and repeated random calibration splits.

**No new mechanism was implemented.**

## 9. Remaining uncertainties

- U1: the original Python and package versions are unknown. Exact numeric agreement makes this immaterial for the reported numbers.
- U2: the exact validity of the calibration certificates of `boundary_50` and `uncertainty_50`, whose families are calibration-dependent (T04-X2), is not quantified.
- U3: whether v1.1 and v1.2 were run at their default sizes, and whether their results shaped v1.3's design (T04-X3).
- U4: the causes of the M1c vs E2 difference (environment comparison §4).
- U5: why verification risk in E2 (2.3–3.0%) is above calibration risk (0.8–1.5%). Candidate explanations: split-to-split variation (the verification split's per-action unsafe rate is 8.3–8.8%, against 6.2–6.8% in calibration) and selection optimism. Not resolved.

## 10. Constraints honoured

Only v1.3 and its original tests were executed; v1.6 was not executed and T05 has not been started. No thresholds, sample sizes or families were changed, and no calibration mechanism was implemented. No historical documents, registers, `STATE.md` or Google Drive were modified. The 30 previously staged files are preserved. No commit, no push, no branch change.
