# RM1-P1.3-T03 and T03-R01 — Final Review Acceptance Record

**Date:** 2026-12-06 · **Recorded by:** Claude, on the researcher's instruction · **Decision ID:** D-RM1-009 (see `research/rm1/DECISION-LOG.md`)

This record preserves the final review decision. It does not modify the T03 or T03-R01 reports; both directories and their manifests are kept intact.

## 1. Decision

RM1-P1.3-T03 (controlled historical reproduction) and RM1-P1.3-T03-R01 (scientific review reconciliation) are **accepted as controlled historical reproduction and statistical verification deliverables**, with the scientific qualifications recorded in R01 (Q1–Q8) and in §3 below (Q09–Q11).

## 2. What was independently verified by ChatGPT

| Item | Status |
|---|---|
| Hashes of the four uploaded R01 evidence files | confirmed |
| All 40 candidate-specific exact binomial p-values | confirmed |
| All 40 unadjusted Clopper–Pearson upper bounds (α = 0.05) | confirmed |
| All 40 adjusted Clopper–Pearson upper bounds (α = 0.00125) | confirmed |
| All eight minimum sample-size calculations (k = 0–3 × α ∈ {0.05, 0.00125}) | confirmed |
| The 12 / 28 failure decomposition | confirmed |
| Mathematical validity of the conditional-risk proof under its stated assumptions | confirmed, with Q09–Q11 |

**Not approved:**
- any original computational mechanism;
- any real-world safety claim;
- any research novelty.

**RM1 has not been achieved.**

## 3. Supplementary mathematical qualifications

These are recorded here without editing `conditional-risk-proof.md` or `scientific-review-reconciliation.md`.

**R01-Q09 — Shared observations.**
- Candidate-specific tests may share observations within an environment: the 20 candidates of one environment are evaluated on the same 80 calibration sequences.
- The two environments' sequences are **not** identical, but they are **not independent** either. `evaluate_v11.episode_for_environment` builds the E2 episode from the same keyed M1c base episode (same `(seed, split, index)`), replaces loads, capacity and hazards, and keeps the fault parameters and sensor streams. Cross-environment tests may therefore also be dependent.
- The proof must not be read as assuming that all 40 candidates share identical calibration sequences, nor that the environments are independent.
- Bonferroni control holds under arbitrary dependence between valid p-values, so neither assumption is needed.
- `conditional-risk-proof.md` §4 says "All 40 tests reuse the same calibration sequences". For interpretation, that phrase is superseded by this qualification.

**R01-Q10 — Zero-eligibility term.**
- With p = 1 when n = 0, the zero-eligibility term contributes 0 to P(p ≤ a) whenever the threshold a < 1.
- At a = 1, P(p ≤ 1) = 1 ≤ a, so validity holds trivially.
- This refines Lemma 2(b), which states the n = 0 term "contributes 0, since p = 1 > a"; that holds only for a < 1.

**R01-Q11 — Randomised acquisition comparator.** The `random` comparator draws a request coin `keyed_rng(71027, split, idx, 'v10_request_coin')` per decision, so the policy is randomised. Validity requires one of:
- (a) treating the policy randomisation as part of the sequence-level random variable. The coins are independent across sequences and independent of other sequences' data, so A1/A3 hold for the joint pair (S_i, U_i); or
- (b) arguing conditionally on the realised coin values, treated as fixed randomness that is independent of the calibration outcomes.

In this synthetic implementation the coin is a deterministic function of (seed, split, index). That makes it fixed randomness, keyed per sequence, independent of the evaluator labels by construction. The proof's assumption A2 ("π_λ is a deterministic admission policy") is therefore qualified: not every comparator is deterministic. Validity for `random` rests on (a) or (b).

The conditional-risk proof is **accepted under these explicit assumptions**.

## 4. Evidence status by dimension

| Dimension | Status | Evidence |
|---|---|---|
| Computational reproduction | **supported**: v1.9 901/901 and v2.0 421/421 scientific fields exact | T03 |
| Arithmetic verification | **supported**: Claude (T03, R01) and ChatGPT (independent) | T03, R01 |
| Mathematical validity under assumptions | **supported**, under A1–A6 + Q09–Q11 | R01 proof + this record |
| Historical pre-specification | **unverified**: no pre-registration record for `OFFSETS`, `METHODS` or family size | — |
| External validity | **unverified**: synthetic generator and reference labels only | — |
| Scientific claim approval | **NO** | — |

## 5. Mandated wording

- The eight v1.9 verification outcomes are recorded as **NOT_EXECUTED_NO_SELECTION**. They are not failed statistical tests. No candidate was selected, so no verification test ran.
- v1.9 is **not** described as a source-faithful reproduction of the published LTT experiments. It is **mathematically consistent with an LTT-Bonferroni conditional-risk procedure under the specified assumptions**.

## 6. Preserved artefacts (verified before this record was written)

| Directory | Manifest result | Manifest SHA-256 |
|---|---|---|
| `research/rm1/audits/RM1-P1.3-T03/` | 36 / 36 OK, 0 unlisted files | `5c7672d2ace06638bfe2ea454feec68ccb770e3eac40f68dea3b67f8b4a31967` |
| `research/rm1/audits/RM1-P1.3-T03-R01/` | 4 / 4 OK, 0 unlisted files | `c79f9b762212b8d00a8737d1bfff72954d4a19c71ece50d6d4233588a8e94a3d` |
| `research/rm1/evidence/m1dq/` | 22 / 22 OK | (unchanged from commit `6020407`) |

## 7. Next step

T04 is **not** started. It awaits separate instruction.
