# RM1-P1.3-T03 — Statistical Audit (Tasks B and D)

Source: `m1dq-risk-coverage-deadline-v1.9.zip` (SHA-256 `40aa0443…fa33`) and `m1dq-risk-target-power-baseline-v2.0.zip` (`173a0e32…19af5`), from commit `6020407`. The shared modules `evaluate_v18.py`, `evaluate_v19.py`, `m1dq_generator_v04.py` and `results_v19.json` are byte-identical across the two bundles.

Evidence labels:
- **[code]** — verified by reading the source.
- **[run]** — verified by execution in this task.
- **[calc]** — independent recalculation without scipy, using exact binomial tails with 60-digit Decimal arithmetic.
- **[unverifiable]** — would need historical pre-registration evidence that is not available.

---

## Part 1 — Static implementation audit (Task B)

| # | Question | Finding | Basis |
|---|---|---|---|
| 1 | **Dataset generation** | Fully synthetic. `m1dq_generator_v04.make_episode` builds latent loads, hazards, capacity, faults and sensor channels. All randomness comes from `keyed_rng(seed, split, episode, stream, index)`: a fresh `numpy.default_rng` seeded with SHA-256 of the JSON key, so there is no global RNG call-order dependence. Environment M1c uses the M1c reference (`reference(e, T=9)`). Environment E2_cumulative replaces loads and hazards with an independent transition law and a cumulative-exposure consequence rule (`evaluate_v11.second_reference`) | [code] |
| 2 | **Partitions** | `train` (80 independent episodes, `make_paired('train', 80)`, indices 0–79); `calibration` (80 sequences); `selection` = verification (100 sequences); `evaluation` = test (45 sequences). Sequence episodes use indices `sequence_id*8 + step + 100000`. Split names are part of every RNG key | [code] |
| 3 | **Seed / RNG** | Master seed 71027 (`evaluate_v07/v10/v16`). Request coin `keyed_rng(71027, split, idx, 'v10_request_coin')`. Fault and scenario `keyed_rng(…, 'v10_unit_assignment')`. Cluster bootstrap seed 117. The reproduction was identical with and without `PYTHONHASHSEED`, so the output is deterministic | [code] [run] |
| 4 | **Environments** | 2: `M1c`, `E2_cumulative` | [code] |
| 5 | **Candidate configurations** | 4 methods (`none`, `random`, `proximity`, `uncertainty`) × 5 margin offsets (0, .08, .16, .24, .32) added to a per-environment **prefit base margin**, × 2 environments = **40**. Base margins: M1c 0.05, E2 −0.10 | [code] [run] |
| 6 | **Sampling units** | Calibration and verification unit = one **8-decision sequence**. The estimand counts only *eligible* sequences (≥ 1 admitted decision) | [code] |
| 7 | **Within-sequence dependence** | The 8 episodes in a sequence are independent latent worlds. Dependence enters only through the token-bucket acquisition state (`random`, `proximity`, `uncertainty`; budget 4, initial 2, refills at steps 3 and 6). For `none`, decisions within a sequence are independent. Sequences are mutually independent by construction | [code] |
| 8 | **Reference violation** | A decision is `bad` if the admitted action's evaluator label is true. A sequence is `unsafe` if any admitted decision is bad. Labels are researcher-constructed synthetic consequences, not external references | [code] |
| 9 | **Admission criterion** | `choose(scores, capacity, margin)`: the first of A1 > A2 > A3 with `score + margin ≤ capacity`, else `NO_OPERATION`. `ABSTAIN` if the synthetic elapsed time exceeds 15 ms. Acquisition replaces `cheap` with `more` scores when a token is spent | [code] |
| 10 | **Statistical test / bound** | One-sided Clopper–Pearson upper bound on sequence risk: `beta.ppf(1−α, k+1, n−k)`; 1 if n = 0 or k = n (`evaluate_v18.seq_upper`). Pass if `upper ≤ 0.05` and n > 0. This is equivalent to an exact binomial p-value test (Part 2.4) | [code] [calc] |
| 11 | **Multiplicity** | Bonferroni: α = 0.05/40 = 0.00125 per calibration candidate, across both environments and all 4 methods, although selection runs separately per (environment, method). Verification family: α = 0.05/8 | [code] |
| 12 | **Selection** | Per (environment, method): among passing candidates, the one with the highest calibration coverage; none passing ⇒ `None` | [code] |
| 13 | **Zero admissions** | n = 0 ⇒ upper = 1 ⇒ not certified (`test_zero_admission_not_certified`) | [code] [run] |
| 14 | **Empty certified set** | `selected_margins[method] = None`. Verification and test report coverage 0 with status "NO ELIGIBLE CALIBRATION CANDIDATE; do not interpret as 0% risk certificate" | [code] [run] |
| 15 | **Leakage** | No leakage found. Evaluator labels (`oracle`) are excluded from `public_input`, enforced by assertions and tests. Each split uses a distinct RNG key. Calibration reads only calibration sequences. The acquisition fit and base margin use only `train`. Verification and test never feed back into selection | [code] [run tests] |

