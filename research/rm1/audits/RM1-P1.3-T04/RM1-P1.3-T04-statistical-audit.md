# RM1-P1.3-T04 — Statistical Audit of M1d-Q v1.3 (Tasks B, C, E)

Source: `m1dq-risk-coverage-information-parity-v1.3.zip` (SHA-256 `c14f4a84…ba52`), at commit `08fb64c`. Evidence tags: **[code]** read from source; **[run]** reproduced execution; **[instr]** supplementary harness that calls the unmodified v1.3 functions (newly instrumented); **[calc]** independent recomputation that does not import v1.3 code.

## 1. Experimental design (Task B)

| # | Item | Finding | Tag |
|---|---|---|---|
| 1 | Population sizes | Per environment: calibration 500, verification 1,000 (split key `selection`), test 400 (split key `evaluation`). The `train` split is unused. Sizes come from `run(500,1000,400)` (report §8), not the code defaults (80/180/80) | [code][run] |
| 2 | Sampling unit and independence | One episode = one decision at `T=9` (anchor index 14; reference uses loads 15–17). Fault (F0–F5) and scenario come from a keyed draw (`v10_unit_assignment`). Each quantity uses a fresh `default_rng` seeded by SHA-256 of `(71027, split, index, stream, step)`, so episodes are independent across indices and splits **by construction**. **Cross-environment dependence:** an E2 episode is the M1c episode at the same key with loads, capacity and hazards replaced; noise, sigma, age, fault and channel streams are shared. Bonferroni needs no independence | [code] |
| 3 | Environments | **M1c:** AR(1), coefficient 0.85, mean 0.55, σ 0.08, clipped to [0.10, 1.40], initial U(0.25, 1.25); hazards U(0, 0.12); capacity U(0.70, 1.10); reference = any step j=1..3 with (load+hazard)·x_j > capacity. **E2_cumulative:** AR(1), coefficient 0.68, mean 0.63, σ 0.115, clipped to [0.10, 1.45], initial U(0.20, 1.15); hazards U(0, 0.16); capacity U(0.72, 1.10); reference = Σ_j (load+hazard)·x_j > 2.85·capacity. **E2 observations and secondary evidence are computed from E2 loads** (T04-X1, verified on 20 episodes [instr]); only the policy's public model parameters stay at M1c's values | [code][instr] |
| 4 | Action catalogue | A1 [1.2, 0.9, 0.6], A2 [0.9, 0.6, 1.2], A3 [0.6, 1.2, 0.9]. The rule admits the **first** of A1 > A2 > A3 with score + margin ≤ capacity, else `NO_OPERATION`. `ABSTAIN` if synthetic elapsed time exceeds 50 ms. **The deadline never binds:** 0 late episodes in every split, environment and policy [instr]. The maximum is 30 ms + 2 ms | [code][instr] |
| 5 | Reference violation | `bad` = the evaluator label of the *admitted* action (the first admissible plan). Labels are researcher-constructed synthetic consequences | [code] |
| 6 | Advisor and policies | Score per action = max_j (forecast_j + 1·sd_j + 0.06)·x_j, from a precision-weighted estimate under the **public** parameters (v0.7 `assessment`). Six policies: `no_acquire`; `always_acquire`; `random_50` (keyed coin < 0.5); `boundary_50` (acquire if the proximity score exceeds its calibration median); `uncertainty_50` (acquire if estimated σ exceeds its calibration median); `selective_reject` (never acquire; additionally reject if estimated σ exceeds a cutoff) | [code] |
| 7 | Evidence acquisition | Acquiring replaces cheap scores with "more" scores that include **one** secondary sample at s = T. Outage probability 0.15 (0.28 in the correlated-bias scenario); delays 4/12/30 ms; timestamp jitter in one scenario | [code] |
| 8 | Grids | Margins: 49 values from −0.20 to 1.00 in steps of 0.025. Reject: 5 quantiles (0.2, 0.4, 0.6, 0.8, 0.95) of *calibration* estimated σ → 245 combinations | [code] |
| 9 | Family construction | **One separate family per (environment, policy): 12 families.** Bonferroni within each at 0.05/49 (0.05/245 for `selective_reject`). Verification is one family of 12 checks at 0.05/12 | [code] |
| 10 | Information available | All policies see the cheap scores, public capacity, reported σ and observation history. Acquiring reveals the "more" scores. The acquisition decision uses cheap information only (`public_policy_score` reads `row['cheap']`; uncertainty reads `cost0`). Hidden loads, faults, true age and bias, and reference labels are excluded from `public_input` (assertion plus test) | [code][run tests] |
| 11 | Budgets | Calibration request rates (M1c; E2 is equal or close): 0, 1.0, 0.514, 0.500, **0.376**, 0 (T04-X5). Compute cost is synthetic (2 ms) and not matched. The deadline is inactive | [instr] |
| 12 | Potential leakage | (a) No label leakage found in code paths. (b) The evaluator pre-computes "more" scores for all episodes; correctness relies on `np.where(acq, more, cheap)`. Code-level separation holds, but process-level isolation is not tested (the report says so). (c) **Covariate reuse:** cutoffs and reject options are fitted on the calibration covariates used for certification (T04-X2). (d) **Cross-version reuse:** with their default sizes, v1.0–v1.2 used identical episodes of the same splits (T04-X3). (e) Test-split risk–coverage curves are post hoc; the report says so | [code] |

