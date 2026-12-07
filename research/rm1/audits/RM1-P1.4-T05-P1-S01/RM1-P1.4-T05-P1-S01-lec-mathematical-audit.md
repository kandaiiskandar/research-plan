# RM1-P1.4-T05-P1-S01 — LEC Mathematical Audit (Task E)

Date: 7 December 2026. Author: Claude (independent verifier). Branch `j1/manuscript-v2-evidence-review`, HEAD `ecd00c3dcdc85ec4bdbb0ca6cee16303117f9b4e`. Nothing committed.

Evidence labels: **SOURCE** (read in the supplied paper), **RUN** (executed by Claude, recorded), **CALC** (exact derivation by Claude), **REPORTED** (stated by ChatGPT's package, not re-derived), **INTERPRETATION**, **UNRESOLVED**.

This audit is internal research evidence. It is not a public claim, and nobody has contacted the authors. Every conclusion is conditional on independent expert review (see §7).

## 1. Source identity

- **SOURCE.** File: `papers/sources/LEC- Linear Expectation Constraints for Selection-Conditioned Risk Control in Selective Prediction and Routing Systems.pdf`, SHA-256 `e5a257772cdc8af1a151a6f5d2ff5a513ba372d85a2a20f619f259add20f24ea`. The ChatGPT package's `results.json` records the same hash, so both verifiers examined the same file.
- **SOURCE.** arXiv:2512.01556v3 (26 May 2026), marked "Accepted by ICML 2026 Regular".
- **RUN.** I checked the version with the arXiv API from the container: v3 is the latest version, and v4 returns 404.
- **UNRESOLVED.** The ICML camera-ready version was not available. All findings apply to v3 only.

Locators:

| Item | Location in v3 |
|---|---|
| Theorem 3.1 and Eqs. (5)–(7) | p.4 |
| Theorem 3.2 and Eqs. (9)–(11) | p.4 |
| Appendix A.1, Eqs. (17)–(18) | pp.13–14 |
| Appendix A.2, Eqs. (20)–(25) | pp.14–15 |
| Algorithm 2 | p.20 |

I inspected pp.4, 13, 14 and 20 visually (rendered at 130 dpi), and the rest through `pdftotext`.

## 2. E1 — The actual theorem (SOURCE)

**Theorem 3.1.** Calibration and test examples are assumed exchangeable. λ̂ is defined by Eq. (7) from D_cal. The theorem claims Pr(err_{n+1} = 1 | u_{n+1} ≤ λ̂) ≤ α, with probability taken jointly over calibration and test, and the guarantee is vacuous if P(accept) = 0.

The theorem states no continuity assumption, no tie-breaking assumption and no sample-size assumption.

**Eq. (5) feasibility.** λ is feasible if Σ_{j ≤ k(λ)} (err_(j) − α) ≤ −1.

- Eq. (6) defines the feasible set Λ_α.
- Eq. (7) defines λ̂ = sup Λ_α.
- If Λ_α is empty, the method abstains on every input.

**Algorithm 2.** The candidates are the sorted calibration scores. For each candidate, L(λ) = Σ_i (Z_i − αS_i), with S_i = 1{u_i ≤ λ} (ties included). The algorithm scans in ascending order, keeps the last feasible candidate, and returns NULL if none is feasible.

**Theorem 3.2 (routing).** This is the same exchangeability assumption with (λ̂_a, λ̂_b) being *any* solution of Eq. (11), i.e. the argmax of empirical acceptance over the feasible set of Eq. (10). It claims Pr(err_{n+1} = 1 | S_{n+1}(λ̂) = 1) ≤ α.

The routing rule is:
1. Accept from model a if u_a ≤ λ_a.
2. Otherwise accept from model b if u_b ≤ λ_b.
3. Otherwise abstain.

## 3. E2 — Exchangeable counterexample to Theorem 3.1 (RUN + CALC)

**Construction.** Six fixed pairs (score i, err 1{i = 0}) for i = 0, …, 5. A uniformly random permutation gives 5 calibration points and 1 test point, with α = 1/5. Scores are distinct, so ties play no part.

The result was enumerated exactly with `Fraction` over all 720 permutations (`lec_counterexamples.py`, written from the paper before the package arrived).

- **Score 0 is the test point (120 permutations).** The five calibration points are all correct, so L(5) = −5/5 = −1 and the threshold λ̂ = 5 is feasible. The test point has score 0 ≤ 5, so it is accepted, and it is an error.
- **Score 0 is in calibration (600 permutations).** Every nonempty prefix contains the error. A prefix of j points gives L = 1 − j/5 ≥ 0 for j ≤ 5, so nothing is feasible and the method abstains (NULL).

| Quantity | Exact value |
|---|---|
| P(accept) | 1/6 |
| P(err and accept) | 1/6 |
| Conditional risk | **1**, which exceeds α = 1/5 |

The result is the same under the Eq. (7) supremum reading (λ̂ = +∞ when the largest score is feasible).

P(accept) = 1/6 > 0, so the theorem's vacuity clause does not apply.

## 4. E3 — IID counterexample to Theorem 3.1 (RUN + CALC)

**Construction.** The population puts probability 3/10 on (score 0, err 1) and 7/10 on (score 1, err 0). There are 5 IID calibration points, 1 IID test point, and α = 1/5. All 64 sequences were enumerated.

A threshold is feasible only when all five calibration points are (1, 0), in which case λ̂ = 1 and every test point is accepted.

| Quantity | Exact value |
|---|---|
| P(accept) | 16807/100000 = 0.7⁵ |
| P(err and accept) | 50421/1000000 |
| Conditional risk | **3/10**, which exceeds 1/5 |

The result is identical under the supremum reading.

The ChatGPT package's VP10 and VP11 report exactly the same rationals. My script was written independently, before the package arrived (see `result-comparison.csv`).

**General family (CALC, analytical; not enumerated beyond n = 5).** Take the E2 design with n calibration points and one error at the lowest score.
- If the error is the test point (probability 1/(n+1)), calibration is feasible whenever n ≥ 1/α, and the error is accepted.
- If the error is in calibration, any prefix of length j gives 1 − αj, which is ≤ −1 only when j ≥ 2/α.

So for every α and every n with 1/α ≤ n < 2/α, the conditional risk equals 1. The violation is therefore not peculiar to n = 5. For large n relative to 1/α this particular construction stops violating the bound. I did not determine the asymptotic behaviour (UNRESOLVED).

## 5. E4 — The proof step at Eq. (17) (SOURCE + CALC)

Appendix A.1 writes W_i(λ) = Z_i(λ) − αS_i(λ) and asserts (Eq. 17):

E[W_{n+1}(λ̂)] = (1/(n+1)) E[Σ_{i=1}^{n+1} W_i(λ̂)].

This equality needs the vector (W_1(λ̂), …, W_{n+1}(λ̂)) to be exchangeable, which in turn needs λ̂ to be a **symmetric** function of all n+1 points. In LEC, λ̂ is computed from the n calibration points only, so it treats the test point asymmetrically.

Conformal risk control (Angelopoulos et al. 2024), which the appendix cites for this step, avoids the problem by:
1. working with a symmetric "oracle" threshold λ̂′ over all n+1 points, and
2. relying on monotonicity of the loss in λ to relate λ̂′ to λ̂.

Neither condition is available here. The transformed loss Z − αS is not monotone in λ: adding a correct point lowers it, and adding an error raises it. So the cited argument does not transfer.

**Numerical confirmation (CALC, E2).**

| Side of Eq. (17) | E2 | E3 |
|---|---|---|
| LHS: E[W_test] | **2/15** | 16807/1000000 |
| RHS: E[mean of W over all n+1] | **−1/180** | −50421/2000000 |

The equality fails in both examples. Once Eq. (17) is assumed, the rest of the argument (Eq. (18): substitute Σ_cal W ≤ −1 and W_{n+1} ≤ 1) would go through. The error is located at Eq. (17).

The ChatGPT package states the same E2 values (LHS 2/15, RHS −1/180, with NULL treated as abstention), so we agree on this.

**A secondary textual point (SOURCE + INTERPRETATION).** Eq. (7) defines λ̂ as a supremum. When the feasible prefix ends strictly inside the calibration sample (k < n), the supremum is the open endpoint of an interval [u_(k), u_(k+1)) and is not attained, whereas Algorithm 2 returns u_(k). The two readings differ only on the boundary. In both counterexamples they give identical results (§3, §4), so this point does not affect the disposition.

## 6. E5 — Adversarial review and extension to Theorem 3.2

### Objections I considered

| Objection | Assessment |
|---|---|
| (a) The counterexample relies on ties or discreteness. | E2 has distinct scores, and a continuous jitter preserving the order leaves every quantity unchanged. Rejected. |
| (b) The theorem only means the guarantee given that a threshold is returned. | The stated probability is Pr(err \| accepted), jointly over calibration and test, which is what was computed. Conditioning additionally on "λ̂ ≠ NULL" does not change it, because acceptance implies non-NULL. Rejected. |
| (c) The example is degenerate (n = 5, the minimum feasible size). | The family in §4 gives violations for every n in [1/α, 2/α). The theorem claims validity for every finite n. Rejected. |
| (d) Exchangeability is meant in a stronger sense. | E3 is IID, which is the strongest standard assumption. Rejected. |
| (e) An implementation detail differs. | Both Algorithm 2 and the Eq. (7) reading were checked. Rejected. |
| (f) The ICML camera-ready may differ. | Possible. **UNRESOLVED.** Findings are limited to v3. |

### Extension to Theorem 3.2 (RUN + CALC — new; not in the ChatGPT package)

`lec_routing_check.py` embeds E2 and E3 as the primary model of the two-model routing system. The secondary model is degenerate: u_b ≡ 0 and err_b ≡ 1 for every example. The joint tuples (u_a, u_b, err_a, err_b) remain exchangeable (E2) or IID (E3), and Theorem 3.2 states no non-degeneracy assumption.

Eqs. (10)–(11) were evaluated exactly over a threshold grid that realises every distinct acceptance pattern for calibration and test points. The test decision was recorded under **every** argmax solution.

| Case | Outcomes | Abstain | Test decision identical across all solutions | P(accept) | P(err & accept) | Conditional risk |
|---|---|---|---|---|---|---|
| E2-routing | 720 | 600 | yes | 1/6 | 1/6 | **1** |
| E3-routing | 64 | 62 | yes | 16807/100000 | 50421/1000000 | **3/10** |

The appendix proof of Theorem 3.2 (Eq. 22) repeats the A.1 step: it asserts that the system-level pairs (S_i(λ̂), Z_i(λ̂)) are exchangeable while λ̂ is computed from calibration only.

## 7. Disposition

**Classification (my result, for researcher decision).**

1. **Theorem 3.1, as stated in the supplied arXiv v3**, with either Algorithm 2 or the Eq. (7) reading: an exact counterexample is **confirmed** under every stated assumption, both exchangeable (E2) and IID (E3). The proof gap is at Appendix A.1 Eq. (17). This status is **CONFIRMED (CALC/RUN)**, and it agrees with ChatGPT's package.
2. **Theorem 3.2, as stated in v3:** I **established** by exact enumeration that the same construction, with a degenerate secondary model, contradicts the stated guarantee. The analogous proof step is Eq. (22). This is **CALC/RUN by Claude only**, not yet reviewed by ChatGPT or by an independent mathematician. The package explicitly did *not* test Theorem 3.2. I record this as an established internal finding, **not** a published or external claim, so the brief's instruction ("do not claim … unless separately established") is respected by labelling it as newly established here and pending review.

**What this does not establish.**
- It does not show that the *method* is useless in practice, or that the paper's experimental results are wrong (none were reproduced).
- It does not show that the camera-ready version contains the same statements.
- It does not show that a corrected statement, with a symmetric or monotone construction or a different guarantee, would fail.

**Project consequences (INTERPRETATION, consistent with T04 §10 and §20).** B-LEC and B-LEC-ROUTING should remain BC04 diagnostic comparators only. Numerical equivalence of the linear scan validates computation, not a guarantee. CP29 and CP30 (the LEC asymmetry audit and the routing proof concern) are both supported by computation.

**Constraints observed.**
- No author contact and no public statement.
- No registers changed.
- LEC-Q01 (independent expert review) remains open and is required before any external use.
