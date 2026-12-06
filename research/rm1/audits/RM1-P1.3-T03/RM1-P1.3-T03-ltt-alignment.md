# RM1-P1.3-T03 — Structural Alignment of the v1.9 Calibration with Learn Then Test (LR14)

**Scope.**
- This is a structural comparison of `evaluate_v19.calibrate` against the LTT framework.
- LTT, fixed-sequence testing, graphical testing, alternative multiplicity procedures and CRC were **not** implemented or run.
- The LTT reference is the paper converted into the repository: `papers/sources/markdown/learn-then-test--calibrating-predictive-algorithms-to-achieve-risk-control.md` (Angelopoulos, Bates, Candès, Jordan, Lei). Its equations were extracted glyph-by-glyph; check the PDF before quoting.

## 1. LTT in brief (as needed for this comparison)

1. Fix a finite set Λ of configurations before using calibration data.
2. For each λ ∈ Λ, take the null hypothesis H_λ: R(λ) > α (the risk exceeds the tolerance).
3. Compute a valid p-value p_λ from calibration data (for binary losses, for example, an exact binomial tail).
4. Apply a familywise-error-controlling procedure at level δ to obtain the rejected set Λ̂.
5. Then P(R(λ) ≤ α for all λ ∈ Λ̂) ≥ 1 − δ. Any λ chosen from Λ̂ (for example the one with the highest utility) carries the guarantee.
6. Bonferroni is a valid FWER procedure. The paper also proposes more powerful options (fixed-sequence testing for monotone families, graph-based procedures).

## 2. Element-by-element comparison

| LTT element | v1.9 implementation | Status |
|---|---|---|
| Fixed finite family Λ | 5 offsets per (environment, method), from module constants. The base margin is fitted on the disjoint `train` split | **Present** [code]. Fixed relative to calibration data. Pre-registration of the constants is unverifiable |
| Candidate-specific risk hypothesis | Implicit: "sequence risk ≤ 0.05". H_λ: P(unsafe sequence \| eligible) > 0.05 | **Present (implicit)**. Risk is a *conditional* (ratio) risk; see §3 |
| Valid candidate-specific test | CP upper(k, n, α) ≤ 0.05. Verified equivalent, for all 40 candidates, to the exact binomial p-value P(Bin(n, 0.05) ≤ k) ≤ α [calc]. Valid under H_λ conditional on n, for IID sequences | **Present** (as a bound, not as an explicit p-value) |
| FWER control | Bonferroni over 40 candidates (α = 0.00125 each), spanning 8 separate selection problems | **Present.** Valid, and more conservative than the per-problem family LTT would use |
| Selection among certified | Highest calibration coverage among passing candidates per (environment, method) | **Present.** Permitted by LTT |
| Empty Λ̂ | Returns `None` and the fallback is reported as coverage 0, not as a certificate | **Present.** Consistent with LTT (no valid configuration) |

## 3. Differences

1. **Conditional (ratio) risk with random n.** LTT is usually stated for an expected loss over calibration points. v1.9 tests a risk conditional on eligibility, with a random number n of eligible sequences. The exact binomial test conditional on n is valid for IID sequences. Whether this matches LTT's formal setting precisely needs a short proof sketch, which has not been written.
2. **Multiplicity procedure.** Plain Bonferroni over a family 8× larger than any single selection problem. Under LTT the equivalent per-problem Bonferroni family would be 5 (α = 0.01). LTT's fixed-sequence procedure would exploit monotonicity. **Neither alternative was run.** The monotonicity of risk in the offset is not established anyway: the observed sequence risk is non-monotone in several rows (e.g. M1c `none`: .138, .091, .063, .083, .087).
3. **No explicit p-values.** The code works with upper bounds. This is equivalent for the exact binomial test (verified) but not reusable as-is with p-value-based FWER procedures.
4. **Utility of the selection.** LTT treats the risk control and the objective separately, as v1.9 does. v1.9's objective (coverage) is computed on the same calibration data. This is permitted by LTT.
5. **Data-dependent base point.** The family is centred on a training-fitted margin. This is acceptable when the train and calibration splits are independent, as the code shows they are.

## 4. Verdict

The v1.9 calibration is **structurally consistent with a Bonferroni-corrected LTT procedure using exact binomial tests on a conditional sequence-level risk**. It should **not** be labelled a source-faithful LTT implementation yet. Still needed:
- a written proof that conditioning on eligibility preserves validity in LTT's formal setting;
- an explicit p-value formulation;
- confirmation (by a pre-registration record or a researcher statement) that the candidate constants were not chosen after inspecting calibration outcomes.

**Relevance to RM1 [interpretation].** The empty certified set in v1.9 is *not* evidence that an LTT-type procedure is weak. Any valid procedure needs n ≥ 131 eligible zero-violation sequences at α = 0.00125, or n ≥ 59 at α = 0.05 even with a single test. A stronger multiplicity procedure changes the δ in that bound, not the dependence on n. Any later comparison against stronger calibration mechanisms must therefore control the sample size and the family definition first.