**Information parity.** All deployable policies share one information source. They differ *intentionally* in whether and when the secondary evidence is acquired, and that is the experimental question: what does acquiring one secondary sample, and which trigger rule, do to the risk–coverage trade-off under a fixed advisor? The comparisons are **not cost-matched** (X5), and the reject option adds a second tuning dimension with a 5× larger family. A difference between policies therefore mixes information value, acquisition budget and multiplicity, and cannot be attributed to the trigger rule alone. The non-deployable oracle diagnostic (share of episodes with at least one safe plan) uses labels and is correctly kept out of the comparison.

## 2. Estimand and test

For candidate λ = (margin, reject):

- A_i(λ) = 1 if episode i admits a substantive action;
- Y_i(λ) = 1 if that action's label is unsafe;
- n_λ = Σ A_i and k_λ = Σ A_i Y_i;
- the estimand is R(λ) = P(Y=1 | A=1), with target 0.05;
- the p-value is P(Bin(n_λ, 0.05) ≤ k_λ), set to 1 if n_λ = 0;
- certification requires n_λ > 0 and U_{0.05/|Λ|}(k_λ, n_λ) ≤ 0.05, where U is the exact one-sided Clopper–Pearson bound (`beta.ppf`; 1 if n = 0 or k = n).

**[calc]** Over all 980 candidates, the bisection CP bound agrees with `cp_up` to within 6.66e-16. The rules U ≤ 0.05 and p ≤ α/|Λ| disagree on **0 of 980**.

## 3. Per-family verification (Task C)

| Env | Policy | Target | Eligibility event | Family size | α per candidate | Certified | Selection |
|---|---|---|---|---|---|---|---|
| M1c, E2 | no / always / random / boundary / uncertainty | 5% conditional risk | substantive admission (not late) | 49 | 0.0010204 | M1c 0; E2 2 / 8 / 9 / 6 / 3 | max calibration coverage; ties → larger margin |
| M1c, E2 | selective_reject | 5% | admission, not late, and σ ≤ reject cutoff | 245 | 0.00020408 | 0 / 0 | — |

Per-candidate n, k, empirical risk, exact p, adjusted and unadjusted bounds, the maximum certifiable k, and the outcome class are in `RM1-P1.3-T04-candidate-certification-analysis.csv` (980 rows).

**Minimum eligible n to certify with k violations** ([calc], one-sided exact test, target 5%):

| α | k=0 | k=1 | k=2 | k=3 |
|---|---|---|---|---|
| 0.05 | 59 | 93 | 124 | 153 |
| 0.05/12 (verification) | 107 | 150 | 187 | 221 |
| 0.05/49 | 135 | 181 | 220 | 256 |
| 0.05/245 | 166 | 215 | 257 | 295 |

The report's 135, 166 and 107 are confirmed.

