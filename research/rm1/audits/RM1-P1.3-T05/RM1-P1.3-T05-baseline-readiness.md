# RM1-P1.3-T05 — Baseline Suitability Assessment of M1d-Q v1.6 SGR (Task H)

## 1. Classification

**Category E — Implementation requiring correction before baseline adoption**, with the guarantee characteristics of **Category D** (adapted implementation, unresolved guarantee).

| Criterion | Evidence | Rules out |
|---|---|---|
| Source fidelity | Departs from Algorithm 1 at **line 4** (⌊log₂ m⌋ instead of ⌈log₂ m⌉) and **line 5** (⌊·⌋ instead of ⌈·⌉ midpoint); puts non-admitted episodes into the index space; attributes ⌊log₂ m⌋ to the paper (source correspondence S1, S2, S12) | A, B (not source-faithful, despite the name `literal_sgr`) |
| Alternative guarantee | None is derived. δ accounting covers the executed tests, but the guarantee for data-dependent θ rests on the published Theorem 3.2, whose sketch leaves that step unaddressed (statistical audit §2, layers 2–4) | C |
| Guarantee status | Unresolved | consistent with D |
| Correctable defects | Line-4/5 conventions; documentation attribution; repeated testing from the −1e100 block; unspecified behaviour at m = 1 | → **E** |

## 2. Reusable components (no change needed)

- **Data path:** keyed-RNG episode generation and split separation; train-split margin prefit, which keeps κ fixed before calibration and avoids T04-Q01 for the score.
- **Statistics:** `v14.fixed_base`, `v14.metrics`; `v14.cp_up` (≡ B*, eq. 4); the zero-admission convention (U = 1); the strict pass test.
- **Search mechanics:** the corrected update direction and ascending-sort convention (v1.5 and v1.6).
- **Records:** the saved per-iteration trace format (`visited`); retaining the raw final iterate alongside the deployed decision; the zero-coverage reporting convention; the separate verification step.

## 3. Components requiring mathematical clarification

1. **Validity of Theorem 3.2 for data-dependent thresholds.** θ_i = κ(x_{z_i}) is an order statistic, and z_i depends on earlier outcomes on the same sample. The published sketch conditions on m_i only. A rigorous argument is needed, either located in the literature or derived (statistical audit §2, layer 3).
2. **The guarantee's scope with the composite selection** (base admission ∧ κ ≥ θ), and with the sentinel block in the index space.
3. **The error-control scope** across configurations and methods: per method 0.05; jointly 0.10 when both methods are reported (cf. AI-11, FB-04).
4. **The estimand alignment** between SGR's selective risk and the project's advisory-admission conditional risk. Both are P(violation | admitted), with the same exact binomial tail as LTT §3.2.

## 4. Components requiring implementation correction (not implemented)

1. Iteration count k = ⌈log₂ m⌉ and the ⌈·⌉ midpoint (Algorithm 1, lines 4–5, arXiv v2 p. 4).
2. A decision on the index space: either all of S_m with κ = −∞ for non-admitted episodes (as now, but documented and with repeats acknowledged), or admitted-only with m redefined. This must be stated, because it changes k, δ/k and resolution.
3. Defined behaviour for m = 1 (the paper leaves g_0 undefined).
4. Correct source attribution in the docstring, the results key and the report.
5. A fresh evaluation namespace (FB-03), because the verification overlap with v1.3–v1.5 is confirmed.
6. The finite-grid comparator's candidates are calibration quantiles. Fix them a priori or fit them on `train` (FB-01, FB-02), before using the grid as an LTT-style comparator.

## 5. Can SGR and LTT be compared under a common contract?

- **Estimand:** yes. Both control selective (conditional) risk P(Y = 1 | A = 1) using the exact binomial tail on the admitted subsample (SGR Lemma 3.1; LTT §3.2).
- **Error contract:** not as currently implemented.
  - LTT requires a family Λ fixed before calibration, with FWER control over it.
  - SGR tests adaptively chosen order-statistic thresholds, with a union bound over k visits.
  - A common contract would need (a) clarification or proof of SGR's guarantee for data-dependent θ, or a pre-specified threshold set; (b) the same δ, estimand, calibration split and verification split; (c) an explicit per-configuration or global FWER scope; (d) a matched evidence budget.
- This is a **specification task** (cf. FB-04 and FB-08) and is not implemented here.

## 6. Is any observed limitation attributable to the mechanism?

- **E2 no-acquire search miss.**
  - **What happened:** bisection after an initial failure never revisits lower thresholds. With a non-monotone B* across thresholds, it missed 80 passing thresholds (coverage up to 0.58).
  - **Is it the mechanism or the adaptation?** It follows from Algorithm 1's update rule itself, not from the floor deviation. It is therefore a **potential mechanism-level limitation** of bisection-based SGR over non-monotone empirical bounds.
  - **Why it is not established:** it is a single synthetic configuration, with an adapted selector and a project-specific κ, and no pre-specified study. Coverage is also not a guarantee: the missed thresholds would only be valid under the same unresolved guarantee.
- **M1c failures:** insufficient evidence. No threshold passes even when enumerated, so the mechanism is not implicated.
- **No finding here establishes an original mechanism-level computational limitation. RM1 is not achieved.**

## 7. Classification of all T05 findings

| Finding | Class |
|---|---|
| v1.6 reproduced exactly; 14 / 14 tests pass twice; stdout identical | Reproduced computational evidence |
| The saved traces equal the re-executed traces | Reproduced computational evidence |
| B* ≡ CP `beta.ppf`; all 1,660 bounds recomputed (36 + 78 trace, 1,410 enumerated, 128 grid, 8 verification) | Verified mathematical property |
| δ/k over k executed tests covers every test (v1.4, v1.5, v1.6) | Verified mathematical property |
| Published convention ⌈log₂ m⌉ with ⌈·⌉ midpoint; resolution and reachability analysis | Published-method correspondence; verified (index arithmetic) |
| Line-4/5 deviations; −1e100 index block; zero-coverage fallback | Published-method correspondence (adaptation / deviation) |
| v1.4 reversed search direction | Implementation defect (historical; corrected in v1.5) |
| ⌊log₂ m⌋ attributed to the paper | Implementation defect (documentation) |
| M1c: no threshold passes | Statistical feasibility limitation (insufficient evidence) |
| E2 no-acquire: bisection misses the passing region | Potential mechanism-level limitation (not established) |
| Data-dependent θ in Theorem 3.2's proof sketch | Unsupported or unresolved claim (requires clarification) |
| Grid candidates are calibration quantiles | Experimental design limitation |
| Verification episodes reused across v1.3–v1.6 (confirmed from saved sizes) | Experimental design limitation |
| Zero-coverage verification reported as "No" | Interpretation: no selection, not a failed risk test |
| No assumption violation demonstrated for IID, fixed f/κ and binary loss | — |
