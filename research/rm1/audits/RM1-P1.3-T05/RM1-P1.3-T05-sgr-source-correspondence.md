# RM1-P1.3-T05 — SGR Source Correspondence: Geifman & El-Yaniv (2017) Algorithm 1 vs M1d-Q v1.6 (Task B)

## 0. Source availability and references

| Item | Detail |
|---|---|
| Primary text used | Y. Geifman and R. El-Yaniv, *Selective Classification for Deep Neural Networks*, arXiv:1705.08500v2 (12 pp., PDF created 2017-06-02). Fetched from https://arxiv.org/pdf/1705.08500v2 in this task; SHA-256 `91899dfcbc41553f571f7a491839733e4d16f81d82e9274278e8f06ffc42022b`. Not copied into the repository (third-party copyright); retrieve it from that URL and check the hash. Algorithm 1 was checked against the rendered p. 4, so the ceiling brackets ⌈·⌉ are confirmed, not inferred from text extraction |
| Version cited by v1.6 | NeurIPS 2017 (Advances in NIPS 30), proceedings PDF, Algorithm 1 p. 4 |
| NeurIPS cross-check | proceedings.neurips.cc was **not reachable** from the workspace shell (refused; not retried). It was read only through a summarising web-fetch tool. That summary reports Lemma 3.1 on p. 3, Algorithm 1 and Theorem 3.2 on p. 4, and the same Algorithm 1 lines: k = ⌈log₂ m⌉, z = ⌈(z_min+z_max)/2⌉, δ/⌈log₂ m⌉, on pass z_max = z, output g_k. It also reports a footnote: "if (S_m, δ, r*) is infeasible, the algorithm returns a vacuous solution with zero coverage". **The NeurIPS wording is not verbatim-verified.** All page and line citations below are to arXiv v2 unless marked "NeurIPS (summary)" |
| Blocker status | **No blocker** for the algorithm and guarantee text (arXiv v2 primary). **Partial limitation:** NeurIPS camera-ready wording unverified verbatim |
| Not used | Historical project reports were not used to infer the published algorithm. The authors' source code was not examined; it is not in the repository and was not requested |

## 1. Published definitions (arXiv v2)

- **Selective risk** (§2, p. 3, eq. 1): R(f, g) = E_P[ℓ(f(x), y) g(x)] / φ(f, g), with coverage φ(f, g) = E_P[g(x)].
- **Goal** (§2, p. 3, eq. 2): Pr_{S_m}{R(f, g) > r*} < δ. Among such g, maximise coverage.
- **Confidence-rate function** κ_f : X → ℝ⁺ (§3, p. 3). No assumption is made on κ_f except its ranking interpretation.
- **Selection function** (§3, p. 4, eq. 3): g_θ(x) = 1 if κ_f(x) ≥ θ, else 0.
- **Empirical selective risk and coverage** (§3, p. 4): r̂(f, g | S_m) is computed on the g-projection g(S_m).
- **Loss**: 0/1 (§3, p. 3).
- **Lemma 3.1** (pp. 4–5, eq. 4; Gascuel & Caraux 1992): B*(r̂, δ, S_m) solves Σ_{j=0}^{m·r̂} C(m, j) bʲ (1−b)^{m−j} = δ, and Pr{R(f | P) > B*} < δ.
- **Theorem 3.2** (p. 5): with S_m IID from P and k = ⌈log₂ m⌉, Pr_{S_m}{∃i : R(f | P_{g_i}) > B*(r̂_i, δ/k, g_i(S_m))} < δ.
  - **Proof sketch** (p. 5): for any fixed value of m_i, apply Lemma 3.1 to the projected distribution, sum over m_i, then take a union bound over k.
- **Footnote 1** (p. 6): "While Theorem 3.2 always holds", the bound may be far from the target if κ is severely skewed.

## 2. Line-by-line correspondence

v1.6 implementation: `evaluate_v16.literal_sgr` (`evaluate_v16.py`, SHA-256 prefix in the environment manifest), with `v14.metrics` and `v14.cp_up`.

