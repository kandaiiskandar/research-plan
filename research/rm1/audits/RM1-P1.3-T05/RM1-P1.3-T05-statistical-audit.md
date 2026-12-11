# RM1-P1.3-T05 — Statistical Validity Audit of M1d-Q v1.6 SGR (Tasks D and F)

Evidence tags: **[code]** read from source; **[hist]** saved historical output (`results_v16.json`); **[run]** reproduced execution; **[instr]** supplementary harness that calls the unmodified v1.6 functions (newly instrumented); **[calc]** independent recomputation that does not import M1d-Q code. Published references are to arXiv:1705.08500v2.

## 1. Design elements (Task D)

| Element | v1.6 | Tag |
|---|---|---|
| Calibration sampling unit | One episode, with one decision at T = 9. Per-environment splits: train 180, calibration 650 (m), verification 850 (split key `selection`), test 320, plus 4 × 240 shift episodes (split key `evaluation`, re-generated sensors over the same latent episodes as test). Keyed RNG, seed 71027, so IID by construction within each split | [code][run] |
| Risk estimand | Selective risk R(f, g) = P(violation \| admitted), with 0/1 loss = the reference violation of the admitted action (eq. 1, p. 3 analogue). Target r* = 0.05 | [code] |
| Eligibility event | base admission (first admissible plan with score + margin ≤ capacity, not late) **and** κ ≥ θ | [code] |
| Confidence score | κ = capacity − score(admitted plan) − margin. Margin prefit on `train` (grid −0.10…0.50, maximum training coverage with empirical risk ≤ 5%): M1c 0.05, E2 −0.10 for both evidence modes. Non-admitted episodes get κ = −1e100 | [code][hist] |
| Candidate thresholds | Order statistics of the calibration κ (θ = κ(x_z)), **data-dependent by construction**, as in the paper. 202–390 of the 650 positions are the −1e100 block | [code][instr] |
| Exact test | One-sided Clopper–Pearson / B* (eq. 4), strict b* < 0.05 and n > 0 | [code][calc] |
| Confidence budget | δ = 0.05/4 = 0.0125 per (environment, evidence mode). Per test 0.0125/9 = 0.001389. Zero-event minimum n at that level is **129** [calc] | [code] |
| Adaptively examined candidates | 9 tests per configuration. Each depends on the outcomes of earlier tests on the same sample. Distinct candidates: M1c 9 / 9; E2 no-acquire 9; **E2 always-acquire 2** (one candidate tested 8 times) | [hist] |
| Final selection | The final iterate, deployed only if b*_9 < 0.05; otherwise zero coverage | [code] |
| Verification | A fixed θ applied to 850 verification episodes; one-sided CP at 0.0125; pass if U ≤ 0.05 | [code] |
| Error-control scope | Calibration: 0.0125 per configuration, so 0.05 over the 4 configurations **per method**. SGR and finite grid together make 8 calibration procedures (0.10 if both are considered). Verification: 8 tests at 0.0125 (0.05 per method, 0.10 jointly). No global statement across methods | [code] |

## 2. Five layers of validity (required distinctions)

