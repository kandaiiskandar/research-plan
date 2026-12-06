# RM1-P1.3-T05 — Historical SGR Discrepancy Audit: v1.4, v1.5, v1.6 (Task C)

v1.4 and v1.5 were inspected **statically**: source code and saved results files only, never executed. v1.6 was re-executed (reproduction report). Bundle hashes match the committed manifest: v1.4 `e3425e2e…204b`, v1.5 `83ebfcd7…233c`, v1.6 `100b1614…5928`. The shared modules (`evaluate_v07`–`v14`, generator, schema) are byte-identical across the three bundles. v1.6 therefore still ships v1.4's `sgr_original_binary` but does not call it.

Published reference: Algorithm 1, arXiv:1705.08500v2 p. 4 (see the source-correspondence document).

## C1 — Binary-search direction

| Version | Function | Sort | Index space | On pass | On fail | Direction |
|---|---|---|---|---|---|---|
| Published | Algorithm 1 | κ (ascending implied) | 1…m (all of S_m) | z_max = z → lower θ, **more coverage** | z_min = z → higher θ, less coverage | — |
| v1.4 | `evaluate_v14.sgr_original_binary` | unique admitted κ, **descending** | 0…len(values)−1 | `hi = mid−1` → smaller index = **higher** θ = **less coverage** | `lo = mid+1` → lower θ = **more coverage** | **REVERSED** |
| v1.5 | `evaluate_v15.sgr_corrected` | unique admitted κ, descending | same as v1.4 | `left = mid+1` → lower θ = **more coverage** | `right = mid−1` → less coverage | **Corrected** |
| v1.6 | `evaluate_v16.literal_sgr` | all κ, **ascending** (non-admitted at −1e100) | 1…m | `zmax = z` → lower θ = **more coverage** | `zmin = z` → less coverage | **Correct (preserved)** |

**The v1.4 defect.** With a descending array, a *pass* should move to larger indices (lower θ, more coverage). v1.4 does the opposite. This is visible in v1.4's own saved trace (`results_v14.json`, reproduced with independent bounds in `RM1-P1.3-T05-search-trace.csv`):
- **M1c no-acquire:** every test fails, yet admitted counts *rise* 142 → 213 → 248 → … → 283.
- **E2 always-acquire:** a *pass* at 244 is followed by a test at 122, which is less coverage.

v1.5 kept a toy check of this, `audit_original_search` (saved in `results_v15.json`, risk monotone by construction). The v1.4 search moved 64 → 32 after a pass; the corrected search moved 64 → 96.

**How sorting affects direction.** Under eq. 3 (accept κ ≥ θ), coverage falls as θ rises.
- **Ascending sort:** a larger index means higher θ and less coverage, so a pass must move z_max down. This is the published update.
- **Descending sort:** the opposite update is needed. v1.5 has it; v1.4 does not.

The published line 2 does not state the direction. Only the ascending order makes lines 10–13 coherent.

## C2 — Iteration count convention

| Version | Rule | m (calibration) | Iterations | Per-test δ |
|---|---|---|---|---|
| Published | ⌈log₂ m⌉ (line 4; Theorem 3.2) | — | — | δ/⌈log₂ m⌉ |
| v1.4 | `ceil(log2(max(2, n)))`, n = calibration episodes, with **early break** when lo > hi | 700 | budget 10; 9 executed in all four configurations | 0.0125/10 |
| v1.5 | `max(1, ceil(log2(max(2, m))))`, with early break | 1,600 | budget 11; 10–11 executed | (0.05/8)/11 |
| v1.6 | `max(1, floor(log2(m)))`, no early break | 650 | **9** (published rule: 10) | 0.0125/9 |

**The published convention is ⌈log₂ m⌉.** This is arXiv v2 p. 4, Algorithm 1 line 4, and p. 5, Theorem 3.2 ("For k ≜ ⌈log₂ m⌉"). The rendered page was checked, and the NeurIPS summary agrees. v1.6's docstring, results key and report attribute ⌊log₂ m⌋ to the paper (S12). That attribution is incorrect.

### Analysis

From `iteration_convention_analysis.csv` (exhaustive over all pass/fail paths; index arithmetic only, no data):

1. **Actual maximum iterations.** Both published SGR and v1.6 run exactly k iterations, with no early stop. v1.4 and v1.5 stop early when their interval empties.
2. **Union-bound coverage.**
   - **v1.6:** k tests at δ/k each, so the allocation covers every executed test, including repeated tests of the same candidate, which are conservative.
   - **v1.4 / v1.5:** at most `steps` tests at δ/steps each, so they are also covered.
   - The ⌊·⌋ choice therefore does **not** under-allocate δ. It changes the search resolution.
3. **Resolution.**
   - **Published rule** (⌈log₂ m⌉ with ⌈·⌉ midpoint): every path ends with z_max − z_min ≤ 1, for every m checked (2–64 and selected larger m).
   - **v1.6 rule:** for every m from 2 to 64 that is not a power of two, except m = 3, 5, 9, 17 and 33 (one more than a power of two), some path ends at width 2. At m = 650, only 511 of 650 index positions can ever be tested, against 649 under the published rule.
