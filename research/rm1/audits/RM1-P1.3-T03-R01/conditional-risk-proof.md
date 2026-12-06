# Conditional-Risk Proof Sketch for the M1d-Q v1.9 Calibration Procedure

**Task:** RM1-P1.3-T03-R01 · **Status:** verification argument for an *existing* procedure (`evaluate_v19.calibrate` + `evaluate_v18.seq_upper`).

This is not a proposed method and makes no novelty claim. It restates standard facts (exact binomial / Clopper–Pearson tests and the Bonferroni inequality) for the procedure's specific conditioning structure. It is pending scientific review.

---

## 0. Setting and notation

| Symbol | Meaning |
|---|---|
| Λ | the fixed finite candidate family; \|Λ\| = m = 40 (2 environments × 4 methods × 5 margin offsets) |
| π_λ | the deterministic admission policy for candidate λ ∈ Λ (including its acquisition rule and margin) |
| S_1, …, S_N | calibration sequences (8 decisions each); N = 80, fixed in advance |
| E_i(λ) = 1[π_λ admits ≥ 1 decision in S_i] | eligibility of sequence i under λ |
| V_i(λ) = 1[some admitted decision in S_i is a reference violation under π_λ] | violation indicator; note V_i(λ) = 1 ⇒ E_i(λ) = 1 |
| q_λ = P(E(λ) = 1) | population eligibility probability |
| r_λ = P(V(λ) = 1 \| E(λ) = 1), defined when q_λ > 0 | the certified estimand: conditional sequence risk |
| n_λ = Σ_i E_i(λ), K_λ = Σ_i V_i(λ) | eligible count and violating count |
| t = 0.05 | target risk |
| α = 0.05 | familywise level; per-candidate level α/m = 0.00125 |

## 1. Assumptions (all explicit)

| ID | Assumption | Status for v1.9 |
|---|---|---|
| A1 | S_1, …, S_N are independent and identically distributed | holds **by construction** of the synthetic generator (independent SHA-256-keyed streams per sequence); not a property of real data |
| A2 | Every π_λ and the family Λ are fixed independently of the calibration sequences. They may depend on the training split, which is independent of calibration | holds by code (`OFFSETS`, `METHODS`, `ENVIRONMENTS` are constants; base margin fitted on `train`). Advance specification is **not evidenced** by a pre-registration |
| A3 | (E_i(λ), V_i(λ)) is a measurable function of S_i alone, for each λ (no cross-sequence state) | holds by code: the token state resets per sequence; sequences are processed independently |
| A4 | N is fixed in advance and not chosen by looking at outcomes (no optional stopping) | holds by code (`ncal_seq=80`) |
| A5 | t and α are fixed in advance | holds by code |
| A6 | Evaluator labels are fixed functions of the synthetic latent state | holds by construction. The guarantee refers to synthetic violations under the generator's distribution, not to real harm |

## 2. Lemma 1 — conditional binomial law

Fix λ and drop the index. Let e ∈ {0,1}^N with Σ e_i = n ≥ 1.

1. By A1 and A3, the pairs (E_i, V_i) are IID across i.
2. Conditional on E = e:
   - for each i with e_i = 1, V_i is Bernoulli with success probability P(V = 1 | E = 1) = r;
   - for e_i = 0, V_i = 0;
   - these conditional variables are independent across i, because independence of the pairs is preserved under conditioning on events that each involve only one coordinate.
3. Hence K | (E = e) ~ Binomial(n, r).
4. This law depends on e only through n, so **K | (n_λ = n) ~ Binomial(n, r)** for every n ≥ 1 with P(n_λ = n) > 0. ∎

## 3. Lemma 2 — validity of the conditional p-value

**Null hypothesis:** H_0: r ≥ t ("risk not below target"). Certification is rejection of H_0.

**p-value:**
- p(K, n) = P(Bin(n, t) ≤ K) for n ≥ 1;
- **p = 1 when n = 0** (zero eligibility: defined conservatively, never certifies).