| Layer | Status | Basis |
|---|---|---|
| **1. A fixed-policy test** (θ fixed independently of the calibration data) | **Valid** under IID episodes. Exact binomial / B* (Lemma 3.1, pp. 4–5). With a random admitted count, validity follows from the conditional binomial argument (T03-R01 Lemma 2) | Standard |
| **2. Adaptive threshold construction and search** | **Not covered by layer 1.** θ = κ(x_z) is an order statistic of the same sample on which it is tested, and z depends on earlier test outcomes on that sample. The T03-R01 fixed-policy proof is **not transferred**. The size of any resulting departure is not quantified here | Task D instruction; [code] |
| **3. The published SGR guarantee** (Theorem 3.2, p. 5) | **Stated by the source; the proof sketch does not address the data-dependence of g_i.** The sketch applies Lemma 3.1 "for any fixed value of m_i" to the distribution projected by g_i, then takes a union bound over k. It conditions on m_i but treats g_i itself as if fixed, although θ_i = κ(x_z) and z_i are functions of S_m. T05 neither establishes nor refutes Theorem 3.2. Whether a rigorous argument exists elsewhere was not searched (out of scope). **Status: requires mathematical clarification** | arXiv v2 p. 5 |
| **4. The project's adapted implementation** | **Unresolved.** It inherits layer 3. The deviations (⌊log₂ m⌋, ⌊·⌋ midpoint, −1e100 block, zero-coverage fallback, composite selection) do not under-allocate δ: exactly k tests are each charged δ/k, repeats are conservative, and fallback to zero coverage is safe. They neither add nor remove a guarantee beyond layer 3 | [code][calc] |
| **5. Separate verification** | **Valid within v1.6** as a fixed-θ test: θ is fixed before the verification split is read, and the splits are distinct keys. **Not independent across research development** (§4) | [code] |

**Assumptions of Theorem 3.2 in this application:**

| Assumption | Holds? |
|---|---|
| IID S_m | Yes, by generator construction |
| f and κ_f fixed before S_m | Yes: the margin is fitted on the separate `train` split. v1.6 avoids T04-Q01's calibration-covariate issue for κ |
| Bounded 0/1 loss | Yes |
| Union over k iterations | Yes; k = 9 executed |

The uncovered element is the one the published sketch also leaves unaddressed: data-dependent θ.

## 3. Overlap with earlier versions (Task D)

All versions from v1.0 to v1.6 generate episodes with `keyed_rng(71027, split, index, …)` through the same generator and the same `feature_row` and `episode_for_environment` calls. The same (split, index) therefore gives the same latent episode, sensors and labels. The margin can differ between versions.

| Split | v1.6 indices | Earlier use (sizes from saved results where available) |
|---|---|---|
| `train` | 0–179 | v1.4 0–299 (`results_v14.json`), v1.5 0–239 (`results_v15.json`) |
| `calibration` | 0–649 | v1.3 0–499 (T04), v1.4 0–699, v1.5 0–1,599 |
| `selection` (verification) | 0–849 | **v1.3 0–999, v1.4 0–999, v1.5 0–999: all saved results show verification n = 1,000** |
| `evaluation` (test) | 0–319 | v1.3 0–399, v1.4 0–399, v1.5 0–399 |

Unlike T04-X3, the overlap is **confirmed from saved results**, not inferred from code defaults. **Within v1.6** the splits are separate. **Across development**, v1.6's verification episodes had already been used as verification in at least three earlier versions, whose outcomes could have shaped v1.6's design. Historical verification therefore cannot be treated as unconditionally independent confirmatory evidence (cf. T04-Q03). The v1.6 shift sets reuse the latent episodes of the test split by design (paired shifts).

## 4. Outcomes (Task F)

### 4.1 Per configuration (all bounds [calc] = [hist])

| Env | Evidence (budget) | SGR returns | Final iterate n / k, U(δ/9) | Deployed | Verification n / k, U(0.0125) | Coverage (verification) | Grid (32 quantiles, δ/32): calibration → verification |
|---|---|---|---|---|---|---|---|
| M1c | no_acquire (0% requests) | no passing iterate | 3 / 0, 88.8% | zero coverage | 0 / 0, U = 1 (vacuous) | 0 | 0 / 32 certified → zero coverage |
| M1c | always_acquire (100%) | no passing iterate | 3 / 0, 88.8% | zero coverage | 0 / 0 (vacuous) | 0 | 0 / 32 → zero coverage |
| E2 | no_acquire (0%) | no passing iterate | 3 / 0, 88.8% | zero coverage | 0 / 0 (vacuous) | 0 | 3 / 32; selected θ = 0.1053 (281 / 3, U 4.968%) → 360 / 10, **U 5.406%, fail** (unadjusted 4.666%) |
| E2 | always_acquire (100%) | **θ = −1e100** (all base-admitted) | 448 / 6, **3.874%, pass** | θ = −1e100 | 580 / 15, **U 4.485%, pass** (unadjusted 3.954%) | 0.682 | 21 / 32; θ = 0.00292 (448 / 6, U 4.267%) → 572 / 15, **U 4.547%, pass** |