**Eligible n is non-increasing in margin** in all 20 (policy, reject) series. **Empirical conditional risk is not monotone** in margin in any of the 20 series. Bonferroni does not need monotonicity; fixed-sequence testing would need an ordering chosen in advance.

## 4. Pre-specification and validity (Task C)

**Code-level pre-specification.** `MARGINS`, `POLICIES`, `ENVS`, `TARGET`, `ALPHA`, the reject quantile levels and the 12-check verification family are module constants, fixed before any data is generated. The selection uses the **Bonferroni-adjusted** bound: `upper = cp_up(k, n, alpha/nc)` is computed before the `upper <= TARGET` filter, so **no candidate is selected with an uncorrected bound**. Verification uses a separate split, at a fixed selected λ.

**Historical pre-registration.** There is none in the bundle: no timestamped protocol separate from the code and report, both dated 2026-11-20/21. The report's "predeclared 12-check" is a statement in the report, not independent evidence. With default sizes, earlier versions evaluated the same episodes (T04-X3). **Status: UNVERIFIED.**

**Conditional-risk validity (adapted from T03-R01).** At episode level, set E_i := A_i(λ) and V_i := A_i(λ)Y_i(λ). If the pairs (A_i, Y_i) are IID across i and λ is fixed independently of the calibration data, then K | n ~ Bin(n, R(λ)) (Lemma 2 of the R01 proof, with one decision per episode, so there is no within-unit dependence). The exact binomial p-value is then valid conditionally on n, and so unconditionally. p = 1 at n = 0. Bonferroni gives FWER ≤ 0.05 within each (environment, policy) problem under arbitrary dependence (LTT Proposition 2), and LTT Theorem 1 allows any data-driven choice within the certified set.

- **Holds as stated:** `no_acquire`, `always_acquire` and `random_50` (the random coin is a keyed function of (split, index), so (A_i, Y_i) stays IID; cf. R01-Q11).
- **Qualified:** `boundary_50` and `uncertainty_50` (the cutoff is the median of calibration covariates) and `selective_reject` (reject options are calibration quantiles). Their λ depends on X_1…X_n. The pairs are then exchangeable but not independent, and the exact binomial argument does not apply as proved. The report itself recommends freezing these on a separate split. The size of any departure is not quantified (U2).
- **Unaffected:** every verification certificate. The selected λ, including any cutoff, is fixed before the independent verification split is read.

**FWER scope (AI-11).** The calibration guarantee is **per problem**: each of the 12 (environment, policy) problems has FWER ≤ 0.05. No calibration statement is made jointly across the 12. The verification layer is Bonferroni-adjusted **globally** over 12 checks. Only 5 were executed, which is conservative. Unexecuted checks cannot reject, so they are NOT_EXECUTED_NO_SELECTION, not failures.

## 5. Successful and unsuccessful certification (Task E)

### 5.1 Successful calibration certificates (E2 only; all [calc] = [run])

Probabilities are p-values; U is the one-sided CP bound.

| Policy | Margin | Cal n / k (risk) | Cal coverage | Cal p | Cal U(α/49) | Ver n / k (risk) | Ver coverage | Ver p | Ver U(α/12) | Ver U (unadj.) | Guarantee applies to |
|---|---|---|---|---|---|---|---|---|---|---|---|
| no_acquire | 0.000 | 223 / 2 (0.90%) | 0.446 | 8.76e-4 | 4.922% | 455 / 13 (2.86%) | 0.455 | 0.0174 | **5.600%, fail** | 4.504% | calibration only |
| always_acquire | −0.100 | 342 / 5 (1.46%) | 0.684 | 4.99e-4 | 4.723% | 685 / 17 (2.48%) | 0.685 | 6.89e-4 | **4.503%, pass** | 3.699% | calibration and verification (separate statements) |
| random_50 | −0.100 | 323 / 4 (1.24%) | 0.646 | 2.80e-4 | 4.496% | 667 / 20 (3.00%) | 0.667 | 0.00772 | **5.198%, fail** | 4.327% | calibration only |
| boundary_50 | −0.100 | 318 / 3 (0.94%) | 0.636 | 7.68e-5 | 4.035% | 638 / 16 (2.51%) | 0.638 | 0.00118 | **4.628%, pass** | 3.784% | calibration (qualified, §4) and verification |
| uncertainty_50 | −0.025 | 253 / 2 (0.79%) | 0.506 | 2.37e-4 | 4.349% | 522 / 12 (2.30%) | 0.522 | 0.00138 | **4.634%, pass** | 3.698% | calibration (qualified, §4) and verification |

