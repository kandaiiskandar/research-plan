# RM1-P1.4-T05-P1-S01 — CIC and LTT Source Correspondence (Task F)

Date: 7 December 2026. Author: Claude.

Evidence labels: SOURCE / RUN / CALC / REPORTED / INTERPRETATION / UNRESOLVED.

## Sources examined

| Source | File | SHA-256 | Read via |
|---|---|---|---|
| CIC (LR23): Fixed-Sequence Confidence-Interval Calibration for Finite-Sample Selective Risk Control, *Stats* 2026, 9(5), 109, DOI 10.3390/stats9050109, 19 pp. | `papers/sources/Fixed-Sequence Confidence-Interval Calibration for Finite-Sample Selective Risk Control.pdf` | `ec1e740d567a8c5cece66ad9e0b514d1df7a50f26385fd6413a5c608a36ad176` | `pdftotext -layout`, §§3.1–3.5 and §4 |
| LTT (LR14): Learn Then Test, arXiv:2110.01052v5 | `papers/sources/Learn then Test- Calibrating Predictive Algorithms to Achieve Risk Control.pdf` | `a43d0f089add075ecb4c74f71c9eb6a648e020edc70139b19360d6e717ddc0e2` | repository Markdown conversion (`papers/sources/markdown/learn-then-test--…md`), §§2.1–2.3 |

The ChatGPT package's `results.json` records the same CIC hash. I did not re-render the LTT pages; its formulas were read from the glyph-extracted Markdown, which warns that equations may be mangled. The statements quoted below are prose, not formulas.

## Correspondence table

| # | Property | What the source says (SOURCE) | Project specification (T02/T04) | Assessment |
|---|---|---|---|---|
| F1 | **Grid independence** | CIC Assumption 1: the candidate threshold set T must be fixed independently of the calibration sample. §3.5.4: scanning all unique uncertainty values from the same sample "is not covered by Theorem 2"; a pilot sample may build the grid. | T04 §8; SBR05; MA01 | **Consistent.** The project's independent-family requirement matches the source. |
| F2 | **Fixed-sequence stopping** | CIC Algorithm 1 (p.7) scans t₁ < … < t_K in ascending order, sets t̂ ← t_k while B ≤ α, and `break`s at the first failure. Eqs. (13)–(14): k̂ is the longest certified prefix, NULL when k̂ = 0. | T04 §5 B-LTT-FST; T04 §8 | **Consistent.** VP05 (RUN): P1 (99,1) passes, P2 (100,2) fails, so the procedure stops and returns P1. P3 (180,2) passes individually but is never tested. |
| F3 | **Monotonicity** | CIC p.5: "No monotonicity assumption is imposed on the population risk R(t)". Only the acceptance sets are nested. Theorem 2 does not require monotone R or independent bounds. | T02 MF10–MF12; T04 §8 | **Consistent.** Non-monotone empirical bounds are possible (T02 §7 counterexample; VP07/08 found 166 pass–fail–pass instances). |
| F4 | **Selected-threshold guarantee** | CIC Theorem 2 (p.8): P_cal(t̂ = NULL or R(t̂) ≤ α) ≥ 1 − δ, under Assumption 1 (IID calibration and deployment). | T04 §8 | **Consistent.** It is a high-probability statement over calibration, not an expectation. |
| F5 | **Prefix-wide guarantee** | Not stated as a theorem. The proof shows {R(t̂) > α} ⊆ {B(t_{k*}) ≤ α < R(t_{k*})}, where k* is the first unsafe candidate. | T04 §8: "Prefix-wide guarantee follows from same argument, but theorem states selected threshold." | **CALC, agreed.** Any unsafe certified candidate in the prefix requires k* ≤ k̂, so t_{k*} was certified. The same event inclusion therefore gives P(every certified prefix candidate has R ≤ α) ≥ 1 − δ. This is derived, not source-stated, and should be labelled that way. |
| F6 | **Stopping vs incomplete numerical search** | CIC §3.5.5: stopping at the first failure is "the price paid" for a level-δ guarantee without Bonferroni. Later safe thresholds may go unexamined, and simultaneous procedures may be preferable. §4 Table 1: Bonf-CP acceptance exceeds CIC-CP in the non-monotone scenario (REPORTED: .473 vs .424). | T04 §14 CP21 vs CL-30 | **Consistent.** CIC's stopping is a deliberate statistical design (CP21). It is distinct from the adapted-SGR numerical miss (CL-30), where a search *intended* to find qualifying thresholds missed some. VP05 illustrates CP21. |
| F7 | **Boundary convention** | CIC H₀,k: R(t_k) > α (strict); certify if B ≤ α. The CP bound is 1 at n = 0 or k = n (T04 §8). | T02 §4: H₀: r ≥ ε (conservative); p ≤ α iff U ≤ ε | **Compatible.** Both use the rule "certify when CP upper ≤ target". The project's null includes the boundary, which is a stronger error event. VP01 (RUN): 22,500-case grid, 0 disagreements between exact p ≤ α and CP U ≤ ε, and 0 in 199 near-boundary cases at 60 digits. |
| F8 | **LTT FWER framework** | LTT Theorem 1: if each p_j is super-uniform under H_j and A controls FWER at δ, then P(sup_{λ∈Λ̂} R(λ) ≤ α) ≥ 1 − δ, and any λ ∈ Λ̂ may be chosen in a data-driven way. Definition 2 allows dependent p-values. Proposition 2: Bonferroni. Algorithm 1 / Proposition 3: fixed sequence (multi-start at δ/\|J\|). Proposition 4: FWER = P(p_{j*} ≤ δ) for single-start FST. Algorithm 2 / Proposition 5: SGT (Bretz et al.). | T02 §6; T04 §§4–6 (B-LTT-B, -FST, -MFST, -SGT) | **Consistent.** Locator correction: in the repository's v5 copy, fixed sequence is Proposition 3 and SGT is Proposition 5. T04 cites "§2.3.2 Algorithm 2 Proposition 5" for SGT, which is correct. |
| F9 | **LTT vs CIC relation** | LTT §2.3.1 FST over an a-priori order. CIC Theorem 2 is the single-start FST argument applied to selection-conditional risk with a CP or Hoeffding bound. | T04 §21: B-CIC-CP ≡ B-LTT-FST when test, order, boundary and fallback match | **Consistent (INTERPRETATION).** CIC's contribution relative to LTT is the application and bound choice, not a new FWER mechanism. CIC cites conditional-binomial Theorem 1 for its fixed-threshold test. |
| F10 | **Holm** | Not part of CIC. LTT presents Bonferroni, FST and SGT. Holm is in Holm (1979) and is not re-read here. | T04 §5 | **UNRESOLVED (source not re-read).** VP04 (RUN) confirms the arithmetic: T04 example gives A, B, D; T02 example gives A only. |

## VP05 interpretation

- **Fixed sequence (α = .05)** returns P1 and never examines P3.
- **Equal Bonferroni over J = 3 (α = .05/3)** rejects P3 only (p = .005388) and selects it.

This is a constructed example and not a CIC experiment, which matches the package's README. It demonstrates F6 only, and it is not a power comparison.

## Not done

- No CIC simulation was reproduced; the published tables are REPORTED only.
- No COIN re-reading; COIN-Q01 to Q04 remain as recorded in T04 §9.
- No SCRC or Holm source re-reading.
- No journal-version comparison for LTT.
