# RM1-P1.3-T04 — M1d-Q v1.3 vs v1.9 (Task G)

v1.9 facts are taken from the accepted T03 and T03-R01 deliverables (`audits/RM1-P1.3-T03/`, `audits/RM1-P1.3-T03-R01/`); v1.3 facts from this task. **These are two historical experiments that differ in many dimensions at once. They are not a controlled head-to-head comparison, and no difference below is attributed to a particular mechanism.**

| Dimension | v1.3 (T04) | v1.9 (T03) |
|---|---|---|
| Statistical estimand | Episode-level conditional risk P(Y=1 \| A=1): one decision per episode | Sequence-level conditional risk r = P(V=1 \| E=1): a sequence is eligible if at least 1 of 8 decisions is admitted, and violating if any admitted decision is bad |
| Sampling unit | 1 episode (decision at T = 9) | 1 sequence of 8 decisions. Within-sequence dependence through the token bucket |
| Calibration population | 500 episodes per environment | 80 sequences (640 decisions) |
| Eligible sample size (calibration) | 0–442 (M1c), 0–415 (E2) across margins; 223–342 at the selected λ | 22–80 |
| Multiplicity allocation | **12 separate** families, each with Bonferroni over 49 (or 245) margins: α_each = 0.00102 (0.000204). Verification: global Bonferroni over 12 checks (0.00417) | **One** family of 40 (2 environments × 4 methods × 5 offsets): α_each = 0.00125 |
| Zero-event minimum n | 135 (49), 166 (245); 107 (verification) | 131 (40); maximum available n was 80 |
| Policy construction | Margin grid −0.20 to 1.00 (step 0.025) on a fixed advisor. Acquisition cutoffs and reject options fitted on **calibration** covariates. No pre-fitting | 5 offsets (0–0.32) added to a base margin **pre-fitted on `train`** (decision-level risk, 50 ms deadline). Acquisition under a token budget (4; initial 2; refills at steps 3 and 6) |
| Deadline | 50 ms (never binds) | 15 ms |
| Policies / methods | no, always, random_50, boundary_50, uncertainty_50, selective_reject | none, random, proximity, uncertainty |
| Reference violation | Label of the admitted action under the M1c any-step reference, or the E2 cumulative reference | The same per-decision reference functions, aggregated to "any admitted decision bad" per sequence |
| Evidence acquisition | Per episode, one secondary sample if the trigger fires. Budgets differ between policies (0–100%; 37.6% for "uncertainty_50") | Token-bucket budget shared within a sequence |
| Environments | M1c, E2_cumulative (E2 built from the M1c base episode at the same key) | Same two environments, same construction |
| Verification | 1,000 fresh episodes; executed for 5 selected configurations | 100 sequences; **not executed** (no selection): 8 × NOT_EXECUTED_NO_SELECTION |
| Calibration outcome | M1c 0 / 6 policies; E2 5 / 6 policies certified | 0 / 40 candidates; selected margins None everywhere |
| Unadjusted (α = 0.05) | M1c: 4 / 490 candidates pass. E2: 117 / 490 pass | 0 / 40 pass (12 infeasible with n ≤ 49; 28 had k ≥ 1) |
| Verification outcome | E2: 3 pass, 2 fail on insufficient evidence; others not executed | not executed |
| Mathematical relation to LTT-Bonferroni | Same, per problem, under assumptions; qualified for 3 policies (covariate-dependent family) | Same, under assumptions A1–A6 and Q09–Q11 (accepted, D-RM1-009) |
| Pre-specification | Code constants. Historical pre-registration unverified. Cross-version split reuse possible (T04-X3) | Code constants. Historical pre-registration unverified |

## What the two experiments jointly allow (descriptive)

- Both use the same certification machinery: exact binomial / Clopper–Pearson, Bonferroni, max-coverage selection, and conservative zero eligibility and empty sets.
- v1.9's failure is fully explained by **sample-size infeasibility** (n ≤ 80 < 131) together with observed violations.
- v1.3 has about 3–5 times more eligible units per candidate, so sample size is not binding at most margins. Its **M1c** failures come from observed violation counts that are too high for the available n under the family correction; in E2, certification succeeds.

## What they do not allow

- Attributing v1.9's failure to the sequence-level estimand, the token budget, the 15 ms deadline, the pre-fitted base margin, or the 40-way global family, as opposed to v1.3's design. All of these differ at once, as do the calibration size and the sampling unit.
- Concluding that episode-level estimands "fix" certification. Within v1.3, M1c still fails under the same machinery.
- Comparing policy quality across versions. The policy sets, triggers and budgets differ.

Any such attribution needs a pre-specified controlled design that varies one factor at a time. None was run.

*Note:* the E2 unadjusted pass count (117 / 490) is computed from `candidate-certification-analysis.csv` (`pass_unadjusted_alpha05`).