4. **Powers of two** (m = 2, 4, …, 1024): ⌊log₂ m⌋ = ⌈log₂ m⌉. Both rules still differ in midpoint rounding.
5. **Very small m.**
   - m = 1: published k = 0, and Algorithm 1 defines no iterate (g_k undefined); v1.6 forces k = 1.
   - m = 2: both rules use k = 1.
   - m = 3: published k = 2, v1.6 k = 1.
6. **Unreachable indices.**
   - Under the ⌈·⌉ midpoint, index 1 (θ = minimum κ, i.e. accept everything) is never tested for m ≥ 2.
   - Under v1.6's ⌊·⌋ midpoint, index m is never tested.
   - With the non-admitted block in v1.6, index 1 lies in that block in all four configurations, so "all base-admitted" is reachable from any position in the block.
7. **Repeated tests.**
   - Published rule: at most one repeated test per path, when m is not a power of two.
   - v1.6 rule: no repeats in abstract index terms. In data, however, the −1e100 block maps up to 390 positions to one candidate, which produced 8 repeated tests in E2 always-acquire.

## C3 — Returned candidate

| Version | Returns | Includes a failing final iterate? | No-pass outcome |
|---|---|---|---|
| Published (arXiv) | Final iterate g_k and its bound b*_k (line 16) | Yes (b*_k may be ≥ r*) | g_k with its bound. NeurIPS (summary, unverified): vacuous zero-coverage solution |
| v1.4 | **Highest-coverage passing** visited candidate (`max(successes, key=coverage)`) | No | θ = 1e9 (zero coverage) |
| v1.5 | **Highest-coverage passing** visited candidate (`best`) | No | θ = 1e9 (zero coverage) |
| v1.6 | **Final iterate** (raw retained); deployed only if it passes | Raw yes; deployed no | θ = 1e100 (zero coverage) |

**Does the return convention preserve the guarantee?** Theorem 3.2 is **uniform** over the k visited iterations: with probability ≥ 1 − δ, R(g_i) ≤ b*_i for **all** i simultaneously. If the theorem holds (statistical audit §3), any rule that returns a visited candidate together with its own bound inherits the guarantee, whether it is the final iterate (paper, v1.6) or the best passing one (v1.4, v1.5). Deploying only when b* < r* then gives R ≤ r* with probability ≥ 1 − δ. Returning nothing (zero coverage) is trivially safe.

The final-iterate versus best-passing difference changes **coverage, not validity**, under the theorem. In v1.6 the final iterate was the best passing candidate in E2 always-acquire and failed elsewhere.

## C4 — Other implementation differences

| Aspect | Published | v1.4 | v1.5 | v1.6 |
|---|---|---|---|---|
| Risk bound | B* (eq. 4) | `beta.ppf` CP (≡ B*) | same | same |
| Pass inequality | b* **<** r* | `<` | **`<=`** | `<` |
| Admission > 0 required | not stated | yes | yes | yes |
| Index space | all of S_m | unique admitted κ | unique admitted κ | all 650 episodes (non-admitted at −1e100) |
| Ties | ≥ θ admits ties | unique values (ties collapsed) | same | ≥ θ; no ties among admitted |
| Empty selection | undefined (no B*) | U = 1 | `cp` returns 1 at n = 0 | U = 1 |
| Threshold on verification and test | g_k applied to new data | `metrics(ve, θ)` with the same θ (base-admitted ∧ κ ≥ θ) | same | same; zero-coverage θ admits nothing |
| δ budget | δ per SGR call | 0.05/(2·2) per configuration, then /steps | 0.05/8 per call, then /steps | 0.05/4 per configuration, then /9 |
| Verification α | — | 0.05/8 | 0.05/8 | 0.05/4 (non-strict ≤) |

**Note on threshold application.** θ is a value of κ, not a rank. Applied to verification data, the same θ yields a different coverage. In E2 always-acquire, the finite-grid θ = 0.00292 equals the minimum admitted calibration κ: it admits all 448 base-admitted calibration episodes, but only 572 of the 580 base-admitted verification episodes. SGR's θ = −1e100 admits all 580.

## Summary

| ID | Discrepancy | Versions | Classification |
|---|---|---|---|
| C1 | Reversed search direction | v1.4 only (corrected in v1.5, preserved in v1.6) | Implementation defect (historical; superseded) |
| C2 | ⌊log₂ m⌋ instead of ⌈log₂ m⌉, plus floor midpoint | v1.6 (v1.4 and v1.5 use ⌈·⌉ with early break) | Implementation deviation. δ accounting still covers executed tests; search resolution is reduced |
| C2-doc | ⌊log₂ m⌋ attributed to the paper | v1.6 docstring, results key, report | Documentation defect |
| C3 | Best-passing (v1.4, v1.5) vs final-iterate (v1.6) return | v1.4, v1.5 vs v1.6 | Adaptation; coverage-relevant, not validity-relevant under Theorem 3.2's uniform statement |
| C4a | Non-admitted episodes in the index space | v1.6 | Adaptation causing repeated tests of one candidate (conservative) |
| C4b | Non-strict `<=` in the SGR pass test | v1.5 | Minor deviation from line 10 |
| C4c | Unique-value index space (ties collapsed) | v1.4, v1.5 | Adaptation (the published index is over S_m) |
