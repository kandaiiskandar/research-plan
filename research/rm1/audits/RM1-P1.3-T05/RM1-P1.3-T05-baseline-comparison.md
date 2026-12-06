# RM1-P1.3-T05 — v1.6 SGR vs Finite-Grid Calibration (Task G)

v1.6 §A compares `literal_sgr` with `v14.finite_grid` in the same 2 environments × 2 evidence modes. §B (exact 160-request quotas) and §C (frozen-policy sensor shifts) do **not** use either calibration method: they are descriptive operating points of a shared prefit margin. They are covered in §4 only for completeness. **Outcomes are reported descriptively. Neither method is ranked as superior**, because neither has an established fixed-family guarantee in this application.

## 1. What the two methods share

| Dimension | SGR (`literal_sgr`) | Finite grid (`v14.finite_grid`) | Same? |
|---|---|---|---|
| Action catalogue | A1–A3, first admissible, NO_OPERATION | same (`v14.fixed_base`) | **Yes** |
| Advisor and confidence score | κ = capacity − score − margin; margin prefit on `train` | same object `cal` | **Yes** |
| Policy class | base admission ∧ κ ≥ θ | same | **Yes** (one-parameter threshold family) |
| Candidate thresholds | order statistics of calibration κ, including −1e100 ("all base-admitted"); adaptively visited | 32 quantiles (`np.linspace(0, 1, 32)`) of the *admitted* calibration κ; all evaluated | **No.** Both are **calibration-dependent** families. The grid's lowest quantile equals the minimum admitted κ, which admits all base-admitted episodes on calibration but not necessarily on verification |
| Evidence availability | per mode: cheap score only, or cheap plus one secondary sample | same | **Yes** |
| Acquisition budget | 0% (no_acquire) or 100% (always_acquire) | same | **Matched** (identical mode) |
| Calibration observations | the same 650 episodes | same | **Yes** |
| Risk target | 0.05, **strict** `<` | 0.05, **non-strict** `<=` | Same target; the inequality differs |
| Error control | δ = 0.0125 split over 9 **adaptive** tests (0.001389 each); claimed by Theorem 3.2, whose proof sketch leaves data-dependent θ unaddressed | δ = 0.0125 Bonferroni over 32 **calibration-quantile** candidates (0.000391 each); the fixed-family LTT guarantee does not apply to a data-dependent family (cf. T04-Q01) | **Not comparable as established guarantees.** Neither is formally established here |
| Selection rule | final iterate if passing | highest calibration coverage among certified (ties → larger θ) | Different |
| Verification | the same 850 episodes, CP at 0.0125, `<=` | same | **Yes** |

## 2. Evaluated configurations and search cost

| Configuration | SGR bound evaluations (distinct candidates) | Grid evaluations (unique quantiles) | SGR outcome | Grid outcome |
|---|---|---|---|---|
| M1c no_acquire | 9 (9) | 32 (32) | none | none |
| M1c always_acquire | 9 (9) | 32 (32) | none | none |
| E2 no_acquire | 9 (9) | 32 (32) | none (search limitation, statistical audit §4.2) | 3 certified; verification **fails** (5.41%) |
| E2 always_acquire | 9 (**2**) | 32 (32) | θ = −1e100: calibration 448 / 6; verification 580 / 15, **4.485%** | θ = 0.00292: calibration 448 / 6; verification 572 / 15, **4.547%** |

**Eligibility and coverage (E2 always-acquire, descriptive).**
- Both methods selected the **same calibration admitted set** (448 / 6).
- On verification, SGR's θ = −1e100 admits all 580 base-admitted episodes (coverage 0.682). The grid's θ = 0.00292 admits 572 (0.673).
- The coverage difference comes from how θ is represented (a sentinel vs the minimum calibration κ), not from a different calibration decision.

**E2 no-acquire.**
- The grid calibrates a policy, but its verification fails on insufficient evidence (unadjusted U 4.67%).
- SGR returns nothing, because its bisection never visits the lower-threshold passing region.
- The grid's denser (but smaller per-test δ) coverage of the threshold range is what found the calibration pass. This is a **descriptive** difference in search coverage, not a superiority result.

## 3. What can and cannot be concluded

- **Supported (descriptive):**
  - on the same data, both methods reach a near-identical verified operating point in E2 always-acquire;
  - neither finds a policy in M1c;
  - in E2 no-acquire, the grid reaches a calibration pass that SGR's bisection skips, and it does not verify.
- **Not supported:** that either method is superior. Their guarantees differ, and neither is established for these data-dependent candidate sets. Higher coverage under a weaker or unverified guarantee is not evidence of superiority.
- **Attribution:** E2 no-acquire is a property of bisection over a non-monotone bound. It is observed once, in one synthetic configuration (statistical audit §4.2–4.3).

## 4. v1.6 §B and §C (descriptive only; unchanged from the historical report)

- **§B** applies exact 160-of-320 request quotas, ranked retrospectively over the whole test set. The v1.6 report already states that this induces dependence and is not deployable or IID-certifiable. The request counts are matched (160), but the quota is not a per-episode policy.
- **§C**: frozen per-episode selectors use calibration-median cutoffs (calibration-covariate-dependent, as in T04-Q01 and CL-18). They are evaluated on 240 re-generated sensor episodes per shift, paired with the test latents.

No SGR or grid threshold is applied in §B or §C, so neither section bears on the SGR comparison. The exact-quota and shift tables reproduce exactly (`result-comparison.csv`).
