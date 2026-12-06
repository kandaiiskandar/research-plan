# RM1-P1.3-T04 — Correspondence of M1d-Q v1.3 with Learn Then Test (LR14) (Task D)

**Source:** Angelopoulos, Bates, Candès, Jordan and Lei, *Learn then Test: Calibrating Predictive Algorithms to Achieve Risk Control* (original PDF in `papers/sources/`; read through the repository markdown conversion, checked against the PDF's section headings). **Implementation:** `evaluate_v13.py` (SHA-256 `956a1b5b…`), reproduced exactly in T04.

## 1. Relevant LTT elements

- **§1.1 (Definition 1).** A tuned predictor T_λ̂ is an (α, δ)-RCP if P(R(T_λ̂) ≤ α) ≥ 1 − δ. The probability is over the IID calibration sample. When a risk cannot be controlled, the procedure abstains from returning an RCP.
- **§2.1 (Theorem 1).** For each λ_j in a finite Λ, test H_j: R(λ_j) > α with a p-value that is super-uniform under H_j. Combine the p-values with any FWER-controlling algorithm at level δ to get Λ̂. Then every λ in Λ̂ simultaneously satisfies R(λ) ≤ α with probability ≥ 1 − δ (the supremum over an empty set is −∞). Any λ may be selected from Λ̂, even in a data-driven way.
- **§2.2.** Valid p-values: Hoeffding–Bentkus for bounded losses. For binary loss the exact binomial tail can be used.
- **§2.3 (Proposition 2).** Bonferroni, Λ̂ = {λ_j : p_j ≤ δ/|Λ|}, controls FWER under arbitrary dependence. Fixed-sequence testing (Proposition 3) is an alternative and requires an ordering chosen before seeing the data.
- **§3.2.** Selective classification: the risk is the error *conditional on predicting*, the empirical risk is computed among the n(T) points that are not abstained, and the p-value is the exact binomial tail. In the ImageNet example, λ with n(T_λ) < 25 are clipped "to avoid degeneracy".

## 2. Mapping (within one environment-and-policy problem)

| LTT | v1.3 | Code location | Correspondence |
|---|---|---|---|
| Risk tolerance α | `TARGET = 0.05` | module constant | equal (the names are swapped: v1.3's `ALPHA` is LTT's δ) |
| Error level δ | `ALPHA = 0.05` | module constant | equal |
| Λ | `MARGINS` (49 values), × 5 reject options for `selective_reject` | `MARGINS`, `best_from_calibration` | finite; code-fixed for margins. Reject options and acquisition cutoffs come from calibration covariates (T04-X2) |
| T_λ(x) | first admissible plan with score + m ≤ capacity (and σ ≤ reject), else no operation | `eval_margin` | a selective decision rule, analogous to §3.2 abstention |
| R(λ) | P(Y = 1 \| A_λ = 1), conditional risk among admitted episodes | `eval_margin` (`k/n`) | the same form as the §3.2 conditional risk |
| H_λ | R(λ) > 0.05 | implicit (not named in code) | equivalent |
| p_λ | P(Bin(n_λ, 0.05) ≤ k_λ); 1 if n_λ = 0 | implemented as `cp_up(k, n, δ/|Λ|) ≤ 0.05` | equivalent to the §3.2 exact binomial tail. Verified on 980 / 980 candidates |
| A (FWER algorithm) | Bonferroni at δ/|Λ| | `alpha/nc` in `best_from_calibration` | LTT Proposition 2 |
| Λ̂ | candidates with n > 0 and adjusted U ≤ 0.05 | `candidates` list | equal |
| Selection from Λ̂ | max calibration coverage, ties → larger margin | `max(candidates, key=(coverage, margin))` | permitted by Theorem 1 ("even in a data-driven way") |
| Λ̂ = ∅ | return `None`; no verification; reported as "no candidate" | `best_from_calibration`, `run` | LTT: "abstain from returning an RCP" |
| Zero eligibility | n = 0 → `cp_up = 1` and `met['admitted']` required | `cp_up`, filter | conservative (p = 1). LTT instead clips n < 25. v1.3's choice never certifies at n = 0, and at small n the bound itself makes certification impossible |
| — (no LTT counterpart) | Independent verification on 1,000 fresh episodes at 0.05/12 | `run` | **addition beyond LTT**: a separate fixed-λ test |

## 3. The seven required properties

| # | Property | v1.3 | Status |
|---|---|---|---|
| 1 | Fixed finite candidate family | 49 margins (and 245 combinations) are module constants. Cutoffs and reject options are fitted on calibration covariates | **Yes** for no / always / random. **Qualified** for boundary / uncertainty / selective_reject |
| 2 | Candidate-specific null hypotheses | H_λ: R(λ) > 0.05 for each λ, implicit in the test | **Yes** (implicit) |
| 3 | Valid finite-sample p-values | Exact binomial at episode level. Validity under IID episodes and fixed λ follows from T03-R01 Lemma 2, adapted (one decision per episode, so no within-unit dependence) | **Yes, under assumptions**. Qualified where λ depends on calibration X (statistical audit §4) |
| 4 | Appropriate FWER control | Bonferroni within each of 12 problems: per-problem FWER ≤ 0.05. No joint calibration control across the 12 problems | **Yes, per problem**. The global scope is not claimed by the code, and the report's word "simultaneous" means across candidates within a problem (AI-11) |
| 5 | Selection among certified configurations | max coverage within Λ̂ | **Yes** |
| 6 | Conservative handling of zero eligibility | p = 1 (U = 1); admission required | **Yes** |
| 7 | Explicit empty certified set | `None`; verification and test `None`; tested (`test_empty_claim_has_no_pass`, `test_m1c_no_pass`) | **Yes** |

## 4. Equivalence statement

> Within each (environment, policy) problem, the v1.3 calibration rule is **mathematically identical** to LTT with Bonferroni FWER control (Theorem 1 with Proposition 2), applied to a selective conditional risk with the exact binomial p-value of LTT §3.2, followed by a data-driven maximum-coverage selection from Λ̂. This holds **under the assumptions** of IID episodes and a candidate family fixed independently of the calibration data. The second assumption holds by code for 3 of 6 policies and is violated, by covariate-only dependence, for the other 3.

> v1.3 is **not a source-faithful reproduction of the published LTT experiments.** It uses synthetic M1c/E2 data, not ImageNet, MS-COCO, MEPS or CIFAR. It uses a single calibration split, not 100 random splits. It does not use the Hoeffding–Bentkus or fixed-sequence variants. It does not apply LTT's n < 25 clipping. It adds an independent 12-check verification layer, and a two-dimensional λ for `selective_reject`. v1.3 itself never cites LTT. Its docstring and report describe the rule as "inspired by risk-controlling selective prediction" and disclaim reproducing Geifman & El-Yaniv's SGR and Angelopoulos et al.'s *Conformal Risk Control*. The correspondence established here is mathematical, not authorial.

## 5. Gaps relevant to a future source-aligned LTT baseline (not implemented)

1. Fix the whole family in advance. Fit any covariate-dependent cutoffs on a separate split (the unused `train` split exists).
2. State the δ scope across problems: per-problem as now, or global Bonferroni over 12 problems (δ/12 per problem).
3. If an LTT power comparison is wanted, specify which LTT FWER procedures will be compared (Bonferroni, fixed-sequence with a pre-specified ordering, multi-start). Per the task constraints, none was implemented here.
4. Repeated calibration and verification splits to estimate the realised FWER and power, as LTT does across 100 splits.
5. A fresh split namespace or seed, so that verification episodes are untouched across versions (T04-X3).