| Algorithm 1 line (arXiv p. 4) | Published | v1.6 | Status |
|---|---|---|---|
| 1 | SGR(f, κ_f, δ, r*, S_m) | `literal_sgr(cal, delta=.05/4, target=.05)`. f = frozen first-admissible-plan rule with a train-fitted margin. κ = capacity − score − margin of the admitted plan. S_m = 650 calibration episodes | **Adaptation** (no neural classifier; problem-specific κ) |
| 2 | Sort S_m by κ_f (direction not stated) | Ascending sort of κ, with base-non-admitted episodes given κ = −1e100 (they sort to the bottom) | Direction **consistent**: ascending is the only order under which lines 10–13 move toward more coverage on a pass. The **non-admitted block is an adaptation** (§3, item 5) |
| 3 | z_min = 1, z_max = m | `zmin, zmax = 1, m` with m = 650 (all episodes, including non-admitted) | Matches. m counts the whole sample, as in the paper |
| 4 | for i = 1 to **k = ⌈log₂ m⌉** | `k = max(1, int(floor(log2(m))))`: **9** for m = 650 (paper: **10**) | **DISCREPANCY S1** |
| 5 | **z = ⌈(z_min+z_max)/2⌉** | `z = floor((zmin+zmax)/2)`: first z = 325 (paper: 326) | **DISCREPANCY S2** |
| 6 | θ = κ_f(x_z) | `theta = c[z-1]` (1-based z on the sorted array) | Matches |
| 7 | g_i = g_θ (accept κ ≥ θ) | `v14.metrics`: keep = base_admit ∧ (κ ≥ θ) | Matches, with a **composite** selection (base admission ∧ threshold). At θ = −1e100 it accepts all base-admitted episodes |
| 8 | r̂_i on g_i(S_m) | k / n among kept episodes | Matches (0/1 loss = reference violation of the admitted action) |
| 9 | b*_i = B*(r̂_i, **δ/⌈log₂ m⌉**, g_i(S_m)) | `cp(k, n, delta/k)` = `beta.ppf(1−δ/k, k+1, n−k)`; 1 if n = 0 or k = n. Here δ/k = 0.0125/9 | B* formula **equivalent** to eq. 4 (independent bisection agrees within 7 × 10⁻¹⁷). Allocation uses floor k (**S3**) |
| 10 | if b*_i **<** r* | `passes = n > 0 and upper < target` | Strict inequality matches. n > 0 is an added, conservative condition |
| 11 | z_max = z | `if passes: zmax = z` | Matches |
| 13 | z_min = z | `else: zmin = z` | Matches |
| 16 | Output (f, g_k) and b*_k | Returns the raw final iterate (`raw_final_theta`, `raw_final_upper`, `raw_final_pass`). The **deployed** θ is the final iterate if it passes, else 1e100 (zero coverage) | Raw output matches. The zero-coverage fallback is **not in the arXiv algorithm**; it corresponds to the infeasible-case footnote reported (unverified) for NeurIPS (**S8**) |
| Theorem 3.2 assumptions | IID S_m; fixed f and κ_f; union bound over the k iterations | Calibration episodes IID by keyed-RNG construction. f and κ are fixed before calibration (margin from the separate `train` split). Union bound over the 9 executed tests | Assumptions on f, κ and IID **hold by construction**. The status of the theorem itself is discussed in the statistical audit §3 |

## 3. The 15 required items