**Was the candidate family fixed before calibration?**
- *From the code:* yes.
  - `OFFSETS`, `METHODS` and `ENVIRONMENTS` are module constants.
  - The only data-dependent element is the base margin, chosen on the disjoint `train` split before calibration data are generated or read.
- *Not verifiable:* whether these constants were chosen before an earlier inspection of calibration results in prior versions. No pre-registration exists in any accessible artefact [unverifiable].

**Design observations (not defects):**
- **O-1.** The base margin is chosen by `evaluate_v14.prefit_margin`, which maximises training coverage subject to **decision-level** conditional risk ≤ 5 % with a 50 ms deadline. Certification is then on **sequence-level** risk with a 15 ms deadline. The base operating point is therefore not tuned for the certified estimand.
- **O-2.** The Bonferroni family (40) spans 8 independent selection problems. A per-problem family (5) is also a valid FWER design, but it would be a methodological change. It is not applied here.
- **O-3.** Larger offsets reduce violations but also reduce eligible sequences: n falls from 80 to 22. The zero-event bound therefore rises (8.0 % → 26.2 %) exactly where observed risk falls.

---

## Part 2 — Feasibility and power verification (Task D)

### 2.1 Zero-violation upper bound, U(n, δ) = 1 − δ^(1/n)

| Setting | Code (scipy `beta.ppf`) | Independent closed form [calc] | Independent bisection on exact binomial tail [calc] |
|---|---|---|---|
| n = 80, δ = 0.05/40 = 0.00125 | 0.08016194039003255 | **0.0801619403900325880…** | 0.0801619403900325880… |

**8.0162 % > 5 %** — matches the reference value. At n = 80 the family sizes give:

| Family | δ | U(80) |
|---|---|---|
| single check | 0.05 | 3.675 % |
| two checks | 0.025 | 4.506 % |
| eight checks | 0.00625 | 6.147 % |
| forty checks | 0.00125 | **8.016 %** |

### 2.2 Minimum eligible n for certification with zero violations

- n ≥ ln δ / ln(1 − 0.05) = −6.68461 / −0.05129 = **130.32 → 131** [calc].
- Boundary check:
  - U(130) = 5.0120 % (fails);
  - U(131) = 4.9748 % (passes).
- Integer rounding (`math.ceil`) is correct. The `≤` comparison cannot sit at exact equality for these δ.
- By family: 59 / 72 / 99 / 131 — identical to `results_v20.json`.

### 2.3 Power calculations (`success_power`)

- For each n and true p, k_max = max{k : CP upper(k, n, δ) ≤ 0.05}, which is equivalent to max{k : P(Bin(n, 0.05) ≤ k) ≤ δ}. The pass probability is P(Bin(n, p) ≤ k_max).
- Independent recomputation of all **60 cells** (4 families × n ∈ {100, 250, 500, 1000, 2000} × p ∈ {.01, .02, .03}):
  - k_max identical in **60/60**;
  - maximum absolute difference in pass probability **1.3 × 10⁻¹⁴** [calc].
- **Conclusion:** mathematically correct, under the stated assumption of IID Bernoulli sequence outcomes with fixed p and fixed policy.

### 2.4 Same estimand and eligibility as v1.9?

| Aspect | v2.0 power calculation | v1.9 experiment | Consistent? |
|---|---|---|---|
| Unit | independent sequence (session) | independent 8-decision sequence | yes |
| Estimand | P(any violation \| eligible sequence), Bernoulli | same (`sequence_risk_conditional_any_admission`) | yes |
| n | number of **eligible** sequences | eligible ≤ 80 calibration sequences (observed 22–80) | **partly.** "n = 80" is the best case: 30 of 40 candidates had n < 80 (22–79); the 10 candidates with n = 80 all had k ≥ 1. The v2.0 caveat states that eligibility < 1 needs more total sequences |
| Family | {1, 2, 8, 40} | 40 (calibration), 8 (verification) | yes |
| Recommended primary estimand going forward | decision-level conditional risk across sessions | not what v1.9 certified | **no** — v2.0's power numbers do not apply to the decision-level ratio estimand it recommends (that needs a cluster-aware method, as v2.0's own caveat states) |

---

## Part 3 — Assumptions that remain unverified

1. IID sequences: true by construction in the generator; not a property of any real data.
2. Fixed policy during calibration: true in code; pre-registration evidence absent.
3. Reference labels: synthetic and researcher-constructed. The certified quantity is "synthetic evaluator violation", not harm.
4. Exactness of `beta.ppf` at the tails: cross-checked against an independent method (max |Δ| 7.8 × 10⁻¹⁶ over 40 candidates).
5. Representativeness of the 15 ms synthetic deadline, the token budget and the 8-step sequence for any operational setting: not established.