Held-out test: E2 always-acquire SGR 220 / 4, grid 215 / 4; E2 no-acquire grid 136 / 3 (descriptive).

**Zero-coverage outcomes.** The historical code still evaluates the zero-coverage θ on verification and reports "0 admitted, U = 100%, No". The correct interpretation is **no certified selection**: semantically NOT_EXECUTED_NO_SELECTION, not a failed risk test. The v1.6 report states it correctly ("does not establish that no suitable classifier exists").

### 4.2 Classifying the unsuccessful outcomes

The diagnostic enumeration is newly instrumented: n and k at **every** distinct threshold, tested at v1.6's own per-test level δ/9, for descriptive classification only, with nothing certified from it.

| Configuration | Thresholds passing at δ/9 | Best U (n, k) | Classification |
|---|---|---|---|
| M1c no_acquire | **0 / 261** | 7.65% (112, 1) | **Insufficient evidence.** 133 thresholds have n ≥ 129, but all have too many violations. At higher thresholds n < 129 (sample-size infeasibility). The search behaved correctly |
| M1c always_acquire | **0 / 284** | 5.91% (209, 3) | **Insufficient evidence** (156 thresholds with n ≥ 129). The search behaved correctly |
| E2 no_acquire (SGR) | **80 / 416**, highest coverage 0.580 (n = 377) | 3.95% (270, 2) | **Search-procedure limitation.** The first test (index 325: θ = 0.0605, n = 326, k = 6, U 5.30%) fails. Every later midpoint lies at a higher index (z_min only increases after a failure), so the passing thresholds at lower θ and higher coverage are never visited. The search ends at n = 3. This follows from the update rule and holds under both the ⌊·⌋ and ⌈·⌉ conventions, since both start near m/2 |
| E2 no_acquire (grid verification) | — | — | **Insufficient evidence at verification** (passes unadjusted). Not exceedance |
| E2 always_acquire | 321 / 449 | — | Success. The returned candidate is the highest-coverage passing threshold |

**Statistical assumption violation** (layer 2/3) is unresolved rather than demonstrated. No **implementation defect** caused a failure: the floor convention did not change any outcome's pass/fail status, as the logic above shows. No failure is evidence that population risk exceeds 5%.

### 4.3 Why E2 no-acquire is non-monotone (descriptive)

Within a series of thresholds, eligible n falls as θ rises, but violations do not fall proportionally. B* can therefore fail at a middle threshold (326 / 6, U 5.30%) and pass at a lower one with more violations (377 / 7, U 4.99%). Bisection assumes that a failure at z implies failure at every lower index; the bound does not satisfy that here. The published footnote (p. 6) acknowledges that the bound can be far from the target for skewed κ. It does not discuss non-monotone bounds.

## 5. Summary

| Dimension | Status |
|---|---|
| Computational reproduction | Supported: exact (693 / 694 leaves; the exception is elapsed time) |
| Arithmetic verification | Supported: 36 + 78 trace bounds, 1,410 enumerated thresholds, 128 grid candidates, 8 verification bounds |
| Individual fixed-θ tests | Valid under IID |
| Adaptive search / published Theorem 3.2 | **Requires mathematical clarification** (data-dependent θ) |
| Adapted implementation | **Unresolved** (inherits the above). δ accounting covers the executed tests |
| Verification | Valid within the version; **not independent across development** (confirmed overlap) |
| Historical pre-specification | Unverified |
| External validity | Unverified (synthetic) |
| Scientific claim approval | **NO** |