| # | Item | Published (location) | v1.6 (location) | Finding |
|---|---|---|---|---|
| 1 | Confidence-score ordering | Line 2, direction unstated; g_θ accepts κ ≥ θ (eq. 3, p. 4) | `np.argsort(..., kind='stable')` ascending | Consistent |
| 2 | Interval initialisation | Line 3: [1, m] | `zmin, zmax = 1, m` | Matches |
| 3 | Midpoint | Line 5: ⌈·⌉ | `floor` | **S2**. With the ceiling rule index 1 (accept everything) is never tested; with floor, index m is never tested. With floor, the search can stop at width 2 for most m that are not powers of two (m = 650: 511 of 650 indices reachable vs 649) — `iteration_convention_analysis.csv` |
| 4 | Candidate threshold | Line 6: κ_f(x_z), an order statistic of S_m | `c[z-1]`, including the −1e100 block | 202–390 of 650 index positions map to one candidate ("all base-admitted"). In E2 always-acquire, iterations 2–9 test that same candidate 8 times |
| 5 | Admitted count | \|g_i(S_m)\| | `v14.metrics['admitted']` | Matches (composite selection) |
| 6 | Errors / violations | m_i · r̂_i | `v14.metrics['violations']` | Matches |
| 7 | Upper bound | Eq. 4 | `beta.ppf(1−δ', k+1, n−k)` | Equivalent (verified on 36 trace bounds, max difference 2.2 × 10⁻¹⁶) |
| 8 | Confidence allocation | δ/⌈log₂ m⌉ (line 9; Theorem 3.2) | δ/⌊log₂ m⌋ = 0.0125/9 | **S3**. Each executed test is charged δ/k and exactly k tests run, so the union bound covers all executed tests. The per-test level is larger than the paper's 0.0125/10 because fewer tests are run |
| 9 | Update direction | Lines 10–13 | Same | **Correct in v1.6** (see historical audit C1) |
| 10 | Number of iterations | ⌈log₂ m⌉; no early stop | ⌊log₂ m⌋ (min 1); no early stop | **S1**. Equal only when m is a power of two. m = 1: paper k = 0 (no iterate defined); v1.6 k = 1 |
| 11 | Threshold ties | Not addressed; g_θ with ≥ admits all ties at θ | Same (≥). `kind='stable'` | No ties among admitted κ in any configuration (`calibration_summary.json`). Ties exist only in the −1e100 block |
| 12 | Zero admissions | Not addressed (eq. 4 has no solution for m_i = 0) | `cp(·, 0, ·) = 1`; pass requires n > 0 | Conservative |
| 13 | Final threshold returned | g_k, b*_k (line 16) | Final iterate, retained raw. Deployed only if passing | Matches for the raw output |
| 14 | No candidate satisfies r* | arXiv: outputs g_k with its (possibly large) bound b*_k. NeurIPS (summary): vacuous zero-coverage solution | Deployed θ = 1e100 (zero coverage); verification then reports 0 admitted, U = 1 | Consistent with the NeurIPS footnote as summarised. Unverified verbatim |
| 15 | Assumptions | IID S_m; fixed f and κ_f; 0/1 loss; union bound over k (Theorem 3.2, p. 5) | Satisfied by construction for IID, fixed f and κ, and binary loss. Thresholds are data-dependent order statistics, as in the paper | See statistical audit §3: the proof sketch's fixed-g_i step |

## 4. Documentation discrepancies

- **S12.** The `literal_sgr` docstring ("k=floor(log2(m))", attributed to "NeurIPS 2017 p4"), the results key `SGR_source_audit.k_rule = 'floor(log2 m)'`, and the v1.6 report ("union correction across at most floor(log2(m)) adaptive evaluations") all attribute ⌊log₂ m⌋ to the publication. The publication specifies **⌈log₂ m⌉** (arXiv v2 p. 4, line 4, and Theorem 3.2). The NeurIPS summary agrees.
- The v1.6 report's other descriptions are accurate: ascending sort, on-pass z_max = z, δ/k, final-iterate output, and the zero-coverage fallback flagged as outside the literal pseudocode.

## 5. Verdict

v1.6's `literal_sgr` reproduces Algorithm 1's **structure**: sort, index interval, order-statistic threshold, B* at δ/k, strict pass test, update direction, final-iterate output. It **departs** from the published **iteration count (line 4)** and **midpoint rounding (line 5)**, and it places non-admitted episodes in the index space. **It is not source-faithful at line level**, despite the name `literal_sgr`. It is an adapted SGR-structured search with a fixed rule-based selector in place of the paper's neural classifier.