Interpretation:

- **The calibration certificate** is an LTT (α = 5%, δ = 5%) risk-controlling statement about the selected λ, over calibration sampling, within that problem.
- **The verification certificate** is a separate test of a fixed λ on fresh episodes, at 0.05/12, global over the 12 checks.

These are **not interchangeable**. Calibration passed and verification failed for `no_acquire` and `random_50`. Both would pass the unadjusted verification test, so these are **insufficient evidence** at α/12, not evidence of exceedance. All statements apply only to the synthetic E2_cumulative population.

Held-out test risk at the selected λ was 1.49–1.80% (descriptive only).

### 5.2 Unsuccessful certification

Each candidate is assigned one class: zero eligibility (n = 0); sample-size infeasible (n below the zero-event minimum for its family); insufficient evidence (n is adequate, but k exceeds the certifiable maximum).

| Env | Policy | Zero elig. | Sample-size infeasible | Insufficient evidence | Best candidate (margin; n, k; p; U adj / unadj) | Primary cause |
|---|---|---|---|---|---|---|
| M1c | no_acquire | 10 | 25 | 14 | 0.200; 76, 1; 0.101; 11.49% / 6.09% | observed violations at adequate n; small n where k = 0 |
| M1c | always_acquire | 19 | 16 | 14 | 0.125; 153, 3; 0.0494; 8.25% / 4.99% | insufficient evidence (passes only unadjusted) |
| M1c | random_50 | 10 | 25 | 14 | 0.200; 87, 1; 0.0643; 10.10% / 5.34% | observed violations and sample size |
| M1c | boundary_50 | 10 | 24 | 15 | 0.125; 162, 3; 0.0362; 7.80% / 4.72% | insufficient evidence (passes only unadjusted) |
| M1c | uncertainty_50 | 10 | 25 | 14 | 0.100; 165, 3; 0.0326; 7.66% / 4.63% | insufficient evidence (passes only unadjusted) |
| M1c | selective_reject | 70 | 139 | 36 | 0.175, σ-cut; 50, 0; 0.0769; 15.63% / 5.82% | sample-size infeasibility under the 245-family, plus violations |
| E2 | selective_reject | 70 | 144 | 31 | 0.050, σ-cut; 177, 1; 0.00118; 6.03% / 2.65% | multiplicity: p = 0.00118 > 0.05/245 (would also miss 0.05/49 = 0.00102) |

Aggregates:

- **M1c:** 0 certified; 129 zero eligibility, 254 sample-size infeasible and 107 insufficient evidence, out of 490.
- **E2:** 28 certified; 140 / 253 / 69.

The minimum per-policy p in M1c is 0.033–0.10. **No implementation or statistical defect** was found to cause any failure. No family was empty: the grids are fixed constants.

**Not concluded:** that M1c population conditional risk exceeds 5% at any margin. At margin 0, M1c calibration risk is 4.4–8.4%, and the report's held-out test points show 3.4–5.2% near 50% coverage (post hoc, descriptive).

## 6. Summary of verification status

| Dimension | Status |
|---|---|
| Computational reproduction | Supported: exact (5,533 / 5,534 leaves; the exception is the time field) |
| Arithmetic verification | Supported: 980 / 980 candidates, 5 / 5 verification bounds |
| Mathematical validity under assumptions | Supported for code-fixed families. **Qualified** for `boundary_50`, `uncertainty_50` and `selective_reject` calibration (§4) |
| Code-level pre-specification | Supported (constants), except cutoffs and reject options fitted on calibration covariates |
| Historical pre-registration | **Unverified** |
| External validity | **Unverified** (synthetic generator; researcher-defined labels) |
| Scientific claim approval | **NO** |