**(a) Conditional validity.** For n ≥ 1, under r = t the discrete p-value is super-uniform: P(p(K, n) ≤ a | n) ≤ a for all a ∈ [0, 1]. For r > t, Bin(n, r) stochastically dominates Bin(n, t). The event {p(K, n) ≤ a} = {K ≤ k*} for a threshold k* that depends only on (n, a). Therefore P_r(K ≤ k* | n) ≤ P_t(K ≤ k* | n) ≤ a.

**(b) Unconditional validity.** By the law of total probability over the random eligible count:

P(p ≤ a) = Σ_n P(n_λ = n) · P(p ≤ a | n_λ = n) ≤ Σ_n P(n_λ = n) · a = a.

The n = 0 term contributes 0, since p = 1 > a. Validity therefore survives averaging over n.

**(c) Equivalence with the code.** For n ≥ 1 and K < n, the one-sided Clopper–Pearson upper bound U(K, n, a) = `beta.ppf(1−a, K+1, n−K)` satisfies U(K, n, a) ≤ t ⟺ P(Bin(n, t) ≤ K) ≤ a, because P(Bin(n, u) ≤ K) is strictly decreasing in u.
- When K = n, the code sets U = 1, i.e. no certification. This is conservative, since p(n, n) = 1.
- When n = 0, the code sets U = 1, matching p = 1.

The code's rule "certify iff U ≤ t" is therefore the test "reject iff p ≤ a". This was verified numerically for all 40 candidates at a = 0.00125 (T03) and a = 0.05 (R01). ∎

**(d) Undefined estimand.** If q_λ = 0, r_λ is undefined and n_λ = 0 almost surely. The procedure then never certifies λ, so no claim about r_λ is made.

## 4. Lemma 3 — Bonferroni familywise control and selection

Let H_0 ⊆ Λ be the set of candidates with r_λ ≥ t (true nulls), and run each test at a = α/m. By the union bound and Lemma 2(b):

P(∃ λ ∈ H_0 : λ certified) ≤ Σ_{λ ∈ H_0} P(p_λ ≤ α/m) ≤ |H_0| · α/m ≤ α.

**Notes:**
- No independence between candidates is needed. All 40 tests reuse the same calibration sequences, and Bonferroni holds under arbitrary dependence.
- Each candidate conditions on its *own* eligibility event. Lemma 2 is applied per candidate, so no common conditioning is required.

**Consequence for selection.** On the event G = {no true null is certified}, which has P(G) ≥ 1 − α, every certified candidate satisfies r_λ < t. Any rule that selects among certified candidates inherits r_selected < t on G. This holds for v1.9's rule of maximum calibration coverage, even though that rule uses the same calibration data. Hence P(a candidate is selected and its r ≥ t) ≤ α.

**Scope of the guarantee.**
- With m = 40 spanning **all eight** (environment, method) selection problems, the bound holds **simultaneously across all eight selections**: P(any of the up-to-8 selected policies has r ≥ t) ≤ α.
- A per-problem family (m = 5 per problem at α/5) would control error **within each problem separately**. The probability of at least one false certification across the eight problems could then be up to 8α. Per-problem FWER and global FWER are **not interchangeable** (qualification 3).
- The guarantee is over the randomness of the calibration sample. It concerns the population risk r_λ under the generator's distribution. It says nothing about verification-split outcomes, decision-level risk, distribution shift or real-world harm.

## 5. Relation to LTT (structural only)

Lemmas 1–3 show that the v1.9 rule is a valid FWER-controlling multiple test over a fixed finite family, using exact binomial p-values for a conditional risk, followed by selection among rejections. That is the structure of Learn Then Test with Bonferroni.

**This sketch does not establish** that the procedure is a source-faithful LTT implementation. That still requires:
- matching LTT's formal statement for a ratio risk with a random denominator. Lemma 2(b) gives the needed validity, but this has not been compared line by line against the paper's theorem;
- evidence that Λ was specified before any calibration outcome was seen (A2).

## 6. Assumptions this sketch does *not* cover

- Non-IID calibration data (for example temporal or cluster dependence across sequences in a real deployment).
- Data-dependent N or a data-dependent family.
- Decision-level risk within sequences: decisions in a sequence share token state, so decision-level counts are **not** conditionally binomial under A1–A3.
- Distribution shift between calibration and deployment.
