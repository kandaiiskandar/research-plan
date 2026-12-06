# RM1-P1.3-T04 — M1c vs E2_cumulative: Environment-Specific Failure Investigation (Task F)

Only the existing implementation and reproduced results are used. No environment was modified and no alternative design was generated. Counts are **[instr]** (harness that calls unmodified v1.3 functions) or **[calc]** (independent recomputation). All are descriptive for one realised synthetic sample.

## 1. What is observed

| Quantity (calibration, n = 500 episodes unless stated) | M1c | E2_cumulative |
|---|---|---|
| Per-action unsafe rate A1 / A2 / A3 (all episodes) | 26.6% / 28.4% / 27.6% | 6.6% / 6.8% / 6.2% |
| Same, verification split (n = 1,000) | 27.1% / 27.7% / 25.9% | 8.3% / 8.7% / 8.8% |
| Episodes with ≥ 1 safe plan (oracle; not deployable) | 82.6% | 94.6% |
| Mean capacity | 0.906 | 0.912 |
| Eligible n at margin 0 (no / always / random / boundary / uncertainty) | 251 / 271 / 262 / 268 / 262 | 223 / 245 / 235 / 242 / 234 |
| Admitted risk at margin 0 (same order) | 8.37% / 4.43% / 6.49% / 4.48% / 6.49% | 0.90% / 0.82% / 0.85% / 0.83% / 0.85% |
| Eligible n at margin −0.10 | 349 / 361 / 363 / 340 / 354 | 312 / 342 / 323 / 318 / 318 |
| Admitted risk at margin −0.10 | 11.75% / 9.42% / 10.19% / 9.41% / 10.45% | 2.88% / 1.46% / 1.24% / 0.94% / 2.20% |
| Score − capacity vs unsafe label, AUC (no_acquire; A1 / A2 / A3) | 0.827 / 0.815 / 0.796 | 0.773 / 0.831 / 0.810 |
| Same (always_acquire) | 0.890 / 0.866 / 0.853 | 0.843 / 0.875 / 0.870 |
| Candidates with empirical risk ≤ 5% and n ≥ the zero-event minimum | 27 | 97 |
| Certified candidates | 0 | 28 |
| Request rates; late episodes | identical rules (0, 1.0, 0.514, 0.50, 0.376, 0); 0 late | same; 0 late |

## 2. Assessment of each candidate explanation

| Explanation | Evidence | Assessment |
|---|---|---|
| **Different synthetic reference models** | The environments differ in every component that enters the label: AR coefficient (0.85 vs 0.68), mean (0.55 vs 0.63), process noise (0.08 vs 0.115), hazard range (0.12 vs 0.16), capacity range, and the **consequence rule** (any-step crossing vs cumulative exposure > 2.85·capacity). The per-action unsafe base rate is about 4× lower in E2 | **Consistent with** being the main source of the difference. **Not attributable** to any one component, because all are changed together |
| Candidate action availability | Same A1–A3 exposures, same priority rule, same NO_OPERATION / ABSTAIN semantics | **Excluded** as a source of difference |
| Eligibility rates | Eligible n at matched margins is similar, M1c slightly higher (≈ 10%) | **Not** the explanation: M1c has *more* eligible episodes |
| Reference-violation rates among admitted | 5–10× higher in M1c at matched margins | **Proximate cause** of the certification difference: the statistic is driven by k at similar n |
| Candidate grid construction | Identical grids and family sizes. Acquisition cutoffs are recomputed per environment from that environment's calibration covariates (e.g. boundary median −0.116 in M1c vs −0.125 in E2) | Grid **excluded**. Cutoff differences are small and descriptive |
| Prediction or evidence quality | Per-action AUCs are of similar magnitude (0.77–0.89 in both). E2 policies use M1c's public model parameters (mismatch), yet E2 is easier | **No evidence** that score quality explains the difference. AUC is unconditional, not conditional on admission; a proper comparison needs a pre-specified score-quality metric |
| Statistical power | Same n, α, families and test. Power differs only because the observed k differs | Power is the **mechanism through which** different violation rates appear as certify / fail. It is not an independent cause |
| Resource budgets | Identical acquisition rules and rates in both environments. The deadline never binds | **Excluded** as a source of the *environment* difference. Budgets do differ *between policies* (T04-X5) |

## 3. Statements supported

- At matched margins and similar eligible sample sizes, E2's admitted violation rate is roughly an order of magnitude lower than M1c's. That alone makes certification feasible in E2 and infeasible in M1c with these n and families.
- The difference cannot be attributed to action availability, grid construction, deadline or budget differences between environments, or eligibility.

## 4. Hypotheses requiring future controlled experiments (not tested)

- H-F1: the consequence rule (cumulative > 2.85·capacity vs any-step crossing) explains most of the base-rate difference. Test: swap the reference rules with the transition law fixed.
- H-F2: E2's transition law (lower persistence, higher mean and noise) and hazard range contribute independently. Test: a factorial over transition law × hazard range × reference rule.
- H-F3: the forecasting-model mismatch in E2 (public parameters from M1c) degrades conditional risk at a given coverage. Test: give policies E2's true parameters.
- H-F4: M1c's 5% conditional-risk region is reachable at useful coverage with larger calibration samples or smaller families. Test: a pre-specified power analysis on fresh episodes.

Each needs a pre-registered design. None was run in T04.

## 5. Correction to the historical description

E2 is **not** an observation-mismatched environment. Its observations and secondary evidence are generated from E2 loads, with M1c's noise streams. The mismatch is limited to the policy's public forecasting parameters (T04-X1). The historical report's caveat ("do not claim two domain-valid environments") still stands: both are researcher-specified synthetic models.
